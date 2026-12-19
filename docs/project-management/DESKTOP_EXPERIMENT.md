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

No new framework, Rust/Cargo, C++ toolchain, packaging tool or Electron binary has been installed for this protocol. Exact versions, dependency/license and vulnerability review, hashes, expected disk and system impacts remain required before authorized installation. Microsoft C++ Build Tools may modify the system; a portable/pre-existing alternative must be verified rather than assumed. The local M1-R1 regression was executed using existing locked tools: `uv run --locked pytest` (5 passed), `uv run --locked ruff check src tests`, `uv run --locked ruff format --check src tests` (12 files), `uv run --locked mypy` (12 files) and `uv lock --check` all passed on this Windows host. No desktop prototype has been built or measured yet.

## Synthetic fixture preparation

The shared standard-library generator creates a new directory only; the parent directory must already exist. It creates `sample.txt` with 8,192 deterministic bytes and 100 numbered files, and prints a JSON summary including the sample SHA-256. It refuses to reuse an existing target. Use two new paths under a designated disposable parent:

```powershell
uv run --locked python experiments/desktop/shared/prepare_fixture.py path/to/new-tauri-fixture
uv run --locked python experiments/desktop/shared/prepare_fixture.py path/to/new-electron-fixture
```

`uv run --locked pytest` passed six tests after adding a test that creates both fixtures, compares their manifest and sample, confirms the file count and size, and checks that a second creation cannot overwrite the first. `uv run --locked ruff check src tests experiments`, `uv run --locked ruff format --check src tests experiments`, `uv run --locked mypy src tests experiments` and `uv lock --check` passed (14 Python files). No framework prototype, Python worker, packaging or resource measurement is implied by this fixture.
