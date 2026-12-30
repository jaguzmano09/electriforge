use std::path::{Path, PathBuf};
use std::process::{Command, Stdio};
use std::sync::{Arc, Mutex};
use std::sync::atomic::{AtomicBool, Ordering};
use std::time::{Duration, Instant};
use tauri::{Manager, State};

mod worker_ipc;

#[derive(Default)]
struct Selected(Mutex<Option<PathBuf>>);

#[derive(Default)]
struct AssistantState(Mutex<Option<(u64, Arc<AtomicBool>, bool, Instant)>>);

fn expire_unstarted(active: &mut Option<(u64, Arc<AtomicBool>, bool, Instant)>) {
    if active.as_ref().is_some_and(|entry| !entry.2 && entry.3.elapsed() >= Duration::from_secs(5)) {
        if let Some((_, flag, _, _)) = active.take() { flag.store(true, Ordering::Release); }
    }
}

#[tauri::command]
fn begin_assistant(id: u64, state: State<'_, AssistantState>) -> Result<(), String> {
    let mut active = state.0.lock().map_err(|_| "Assistant state unavailable")?;
    expire_unstarted(&mut active);
    if active.is_some() { return Err("An assistant request is already running".into()); }
    *active = Some((id, Arc::new(AtomicBool::new(false)), false, Instant::now()));
    Ok(())
}

#[tauri::command]
fn cancel_assistant(id: u64, state: State<'_, AssistantState>) -> Result<(), String> {
    let mut active = state.0.lock().map_err(|_| "Assistant state unavailable")?;
    if let Some((active_id, flag, started, _)) = active.as_ref() {
        if *active_id == id {
            flag.store(true, Ordering::Release);
            if !*started { active.take(); }
        }
    }
    Ok(())
}

// Explicitly enabled test builds only; never ship this capability.
#[cfg(feature = "desktop-test-hooks")]
#[tauri::command]
fn test_select_folder(folder: String, selected: State<'_, Selected>) -> Result<(), String> {
    let path = Path::new(&folder).canonicalize().map_err(|e| e.to_string())?;
    if !path.is_dir() { return Err("Selected path is not a folder".into()); }
    *selected.0.lock().map_err(|_| "Selection lock failed")? = Some(path);
    Ok(())
}

#[tauri::command]
async fn choose_folder(selected: State<'_, Selected>) -> Result<Option<String>, String> {
    let system = std::env::var_os("SystemRoot").ok_or("SystemRoot unavailable")?;
    let shell = PathBuf::from(&system).join("System32/WindowsPowerShell/v1.0/powershell.exe");
    if !shell.is_file() { return Err("Windows folder selector unavailable".into()); }
    let mut command = Command::new(shell);
    command.args(["-NoProfile", "-NonInteractive", "-Sta", "-Command", "Add-Type -AssemblyName System.Windows.Forms; $d = New-Object System.Windows.Forms.FolderBrowserDialog; if ($d.ShowDialog() -eq [System.Windows.Forms.DialogResult]::OK) { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8; [Console]::Write($d.SelectedPath) }"])
        .env_clear().env("SystemRoot", system);
    for name in ["SystemDrive", "ProgramData", "TEMP", "TMP"] {
        if let Some(value) = std::env::var_os(name) { command.env(name, value); }
    }
    let result = command.output().map_err(|e| e.to_string())?;
    if !result.status.success() { return Err("Folder selector failed".into()); }
    let text = String::from_utf8(result.stdout).map_err(|_| "Invalid folder encoding")?;
    if text.is_empty() {
        *selected.0.lock().map_err(|_| "Selection lock failed")? = None;
        return Ok(None);
    }
    let path = Path::new(&text).canonicalize().map_err(|e| e.to_string())?;
    if !path.is_dir() { return Err("Selected path is not a folder".into()); }
    *selected.0.lock().map_err(|_| "Selection lock failed")? = Some(path.clone());
    Ok(Some(path.to_string_lossy().into_owned()))
}

#[tauri::command]
async fn project_request(operation: String, project: serde_json::Value, management: Option<serde_json::Value>, register: Option<serde_json::Value>, wbs: Option<serde_json::Value>, activity_records: Option<serde_json::Value>, wbs_ids: Option<serde_json::Value>, wbs_dictionary: Option<serde_json::Value>, activity_dependencies: Option<serde_json::Value>, expected_revision: Option<u64>, expected_project_id: Option<String>, selected: State<'_, Selected>) -> Result<serde_json::Value, String> {
    if !["create", "open", "save", "recover", "check_revision", "inspect_browser", "migrate_activity_ids", "critical_path", "synthetic_pv_run", "synthetic_pv_latest"].contains(&operation.as_str()) { return Err("Unsupported operation".into()); }
    let folder = selected.0.lock().map_err(|_| "Selection lock failed")?.clone().ok_or("Select a folder first")?;
    let mut message = serde_json::json!({"version":1,"operation":operation,"folder":folder.to_string_lossy(),"project":project});
    if operation == "save" {
        if let (Some(records), Some(revision), Some(project_id)) = (management, expected_revision, expected_project_id.clone()) {
            message["management"] = records;
            message["expected_revision"] = revision.into();
            message["expected_project_id"] = project_id.into();
            if let Some(register) = register { message["register"] = register; }
            if let Some(wbs) = wbs { message["wbs"] = wbs; }
            if let Some(records) = activity_records { message["activity_records"] = records; }
            if let Some(links) = wbs_ids { message["wbs_ids"] = links; }
            if let Some(dictionary) = wbs_dictionary { message["wbs_dictionary"] = dictionary; }
            if let Some(dependencies) = activity_dependencies { message["activity_dependencies"] = dependencies; }
        } else { return Err("Open the current project before saving".into()); }
    }
    if ["migrate_activity_ids", "critical_path", "synthetic_pv_run", "synthetic_pv_latest"].contains(&operation.as_str()) {
        if let (Some(revision), Some(project_id)) = (expected_revision, expected_project_id) {
            message["expected_revision"] = revision.into(); message["expected_project_id"] = project_id.into();
        } else { return Err("Open the current project before migration".into()); }
    }
    if operation == "synthetic_pv_run" {
        message["pv_data"] = message["project"].clone();
    }
    execute_worker(message, Duration::from_secs(15), &AtomicBool::new(false))
}

