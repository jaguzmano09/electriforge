# M1-R2.2 — Equivalent Desktop Experiment Protocol

**Status:** Protocol established before desktop measurements; neither framework selected. **Authority:** AD-002, AD-004, AD-008, CA-005, VI-001 and M1-R2.2. **Budget:** USD 0 additional cash. **Baseline under review:** `8711d1553b1b22ce0320cd3dc0deef5ce2ee5ec7`. The realignment PR is a draft and G0 founder review remains open.

## Scope and execution gates

The two disposable prototypes must use the same synthetic files, same Python worker, host, OS account, power setting, offline state, viewport and functional workload. No private files, credentials, external AI, paid infrastructure, arbitrary commands, or production framework selection. Installation of material desktop/toolchain dependencies and G1 selection are separate founder decisions. Prototypes are research artifacts, never trusted as the product security boundary.

The host observed on 2026-12-19 is Windows 10 Enterprise 10.0.19045 x64, Intel Core i5-1035G1 (8 logical processors), 8,355,045,376 bytes RAM; Node v24.19.0, npm 11.17.0, uv 0.13.7, CPython 3.14.3 and WebView2 Runtime 159.0.4402.55. `Get-Command` found no `rustc`, `cargo`, `electron`, `tauri`, `cl`, or `msbuild`; the conventional user Cargo location and Visual Studio Installer `vswhere.exe` were absent. This is a discovery result, not proof that every tool is absent from the machine. Windows hardware without a discrete GPU and lower-RAM machines must be assessed separately; do not generalize this host.

## Common workload and pass conditions (fixed before measurement)

1. Open a local synthetic project folder containing an 8 KiB text file and 100 deterministic small files. Display a fixed list, show file bytes as plain text and create one synthetic result only within a fresh test root.
2. Send versioned JSON requests to the same Python process. The worker provides deterministic digest, progress, cancellation and structured failure operations without general shell, unrestricted filesystem or network access. A pending operation must cancel and leave no output. An intentionally invalid request must fail closed; a later valid request must still work.
3. Restart the app and recover the synthetic result. Test read-only behavior when the process crashes; verify no child process survives normal close. Verify explicit project-root scoping and reject traversal/junction escape attempts; report unimplemented checks as failures or unmeasured, never as passes.
4. Use a keyboard to navigate the same essential actions; inspect labels/focus and at 200% scaling. Record only observable checks, not WCAG conformance. Start and exercise the installed build with network disabled, then verify uninstall leaves no unintended test processes. Test packaging and uninstall in isolated synthetic locations.

Both candidates must complete the same operations with identical expected outputs. Hard gates: no unauthorized network, process or filesystem capability; zero out-of-root writes; cancellation must prevent the result; no unapproved expenditure; valid license assessment; same functional workload. Unknown or untested gate means **not demonstrated**, not pass. A prototype failure blocks claims for that prototype, not a judgment that its framework cannot implement the feature. Framework choice remains with the founder even if gates pass.

## Measurement procedure

Use release builds on the same Windows host. Capture host/version/commit, clean cache condition, background-load notes and commands. For each candidate alternate order A/B across **10 cold process starts and 10 warm starts**. Define cold as no candidate process running and first launch after OS restart, once per cycle; warm as repeated launch after initial completed start, with OS file cache left intact. If ten OS restarts are impractical, record the reduced sample and label cold results incomplete. Measure from parent process launch to a renderer acknowledgement that the Python worker is ready and the project list is displayed; use the same instrumentation and timing clock. Record all samples, median, range and failures; never infer statistical significance from a small sample.

For idle memory and CPU, sum the candidate process tree including the Python worker after 60 seconds idle; capture private bytes, working set and average CPU over a 30-second interval. Repeat 5 times. Capture peak process-tree private bytes and CPU while the common workload runs, with identical sampling cadence recorded. Attribute shared WebView2 processes only when their association is demonstrable; otherwise disclose uncertainty. Record unpacked and installer bytes separately, including whether Python/WebView2 are bundled or shared prerequisites. Include installed footprint, installation and uninstallation outcomes, exact packaging flags and offline prerequisites. Do not compare development mode against release packaging.

Quantitative timings and footprint are comparative observations, not invented universal acceptance limits. No weighted score or winner is computed if a hard gate or required workload is unverified. Once evidence is complete, provide raw samples and a founder-review comparison of medians, ranges, operational complexity, legal/security maintenance, packaging and actual trade-offs. A different device profile requires separate measurement.

## Current prerequisites and evidence limits

Tauri documents Rust, Microsoft C++ Build Tools and WebView2 as Windows development prerequisites: <https://v2.tauri.app/start/prerequisites/>. Electron documents a development npm package and an associated binary download: <https://www.electronjs.org/docs/latest/tutorial/installation/>. Electron recommends context isolation and renderer sandboxing: <https://www.electronjs.org/docs/latest/tutorial/security/>. These are documented capabilities, not independently tested integrations or security guarantees.

At protocol creation, no framework, Rust/Cargo, C++ toolchain, packaging tool or Electron binary had been installed for this work. The local M1-R1 regression was executed using existing locked tools: `uv run --locked pytest` (5 passed), `uv run --locked ruff check src tests`, `uv run --locked ruff format --check src tests` (12 files), `uv run --locked mypy` (12 files) and `uv lock --check` all passed on this Windows host. See the subsequent dated execution notes below; at protocol creation no desktop prototype had been built or measured.

## Synthetic fixture preparation

The shared standard-library generator creates a new directory only; the parent directory must already exist. It creates `sample.txt` with 8,192 deterministic bytes and 100 numbered files, and prints a JSON summary including the sample SHA-256. It refuses to reuse an existing target. Use two new paths under a designated disposable parent:

