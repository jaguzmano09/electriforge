# Experimental Tauri project window

Use synthetic projects only. This is a Windows development build, not an installer or production security boundary. It uses the local `.venv/Scripts/python.exe` and `desktop/worker.py` at the repository path embedded at build time. The interpreter runs in isolated mode with a reduced environment and the worker uses version-1 requests. A Windows Forms folder dialog is invoked through the fixed system PowerShell executable; no project data is sent to the dialog. Python and the worker are canonicalized and checked as files, but their signatures, contents, ownership, parent junctions and replacement races are not verified. A 15-second timeout kills the direct worker; process-tree isolation and abnormal desktop shutdown cleanup remain unverified.

With the approved Windows toolchain and the repository virtual environment already present, set `CARGO_HOME`, `RUSTUP_HOME`, and `CARGO_TARGET_DIR` to the experiment-local directories, load the MSVC x64 developer environment, then run:

```powershell
cargo build --release --locked --features custom-protocol --manifest-path desktop/src-tauri/Cargo.toml
```

Run `electriforge-workspace-experiment.exe` from the configured Cargo target's `release` folder. Select an existing empty synthetic folder, enter project fields, and choose Create. Open and Recover operate on the selected folder; Save updates its project. An interrupted creation before the temporary marker is complete requires manual review and must not be cleaned up automatically. The assistant is disabled.

Only window startup and refusal to open without a folder have been observed in this increment. The native folder selector, project workflow, write errors, restart recovery, offline behavior, UI accessibility and abnormal process cleanup need end-to-end verification before acceptance. The filesystem adapter is not race safe; no real engineering data is authorized.

The worker bridge reads stdout concurrently while waiting, limits request and response sizes, and kills the direct child on timeout. It does not provide process-tree containment or fully handle desktop termination during an active request. The folder-dialog command is asynchronous, but it still calls a separate Windows PowerShell process synchronously within that task. A prior selector probe exposed a ghosted window; the revised build opens, but automated selection has not yet been demonstrated. Do not infer secure isolation from these changes.

One selector probe with an overly minimal environment generated an untracked `%SystemDrive%/` directory in the repository. The selector now explicitly inherits `SystemDrive`, `ProgramData`, `TEMP` and `TMP` when present, in addition to `SystemRoot`; the corrective build succeeded but the selector was not retested after this change. The unexpected directory was preserved for inspection. Do not delete unknown files automatically.