#[tauri::command]
async fn synthetic_proposal(context: String, id: u64, timeout_seconds: u64, project_id: String, revision: u64, selected: State<'_, Selected>, state: State<'_, AssistantState>) -> Result<serde_json::Value, String> {
    if context.len() > 16000 { cancel_assistant(id, state)?; return Err("Assistant context is too large".into()); }
    if !(1..=120).contains(&timeout_seconds) { cancel_assistant(id, state)?; return Err("Timeout must be between 1 and 120 seconds".into()); }
    let flag = {
        let mut active = state.0.lock().map_err(|_| "Assistant state unavailable")?;
        expire_unstarted(&mut active);
        match active.as_mut() {
            Some((active_id, flag, started, _)) if *active_id == id && !*started => { *started = true; flag.clone() },
            _ => return Err("Assistant request cancelled".into()),
        }
    };
    let folder = match selected.0.lock().map_err(|_| "Selection lock failed")?.clone() {
        Some(folder) => folder,
        None => {
            let mut active = state.0.lock().map_err(|_| "Assistant state unavailable")?;
            if active.as_ref().map(|entry| entry.0) == Some(id) { active.take(); }
            return Err("Select a folder first".into());
        }
    };
    let worker_flag = flag.clone();
    let message = serde_json::json!({"version":1,"operation":"synthetic_propose","context":context,"folder":folder.to_string_lossy(),"project_id":project_id,"revision":revision});
    let result = tauri::async_runtime::spawn_blocking(move || execute_worker(message, Duration::from_secs(timeout_seconds), &worker_flag))
        .await.unwrap_or_else(|_| Err("Assistant worker failed".to_string()));
    let mut active = state.0.lock().map_err(|_| "Assistant state unavailable")?;
    if active.as_ref().map(|entry| entry.0) == Some(id) { active.take(); }
    if flag.load(Ordering::Acquire) { return Err("Assistant request cancelled".into()); }
    result
}

fn execute_worker(message: serde_json::Value, timeout: Duration, cancelled: &AtomicBool) -> Result<serde_json::Value, String> {
    if cancelled.load(Ordering::Acquire) { return Err("Assistant request cancelled".into()); }
    let repo = PathBuf::from(env!("CARGO_MANIFEST_DIR")).parent().and_then(Path::parent).ok_or("Repository unavailable")?.to_path_buf();
    let worker = repo.join("desktop/worker.py").canonicalize().map_err(|_| "Worker unavailable")?;
    let expected = repo.join("desktop").canonicalize().map_err(|_| "Desktop folder unavailable")?;
    if worker.parent() != Some(expected.as_path()) || !worker.is_file() { return Err("Invalid worker path".into()); }
    let python = repo.join(".venv/Scripts/python.exe").canonicalize().map_err(|_| "Project Python environment unavailable")?;
    if !python.is_file() { return Err("Invalid Python executable".into()); }
    let system = std::env::var_os("SystemRoot").ok_or("SystemRoot unavailable")?;
    let mut command = Command::new(python);
    command.arg("-I").arg(worker).current_dir(&repo).env_clear().env("SystemRoot", system)
        .stdin(Stdio::piped()).stdout(Stdio::piped()).stderr(Stdio::null());
    let child = worker_ipc::launch(&mut command)?;
    let output = worker_ipc::run_cancellable(child, message.to_string(), timeout, cancelled)?;
    serde_json::from_slice(&output).map_err(|_| "Invalid worker response".into())
}

fn main() {
    let builder = tauri::Builder::default().setup(|app| { app.manage(Selected::default()); app.manage(AssistantState::default()); Ok(()) });
    #[cfg(feature = "desktop-test-hooks")]
    let builder = builder.invoke_handler(tauri::generate_handler![choose_folder, project_request, synthetic_proposal, begin_assistant, cancel_assistant, test_select_folder]);
    #[cfg(not(feature = "desktop-test-hooks"))]
    let builder = builder.invoke_handler(tauri::generate_handler![choose_folder, project_request, synthetic_proposal, begin_assistant, cancel_assistant]);
    builder.run(tauri::generate_context!()).expect("Desktop workspace failed");
}

#[cfg(test)]
mod slot_tests {
    use super::*;

    #[test]
    fn only_expired_unstarted_slots_are_released() {
        let flag = Arc::new(AtomicBool::new(false));
        let mut slot = Some((42, flag.clone(), false, Instant::now() - Duration::from_secs(6)));
        expire_unstarted(&mut slot);
        assert!(slot.is_none());
        assert!(flag.load(Ordering::Acquire));
        let mut running = Some((43, Arc::new(AtomicBool::new(false)), true, Instant::now() - Duration::from_secs(6)));
        expire_unstarted(&mut running);
        assert!(running.is_some());
        let restarted = AssistantState::default();
        assert!(restarted.0.lock().unwrap().is_none());
    }
}
