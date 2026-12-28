use std::path::{Path, PathBuf};
use std::process::{Command, Stdio};
use std::sync::Mutex;
use std::time::Duration;
use tauri::{Manager, State};

mod worker_ipc;

#[derive(Default)]
struct Selected(Mutex<Option<PathBuf>>);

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
async fn project_request(operation: String, project: serde_json::Value, selected: State<'_, Selected>) -> Result<serde_json::Value, String> {
    if !["create", "open", "save", "recover"].contains(&operation.as_str()) { return Err("Unsupported operation".into()); }
    let folder = selected.0.lock().map_err(|_| "Selection lock failed")?.clone().ok_or("Select a folder first")?;
    let message = serde_json::json!({"version":1,"operation":operation,"folder":folder.to_string_lossy(),"project":project});
    execute_worker(message)
}

#[tauri::command]
async fn synthetic_proposal(context: String) -> Result<serde_json::Value, String> {
    if context.len() > 16000 { return Err("Assistant context is too large".into()); }
    execute_worker(serde_json::json!({"version":1,"operation":"synthetic_propose","context":context}))
}

fn execute_worker(message: serde_json::Value) -> Result<serde_json::Value, String> {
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
    let output = worker_ipc::run(child, message.to_string(), Duration::from_secs(15))?;
    serde_json::from_slice(&output).map_err(|_| "Invalid worker response".into())
}

fn main() {
    let builder = tauri::Builder::default().setup(|app| { app.manage(Selected::default()); Ok(()) });
    #[cfg(feature = "desktop-test-hooks")]
    let builder = builder.invoke_handler(tauri::generate_handler![choose_folder, project_request, synthetic_proposal, test_select_folder]);
    #[cfg(not(feature = "desktop-test-hooks"))]
    let builder = builder.invoke_handler(tauri::generate_handler![choose_folder, project_request, synthetic_proposal]);
    builder.run(tauri::generate_context!()).expect("Desktop workspace failed");
}
