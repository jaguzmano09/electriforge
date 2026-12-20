use std::io::{Read, Write};
use std::path::{Path, PathBuf};
use std::process::{Child, Command, Stdio};
use std::sync::Mutex;
use std::time::{Duration, Instant};
use tauri::{Manager, State};

#[derive(Default)]
struct Selected(Mutex<Option<PathBuf>>);

// std::process::Child does not terminate on drop. Keep failed requests from
// leaving their direct worker running when an early return occurs.
struct WorkerGuard(Child);

impl Drop for WorkerGuard {
    fn drop(&mut self) {
        if matches!(self.0.try_wait(), Ok(None) | Err(_)) {
            let _ = self.0.kill();
            let _ = self.0.wait();
        }
    }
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
async fn project_request(operation: String, project: serde_json::Value, selected: State<'_, Selected>) -> Result<serde_json::Value, String> {
    if !["create", "open", "save", "recover"].contains(&operation.as_str()) { return Err("Unsupported operation".into()); }
    let folder = selected.0.lock().map_err(|_| "Selection lock failed")?.clone().ok_or("Select a folder first")?;
    let repo = PathBuf::from(env!("CARGO_MANIFEST_DIR")).parent().and_then(Path::parent).ok_or("Repository unavailable")?.to_path_buf();
    let worker = repo.join("desktop/worker.py").canonicalize().map_err(|_| "Worker unavailable")?;
    let expected = repo.join("desktop").canonicalize().map_err(|_| "Desktop folder unavailable")?;
    if worker.parent() != Some(expected.as_path()) || !worker.is_file() { return Err("Invalid worker path".into()); }
    let python = repo.join(".venv/Scripts/python.exe").canonicalize().map_err(|_| "Project Python environment unavailable")?;
    if !python.is_file() { return Err("Invalid Python executable".into()); }
    let system = std::env::var_os("SystemRoot").ok_or("SystemRoot unavailable")?;
    let mut child = WorkerGuard(Command::new(python).arg("-I").arg(worker).current_dir(&repo).env_clear().env("SystemRoot", system)
        .stdin(Stdio::piped()).stdout(Stdio::piped()).stderr(Stdio::null()).spawn().map_err(|e| e.to_string())?);
    let message = serde_json::json!({"version":1,"operation":operation,"folder":folder.to_string_lossy(),"project":project});
    let message = message.to_string();
    if message.len() > 65535 { return Err("Project request is too large".into()); }
    let stdout = child.0.stdout.take().ok_or("Worker stdout unavailable")?;
    let reader = std::thread::spawn(move || {
        let mut output = Vec::new();
        stdout.take(131073).read_to_end(&mut output).map(|_| output)
    });
    let mut stdin = child.0.stdin.take().ok_or("Worker stdin unavailable")?;
    let writer = std::thread::spawn(move || writeln!(stdin, "{message}"));
    let deadline = Instant::now() + Duration::from_secs(15);
    loop {
        if child.0.try_wait().map_err(|e| e.to_string())?.is_some() { break; }
        if Instant::now() >= deadline {
            return Err("Project worker timed out".into());
        }
        std::thread::sleep(Duration::from_millis(25));
    }
    let status = child.0.wait().map_err(|e| e.to_string())?;
    writer.join().map_err(|_| "Worker input writer failed")?.map_err(|e| e.to_string())?;
    let output = reader.join().map_err(|_| "Worker output reader failed")?.map_err(|e| e.to_string())?;
    if !status.success() { return Err("Project worker failed".into()); }
    if output.len() > 131072 { return Err("Worker response is too large".into()); }
    serde_json::from_slice(&output).map_err(|_| "Invalid worker response".into())
}

fn main() {
    let builder = tauri::Builder::default().setup(|app| { app.manage(Selected::default()); Ok(()) });
    #[cfg(feature = "desktop-test-hooks")]
    let builder = builder.invoke_handler(tauri::generate_handler![choose_folder, project_request, test_select_folder]);
    #[cfg(not(feature = "desktop-test-hooks"))]
    let builder = builder.invoke_handler(tauri::generate_handler![choose_folder, project_request]);
    builder.run(tauri::generate_context!()).expect("Desktop workspace failed");
}