```powershell
uv run --locked python experiments/desktop/shared/prepare_fixture.py path/to/new-tauri-fixture
uv run --locked python experiments/desktop/shared/prepare_fixture.py path/to/new-electron-fixture
```

`uv run --locked pytest` passed six tests after adding a test that creates both fixtures, compares their manifest and sample, confirms the file count and size, and checks that a second creation cannot overwrite the first. `uv run --locked ruff check src tests experiments`, `uv run --locked ruff format --check src tests experiments`, `uv run --locked mypy src tests experiments` and `uv lock --check` passed (14 Python files). No framework prototype, Python worker, packaging or resource measurement is implied by this fixture.

## Founder authorization and Windows toolchain scope — 2026-12-19

The founder explicitly authorized reviewed, free, experiment-only desktop dependencies, including Microsoft C++ Build Tools if needed. G1 framework selection remains a separate decision. The working account is not elevated; Visual Studio Build Tools is a machine-level proprietary Microsoft product and may require Windows administrator approval. The intended installation is Visual Studio Build Tools 2022 **17.14.47**, `Microsoft.VisualStudio.Workload.VCTools` with recommended components, for building this Apache-2.0 open-source project and its open-source dependencies. Microsoft documents a free use condition for applicable OSI-approved open-source components: <https://www.microsoft.com/licensing/guidance/Visual-Studio>. Individual terms and use must be confirmed; this assessment is not legal advice. The installer may add Windows SDKs, shared components and system-wide registry entries and consume substantial disk space; exact final size and components must be measured after installation. The Microsoft winget manifest reports installer SHA-256 `de480153078779146cadda957cf99c535a54faf6ec23bd7bd8b419de8c55b929`. Never bypass Windows UAC or silently alter other Visual Studio installations.

All other experiment tools are confined to ignored `.desktop-eval-local/`: Electron npm package 45.8.2 (MIT; Node >=22.12), `@tauri-apps/cli` 2.13.1 (Apache-2.0 OR MIT), and Rust/Cargo 1.100.1 (Rust dual MIT/Apache-2.0). npm packages were installed with lifecycle scripts disabled; Electron's reviewed official installer was then run explicitly and uses bundled checksums for the binary download. `npm audit --prefix .desktop-eval-local --json` returned zero known vulnerabilities at the time of the check; npm audit is incomplete and does not cover Rust crates, binaries, or app security. Rustup-init 1.29.4 was retrieved from `static.rust-lang.org`, SHA-256 `0dc87b5146cae6cc2f7dd73ba0c44d5937cdbb50b3937d6a5bb3b9a8f303876b` matched the publisher-hosted checksum; Windows reported `NotSigned`, so publisher identity was not independently verified by Authenticode. `rustup-init -y --no-modify-path --profile minimal --default-host x86_64-pc-windows-msvc --default-toolchain stable` used experiment-local `RUSTUP_HOME` and `CARGO_HOME`; no global PATH change. Rust warned that MSVC prerequisites were missing.

## Initial equivalent functional probes — 2026-12-19

After Microsoft Build Tools installation completed (`vswhere` reported `isComplete=1`), Tauri 2.13.1 built with `cargo build --release --locked --features custom-protocol --manifest-path experiments/desktop/tauri/src-tauri/Cargo.toml`, using the MSVC developer environment and an experiment-local Cargo target directory. The first build attempt failed because the test icon was missing; a synthetic solid-color `.ico` was added and the release build passed. This is an executable, not an installer. Electron 45.8.2 was run from its downloaded distribution with the experiment JavaScript unpackaged. Electron's binary download used the checksum included in its npm package. These forms are not equivalent packaged-distribution evidence.

Using fresh generated fixtures on the same Windows x64 host, the following commands each passed list of 100 files, read sample, start and cancel with no result, subsequent digest/result creation, close and restart, and result recovery. Both use the same shared Python worker and interface, Playwright and a temporary loopback debugging endpoint; Electron's probe uses a hidden window while Tauri's probe uses a visible window. They are functional probes, not performance measurements. The probe files were subsequently renamed to `electron_smoke.py` and `tauri_smoke.py` to prevent duplicate mypy module names; current reproduction commands are in the experiment README:

```powershell
uv run --locked python experiments/desktop/shared/prepare_fixture.py .desktop-eval-local/electron-smoke-fixture-3
uv run --locked python experiments/desktop/electron/smoke.py .desktop-eval-local/electron-smoke-fixture-3
uv run --locked python experiments/desktop/shared/prepare_fixture.py .desktop-eval-local/tauri-smoke-fixture
uv run --locked python experiments/desktop/tauri/smoke.py .desktop-eval-local/tauri-smoke-fixture
```

An earlier Electron probe read the app before the long-running operation could be canceled and failed; the worker was adjusted to provide a five-second synthetic progress interval and signal an idle cancellation truthfully. Another probe timed out after a debugger-driven page close; a shared explicit close action was added and the subsequent smoke probe passed. The first browser automation attempt used a Playwright method not present in the installed Python package; a second attempt hit the app's restrictive CSP when it attempted string evaluation. The final probes use an explicit local CDP connection and DOM locators, without relaxing CSP. Child-process termination was checked after the Electron probe; equivalent orphan-process inspection for Tauri is still required.

These prototype probes do **not** demonstrate path/junction safety, deny-by-default network access, production isolation, packaged install/uninstall, offline startup, CPU/memory/footprint, cold/warm startup, keyboard/screen-reader or 200% zoom behavior. Cargo resolved 377 packages across targets; their complete license, security advisory and build-script review is pending. No framework recommendation or G1 acceptance is justified until the outstanding protocol gates are evaluated. The five-second delay is a deterministic test workload, not an engineering calculation.
