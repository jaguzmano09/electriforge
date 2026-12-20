# Desktop framework experiments

These are disposable, synthetic M1-R2.2 prototypes, not ElectriForge's production desktop application. The shared user interface and Python worker deliberately implement only the evaluation workload. No real project, credentials, engineering result, arbitrary command, or external service should be used. Security, offline installation, distribution, accessibility and performance gates remain subject to the [experiment protocol](../../docs/project-management/DESKTOP_EXPERIMENT.md).

## Windows preparation

The reviewed experiment used Node 24.19.0, npm 11.17.0, Python 3.14.3, Rust/Cargo 1.100.1, Microsoft Visual Studio Build Tools 2022 17.14.47 with C++ workload, and WebView2 Runtime 159.0.4402.55. Use a project-local virtual environment and a fresh synthetic fixture; do not point either prototype at a real project. Rust/Cargo and Microsoft Build Tools require their own reviewed installation and licensing. The following npm setup installs Electron and the Tauri CLI only into the ignored local experiment directory. It downloads packages and a runtime binary, and is not an offline installation.

```powershell
New-Item -ItemType Directory -Path .desktop-eval-local -ErrorAction Stop
Copy-Item experiments/desktop/package.json, experiments/desktop/package-lock.json .desktop-eval-local/
npm ci --prefix .desktop-eval-local --ignore-scripts --no-fund
node .desktop-eval-local/node_modules/electron/install.js
uv sync --locked
uv run --locked python experiments/desktop/shared/prepare_fixture.py .desktop-eval-local/electron-fixture
uv run --locked python experiments/desktop/shared/prepare_fixture.py .desktop-eval-local/tauri-fixture
```

The Electron install script downloads the pinned official release; review and audit the locked transitive packages before execution. Do not use cached dependencies from unrelated projects as evidence of a clean install.

## Run and build

For a local Electron functional probe, create a fresh fixture and run:

```powershell
uv run --locked python experiments/desktop/electron/electron_smoke.py .desktop-eval-local/electron-fixture
uv run --locked python experiments/desktop/tauri/tauri_smoke.py .desktop-eval-local/tauri-fixture
```

The smoke probes start each desktop runtime with a temporary local debugging port and use the existing Python Playwright package; they verify list, sample, cancellation, result and restart. Build the Tauri executable as described below before its probe. These probes are not package, offline, security or performance tests. Each fixture receives `result.json` and must be recreated at a new path before another run.

For Tauri, first configure an MSVC developer environment, Rust/Cargo and a writable experiment-local target directory. From the repository root:

```powershell
cargo build --release --locked --features custom-protocol --manifest-path experiments/desktop/tauri/src-tauri/Cargo.toml
$env:EF_EXPERIMENT_ROOT = (Resolve-Path .desktop-eval-local/tauri-fixture).Path
$env:EF_EXPERIMENT_WORKER = (Resolve-Path experiments/desktop/shared/worker.py).Path
$env:EF_EXPERIMENT_PYTHON = (Resolve-Path .venv/Scripts/python.exe).Path
```

Run the resulting `electriforge-desktop-experiment.exe` from the configured Cargo target directory. This is a release executable, not an installer. No performance comparison or release packaging is implied. The small generated `icons/icon.ico` is a plain synthetic solid-color test icon created for the Windows resource compiler.

Close each app after use, verify its child Python process has stopped, and retain or delete only the explicitly designated disposable test directory according to local policy. The project tree, lockfiles and `uv` environment are unrelated to the test fixture contents.
