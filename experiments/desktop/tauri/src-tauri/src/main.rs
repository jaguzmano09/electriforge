use std::io::{BufRead, BufReader, Write};
use std::process::{Child, Command, Stdio};
use std::sync::Mutex;
use tauri::{Emitter, Manager, State};

struct Worker(Mutex<Child>);

#[tauri::command]
fn close_experiment(window: tauri::Window) -> Result<(), String> {
    window.close().map_err(|e| e.to_string())
}

#[tauri::command]
fn send_request(message: serde_json::Value, worker: State<'_, Worker>) -> Result<(), String> {
    let allowed = ["list", "sample", "start", "cancel", "result"];
    if message.get("version").and_then(|v| v.as_u64()) != Some(1)
        || !message.get("action").and_then(|v| v.as_str()).is_some_and(|a| allowed.contains(&a))
        || message.get("id").and_then(|v| v.as_str()).is_none()
    {
        return Err("Invalid request".into());
    }
    let mut child = worker.0.lock().map_err(|e| e.to_string())?;
    let stdin = child.stdin.as_mut().ok_or("Worker stdin unavailable")?;
    writeln!(stdin, "{message}").map_err(|e| e.to_string())
}

fn main() {
    tauri::Builder::default()
        .setup(|app| {
            let python = std::env::var("EF_EXPERIMENT_PYTHON")?;
            let worker_path = std::env::var("EF_EXPERIMENT_WORKER")?;
            let root = std::env::var("EF_EXPERIMENT_ROOT")?;
            let mut command = Command::new(python);
            command.args([worker_path, root]).stdin(Stdio::piped()).stdout(Stdio::piped()).stderr(Stdio::null());
            #[cfg(windows)]
            {
                use std::os::windows::process::CommandExt;
                command.creation_flags(0x08000000);
            }
            let mut child = command.spawn()?;
            let stdout = child.stdout.take().ok_or("Worker stdout unavailable")?;
            let handle = app.handle().clone();
            std::thread::spawn(move || {
                for line in BufReader::new(stdout).lines().map_while(Result::ok) {
                    if let Ok(event) = serde_json::from_str::<serde_json::Value>(&line) {
                        let _ = handle.emit("worker-event", event);
                    }
                }
            });
            app.manage(Worker(Mutex::new(child)));
            Ok(())
        })
        .invoke_handler(tauri::generate_handler![send_request, close_experiment])
        .build(tauri::generate_context!())
        .expect("Failed to build desktop experiment")
        .run(|app, event| {
            if matches!(event, tauri::RunEvent::Exit) {
                if let Ok(mut child) = app.state::<Worker>().0.lock() {
                    let _ = child.kill();
                    let _ = child.wait();
                }
            }
        });
}
