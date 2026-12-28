# Windows job-list investigation evidence

Date: 2026-12-28. Starting source `de01f10ac1ab4732f57830dc96efc732cf31efdb`, clean `main` and matching origin. Host: Windows 10 Enterprise 10.0.19045 x64; Python 3.14.3; uv 0.13.7; Rust 1.100.1. All process IDs below are ephemeral observations on this host. No real project data or additional monetary expenditure.

`uv run --locked python desktop/job_list_probe.py` printed:

```text
{"case": "two_nested_jobs", "pid": 2544, "memberships": [true, true], "terminated_after_inner_job": true}
{"case": "closed_job_handle", "create_succeeded": false, "windows_error": 6}
```

This standalone probe uses a fresh job list and explicitly terminates the inner job. It does not exercise Tauri, kill-on-close, actual worker pipes, a pre-existing restrictive host job, or launcher interruption.

The local stable Rust compatibility probe was compiled with `.desktop-eval-local/cargo/bin/rustc.exe .desktop-eval-local/job_list_stability_probe.rs`, using the experiment-local `CARGO_HOME` and `RUSTUP_HOME`:

```rust
use std::os::windows::process::{CommandExt, ProcThreadAttributeList};
use std::process::Command;
fn main() {
    let attributes = ProcThreadAttributeList::build().finish().unwrap();
    let _ = Command::new("cmd.exe").spawn_with_attributes(&attributes);
}
```

Compilation failed with five `E0658` diagnostics for `windows_process_extensions_raw_attribute`; no command was executed. See [Rust CommandExt](https://doc.rust-lang.org/std/os/windows/process/trait.CommandExt.html#tymethod.spawn_with_attributes).

`uv run --locked python desktop/worker_timeout_probe.py` printed:

```text
Desktop PID 12424; direct worker 17360; paused descendant 15716
Observed UI error: Project worker timed out
PASS: timeout displayed, UI responsive, saved synthetic project preserved
```

`uv run --locked python desktop/worker_exit_probe.py` printed:

```text
Desktop PID 9624; terminated direct worker PID 18676
Observed UI error: Project worker failed
PASS: UI remained responsive and saved synthetic project was preserved
```

Killing the worker did not establish a broken-pipe-specific UI result. Four Rust supervisor tests and 14 pytest tests passed; Ruff lint and format, mypy and `git diff --check` passed. The standalone job-list probe does not replace the prior actual desktop shutdown evidence in [desktop-job-shutdown-windows.json](desktop-job-shutdown-windows.json).
