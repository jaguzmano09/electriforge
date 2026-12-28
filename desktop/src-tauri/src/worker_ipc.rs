//! Worker supervision and Windows job lifetime; not a security sandbox.
use std::io::{Read, Write};
use std::process::{Child, Command};
use std::sync::atomic::{AtomicBool, Ordering};
use std::time::{Duration, Instant};

#[path = "windows_job.rs"]
mod windows_job;

pub struct WorkerGuard(Child, Option<windows_job::Job>);

pub fn launch(command: &mut Command) -> Result<WorkerGuard, String> {
    windows_job::launch(command).map(|(child, job)| WorkerGuard(child, Some(job)))
}

impl Drop for WorkerGuard {
    fn drop(&mut self) {
        if matches!(self.0.try_wait(), Ok(None) | Err(_)) {
            let _ = self.0.kill();
            let _ = self.0.wait();
        }
    }
}

#[cfg(test)]
pub fn run(mut child: WorkerGuard, message: String, timeout: Duration) -> Result<Vec<u8>, String> {
    run_cancellable_inner(&mut child, message, timeout, &AtomicBool::new(false))
}

pub fn run_cancellable(mut child: WorkerGuard, message: String, timeout: Duration, cancelled: &AtomicBool) -> Result<Vec<u8>, String> {
    run_cancellable_inner(&mut child, message, timeout, cancelled)
}

fn run_cancellable_inner(child: &mut WorkerGuard, message: String, timeout: Duration, cancelled: &AtomicBool) -> Result<Vec<u8>, String> {
    if message.len() > 65535 { return Err("Project request is too large".into()); }
    let stdout = child.0.stdout.take().ok_or("Worker stdout unavailable")?;
    let reader = std::thread::spawn(move || {
        let mut output = Vec::new();
        stdout.take(131073).read_to_end(&mut output).map(|_| output)
    });
    let mut stdin = child.0.stdin.take().ok_or("Worker stdin unavailable")?;
    let writer = std::thread::spawn(move || writeln!(stdin, "{message}"));
    let deadline = Instant::now() + timeout;
    loop {
        if cancelled.load(Ordering::Acquire) { return Err("Assistant request cancelled".into()); }
        if child.0.try_wait().map_err(|e| e.to_string())?.is_some() { break; }
        if Instant::now() >= deadline { return Err("Project worker timed out".into()); }
        std::thread::sleep(Duration::from_millis(25));
    }
    let status = child.0.wait().map_err(|e| e.to_string())?;
    // Kill remaining descendants before waiting for inherited pipe handles to close.
    drop(child.1.take());
    let written = writer.join().map_err(|_| "Worker input writer failed")?;
    let output = reader.join().map_err(|_| "Worker output reader failed")?.map_err(|e| e.to_string())?;
    if cancelled.load(Ordering::Acquire) { return Err("Assistant request cancelled".into()); }
    if !status.success() { return Err("Project worker failed".into()); }
    written.map_err(|_| "Project worker input pipe failed")?;
    if output.len() > 131072 { return Err("Worker response is too large".into()); }
    Ok(output)
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::path::PathBuf;
    use std::process::{Command, Stdio};

    fn python(code: &str) -> WorkerGuard {
        let root = PathBuf::from(env!("CARGO_MANIFEST_DIR")).parent().unwrap().parent().unwrap().to_path_buf();
        let mut command = Command::new(root.join(".venv/Scripts/python.exe"));
        command.args(["-I", "-c", code])
            .stdin(Stdio::piped()).stdout(Stdio::piped()).stderr(Stdio::null());
        launch(&mut command).unwrap()
    }

    #[test]
    fn timeout_stops_direct_worker_before_later_output() {
        let marker = std::env::temp_dir().join(format!("electriforge-worker-{}.marker", std::process::id()));
        assert!(!marker.exists());
        let code = format!("import time,pathlib; time.sleep(2); pathlib.Path({:?}).write_text('late')", marker.to_string_lossy());
        let error = run(python(&code), "{}".into(), Duration::from_millis(250)).unwrap_err();
        assert_eq!(error, "Project worker timed out");
        std::thread::sleep(Duration::from_millis(2300));
        assert!(!marker.exists(), "timed-out process wrote its sentinel");
    }

    #[test]
    fn unexpected_exit_is_reported() {
        let error = run(python("import sys; sys.exit(7)"), "{}".into(), Duration::from_secs(3)).unwrap_err();
        assert_eq!(error, "Project worker failed");
    }

    #[test]
    fn timeout_terminates_descendant_before_later_output() {
        let marker = std::env::temp_dir().join(format!("electriforge-descendant-{}.marker", std::process::id()));
        let ready = std::env::temp_dir().join(format!("electriforge-descendant-{}.ready", std::process::id()));
        assert!(!marker.exists());
        assert!(!ready.exists());
        let descendant = format!("import time,pathlib; pathlib.Path({:?}).write_text('ready'); time.sleep(2); pathlib.Path({:?}).write_text('late')", ready.to_string_lossy(), marker.to_string_lossy());
        let code = format!("import subprocess,sys,time; subprocess.Popen([sys.executable, '-c', {:?}]); time.sleep(10)", descendant);
        let error = run(python(&code), "{}".into(), Duration::from_secs(1)).unwrap_err();
        assert_eq!(error, "Project worker timed out");
        std::thread::sleep(Duration::from_millis(2300));
        assert!(ready.exists(), "descendant never started");
        assert!(!marker.exists(), "timed-out descendant wrote its sentinel");
        std::fs::remove_file(ready).unwrap();
    }

    #[test]
    fn closed_input_pipe_is_reported() {
        let mut child = python("import os; os._exit(0)");
        let deadline = Instant::now() + Duration::from_secs(5);
        while child.0.try_wait().unwrap().is_none() {
            assert!(Instant::now() < deadline, "test worker did not exit");
            std::thread::sleep(Duration::from_millis(10));
        }
        let error = run(child, "x".repeat(65000), Duration::from_secs(3)).unwrap_err();
        assert_eq!(error, "Project worker input pipe failed");
    }

    #[test]
    fn cancellation_stops_a_slow_worker() {
        let cancelled = std::sync::Arc::new(AtomicBool::new(false));
        let signal = cancelled.clone();
        let setter = std::thread::spawn(move || {
            std::thread::sleep(Duration::from_millis(200));
            signal.store(true, Ordering::Release);
        });
        let start = Instant::now();
        let error = run_cancellable(python("import time; time.sleep(30)"), "{}".into(), Duration::from_secs(5), &cancelled).unwrap_err();
        setter.join().unwrap();
        assert_eq!(error, "Assistant request cancelled");
        assert!(start.elapsed() < Duration::from_secs(3));
    }

}
