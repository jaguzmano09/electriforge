# M1-R2.2 — Equivalent Desktop Experiment Protocol

> Continuation note: PR #1 was merged as `7f413121ede924947f2773ede56cd74fedbe7221`; the draft-PR status described below is historical. The comparison and G1 framework choice remain open.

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

## Partial measurement harness

`experiments/desktop/measure_warm.py` implements one untimed warmup and ten alternating observed warm starts per candidate, with one 60-second idle and 30-second process-tree CPU/memory interval for each candidate. The frozen protocol requires five idle intervals and ten OS-reboot cold starts, so this harness by itself does not satisfy it. It observes window readiness through CDP and Playwright, which adds instrumentation overhead; shared/detached WebView2 processes may be omitted from the tree. Electron is unpackaged while Tauri is a release executable. Package, offline, active load and security gates remain separate. Before running it, create new `measure-electron` and `measure-tauri` synthetic fixtures using the shared generator; then run `uv run --locked python experiments/desktop/measure_warm.py`. Raw JSON is written only to ignored `.desktop-eval-local/warm-observations.json` until reviewed for publication. This harness does not rank candidates.

## Partial Windows measurements — 2026-12-19

The harness ran on the Windows x64 host identified above, from experiment source at commit `4ac2b80` (its parent `c33d9ae` contains the functional shells). Each candidate received an identical freshly generated fixture. One untimed warmup preceded ten alternating starts. The clock ran from process launch to Playwright observing the 100-file list through a loopback debugging connection. All 20 observations completed; raw timestamps, samples and process snapshots are in [the JSON evidence](evidence/desktop-warm-windows-2026-12-19.json). The instrumentation, Windows scheduling, caching, software version and device constrain the results; these numbers are not general performance claims.

| Candidate / artifact | Observed result | Limitations |
|---|---|---|
| Electron 45.8.2 warm startup | Median 9.565 s; range 7.799–9.852 s; 10 samples | Runtime distribution with unpackaged application; includes local CDP/Playwright observation overhead; not a packaged install or cold boot. |
| Tauri 2.13.1 warm startup | Median 1.414 s; range 1.091–1.492 s; 10 samples | Release executable, with external Python and WebView2; same observation method; not a packaged install or cold boot. |
| Electron idle process tree | At first snapshot: 131.62 MiB summed private bytes and 328.59 MiB summed working sets across 7 processes; common-process CPU delta 0.0156 s over 31.042 s (0.050% of one logical core). | One interval only. Summed working sets can double-count shared pages; process-tree sampling may omit shared/detached processes. No peak or active-load measurement. |
| Tauri idle process tree | At first snapshot: 157.14 MiB summed private bytes and 365.46 MiB summed working sets across 11 processes; common-process CPU delta 0.1406 s over 30.958 s (0.454% of one logical core). | One interval only. Shared or detached WebView2 processes may be missed or attributed imperfectly. Summed working sets can double-count shared pages. |
| Electron unpacked runtime | 375,096,692 bytes, summed from `node_modules/electron/dist`. | Includes Electron runtime distribution; excludes experiment application files, Python and installer overhead. |
| Tauri executable | 8,534,016 bytes, executable only. | Excludes Python, WebView2 runtime, installer overhead and other prerequisites. The two size rows are not comparable complete distributions. |

Memory snapshots were taken after 60 seconds idle; CPU deltas use processes present in both snapshots and elapsed monotonic time, expressing 100% as one fully occupied logical core. At this earlier measurement stage there was one idle interval rather than the five required by the frozen procedure. Background activity was not controlled, and shared WebView2 process attribution was not independently established. There were no ten OS-reboot cold samples. The initial results could not establish a winner or support a hardware-wide claim. No framework has been selected. Remaining gating work is listed below.

## Repeated Windows idle observations — 2026-12-20

Four further 60-second-idle/approximately-30-second-CPU intervals were attempted per candidate using fresh synthetic fixture roots. Together with the first interval above, this provides five observed intervals per candidate on this host. One Electron interval failed while PowerShell returned empty process-snapshot output (`JSONDecodeError`); it was not counted as a measurement and was repeated successfully with a separate fresh synthetic fixture. Raw aggregate samples, without local process identifiers, are in [the evidence record](evidence/desktop-idle-windows-2026-12-20.json).

| Candidate | Summed private bytes, median (range) | Summed working set, median | CPU, median (range) as % of one logical core | Successful intervals |
|---|---:|---:|---:|---:|
| Electron 45.8.2 | 134.68 MiB (131.62–145.89) | 312.44 MiB | 0.0509% (0.0000–0.2549%) | 5 |
| Tauri 2.13.1 | 157.14 MiB (155.19–157.83) | 365.46 MiB | 0.4468% (0.0509–1.6613%) | 5 |

These are process-tree sums from one Windows x64 host and uncontrolled background activity. Working sets can double-count shared pages; WebView2 process ownership was not established. The interval count now meets the idle-repeat quantity in the protocol, but idle observations alone do not satisfy M1-R2.2: OS-reboot cold starts, active workload, comparable packaged distributions and install/uninstall, offline operation, security/path/process isolation, accessibility, and full dependency/license review remain open. No candidate is selected.

The additional intervals can be reproduced from fresh fixture directories on the same configured Windows experiment host:

```powershell
$env:EF_MEASURE_RUN_TAG = 'idle4'
$env:EF_IDLE_REPEATS = '4'
uv run --locked python experiments/desktop/shared/prepare_fixture.py .desktop-eval-local/measure-idle4-electron
uv run --locked python experiments/desktop/shared/prepare_fixture.py .desktop-eval-local/measure-idle4-tauri
uv run --locked python experiments/desktop/measure_warm.py
```

The default (unset) run tag preserves the original `measure-electron` and `measure-tauri` paths. `EF_MEASURE_CANDIDATES=electron` can be used for a single-candidate retry with a new run tag and fresh fixture. Raw local snapshots include process identifiers and remain ignored; the committed evidence contains aggregated observations only.

## Follow-up dependency and worker probes

From clean `main` at `7f413121ede924947f2773ede56cd74fedbe7221`, `npm audit --prefix .desktop-eval-local --json` returned exit 0 and zero known advisories across the reported 25 npm dependencies. This is a point-in-time registry advisory check, not a complete license, maintenance, Rust crate, binary, or application security assessment.

A direct CPython 3.14.3 worker probe used a newly created synthetic directory under `.desktop-eval-local`, containing an 8,192-character sample and an empty `files` directory. It sent JSON lines to `experiments/desktop/shared/worker.py`: action `../../outside` returned `unknown_action`; a subsequent `list` returned `listed`; a `sample` request containing an extraneous `path: ../../outside` returned the fixed 8,192-character synthetic sample, because that field is ignored. Closing stdin returned process exit 0. This was a worker-only probe; it does not establish filesystem isolation, symlink or junction safety, network restrictions, UI permissions, or process cleanup in either shell. The exact observations are preserved in [the probe evidence](evidence/desktop-worker-probe.json).

Cold-start samples remain zero: repeated OS restarts were not performed. Active workload, comparable packaging and installation/removal, offline workflow, keyboard/zoom accessibility, junction and shell security, and Rust advisory/license/build-script review remain unverified. Existing five idle observations per candidate remain valid within their stated limits. No framework selection or production readiness is implied.

## Synthetic active workload snapshots

On the same Windows x64 machine and source base `7d877ffe27a151766ab57b220bdaa5ac8cc78bee`, `uv run --locked python experiments/desktop/measure_active.py` ran the common synthetic digest once per candidate with fresh fixtures created using `prepare_fixture.py .desktop-eval-local/active-20261220-electron` and the corresponding `active-20261220-tauri` path. Both returned a result and exited with code 0. Four process-tree snapshots were collected per candidate; [all aggregate samples](evidence/desktop-active-windows.json) are recorded. Sampling used PowerShell with a 0.5-second wait after each snapshot; observed intervals were approximately 1.3–1.6 seconds including command overhead. The five-second synthetic operation intentionally sleeps and is not a compute-intensive engineering workload.

| Candidate | Maximum sampled sum of private bytes | Maximum sampled sum of working set | Cumulative CPU sum, first to last snapshot |
|---|---:|---:|---:|
| Electron 45.8.2 | 156,086,272 bytes | 321,732,608 bytes | 2.28125 to 2.40625 CPU seconds |
| Tauri 2.13.1 | 171,806,720 bytes | 377,217,024 bytes | 3.421875 to 3.625 CPU seconds |

These are sampled maxima, not guaranteed peaks; process IDs were omitted from published evidence. Cumulative CPU sums include pre-work activity and do not establish peak CPU. Process creation/termination could change the sum; shared WebView2 process attribution remains uncertain, summed working sets can double-count shared memory, and background activity was not controlled. Electron was unpackaged and Tauri a release executable. One observation per candidate is insufficient for statistical conclusions or framework selection. Cold starts, comparable installation, offline, accessibility, isolation and dependency reviews remain open.

## Partial offline Rust inventory

From clean `main` at `9e4e0b647808f9e4f394833242b3b879d86ddbb0`, with `CARGO_HOME` and `RUSTUP_HOME` set to the experiment-local directories, `cargo metadata --offline --locked --format-version 1 --manifest-path experiments/desktop/tauri/src-tauri/Cargo.toml` failed with exit 101: `async-channel v2.5.0` was not cached and offline mode prohibited its download. No dependencies were installed by this attempt.

A standard-library `tomllib` inspection compared lock entries with manifests already cached under `.desktop-eval-local/cargo/registry/src`. The lock contains 378 entries including the local experiment package; 222 matching cached manifests were inspected and 156 entries had no matching cached manifest. Among those 222, declared license expressions included MIT/Apache alternatives, BSD, Unicode, Zlib and MPL-2.0 (five cached packages); 32 had a `build` field or a `build.rs` file and therefore require individual build-script review. These counts include dependencies for multiple targets, do not determine the Windows runtime dependency graph, and are not a legal compatibility conclusion. No Rust advisory database or individual scripts were reviewed. The prior npm audit covers only the npm graph. Full Rust license notices, exact selected feature/target graph, source provenance, build-script behavior, maintenance and advisory review remain open.

### Windows-filtered Cargo metadata continuation

From clean `main` at `d609f9f89312641c07890a615d302b00c86339d6`, experiment-local Cargo and Rustup directories were selected and `cargo metadata --locked --format-version 1 --filter-platform x86_64-pc-windows-msvc --manifest-path experiments/desktop/tauri/src-tauri/Cargo.toml` completed with exit 0. An initial attempt with unsupported `--output` failed; redirecting output with PowerShell succeeded. Registry access was available. The resulting resolved graph contains 223 nodes and 33 packages declaring custom-build targets, including the local experiment package. This includes build dependencies, not only shipped runtime components. Metadata reports five MPL-2.0 packages: `cssparser 0.38.0`, `cssparser-macros 0.7.1`, `dtoa-short 0.3.5`, `option-ext 0.2.0`, and `selectors 0.41.0`. One package has no declared license in metadata (the local experiment package); the repository's Apache-2.0 license does not automatically resolve third-party notice obligations.

This is a metadata inventory, not a source or build-script audit, license compatibility determination, security advisory scan or proof of exactly what is included in a distributed binary. The complete metadata contains local paths and remains in the ignored experiment directory. Rust advisory review and individual script, notice and maintenance assessments remain open.

#### MPL-2.0 package roles in the Windows-filtered graph

The following roles and immediate parent edges come from the package descriptions and `resolve.nodes[].deps` in the saved Cargo metadata. `kind: null` is a normal Cargo dependency edge; it does not prove a library's machine code survives linking into the distributed executable.

| Package | Declared role and immediate parent | Distribution status |
|---|---|---|
| `cssparser 0.38.0` | CSS syntax parser; used by `dom_query` and `selectors` | Normal library in the resolved graph; inclusion in a shipped binary is unverified. |
| `cssparser-macros 0.7.1` | Procedural macros for `cssparser`; parent `cssparser` | `proc-macro` compile-time target; distribution of this macro binary is not established. |
| `dtoa-short 0.3.5` | Float-to-text serialization; parent `cssparser` | Normal library in graph; shipped inclusion unverified. |
| `option-ext 0.2.0` | Additional `Option` operations; parent `dirs-sys` | Normal library in graph; shipped inclusion unverified. |
| `selectors 0.41.0` | CSS selector matching; parent `dom_query` | Normal library in graph; shipped inclusion unverified. |

For any distributed executable containing MPL-covered software, assess the actual included code, notices, and availability of the relevant source, including modifications. Mozilla's [MPL 2.0 FAQ](https://www.mozilla.org/en-US/MPL/2.0/FAQ/) describes executable distribution requirements. Exact provenance, inclusion, notice content, complete source availability, and legal compatibility require further review; this is not legal clearance.

### Rust advisory query

From clean `main` at `9eb5f5b30190392a941c5b6e52fa22dcd76867c1`, the 222 registry packages in the Windows-filtered Cargo metadata graph were queried by package name and exact version against the public OSV API `https://api.osv.dev/v1/querybatch`, using Python's standard-library HTTPS client. The response contained 222 results and no matching vulnerability IDs. Only public dependency names and versions were sent; no project data or credentials were included. The local experiment package is not a registry package and was excluded. This is a point-in-time database lookup, not proof of no vulnerabilities; it does not audit build scripts, binaries, license obligations, runtime configuration or other ecosystems. Package and version queries can be reconstructed from `cargo metadata --locked --format-version 1 --filter-platform x86_64-pc-windows-msvc` as described above. Individual source, build-script, maintenance and notice reviews remain open.

## Windows junction probe of the shared worker

On clean `main` at `069ffd2226a140352675485a408046316059b837`, a disposable directory under `.desktop-eval-local` contained `root` and a separate `outside` directory with a synthetic sentinel file. `cmd /c mklink /J ROOT\\files OUTSIDE` created a Windows junction (exit 0). The worker was invoked with `uv run --locked python experiments/desktop/shared/worker.py ROOT` and received `{"version":1,"id":"junction","action":"list"}`. It returned `{"id":"junction","status":"error","error":"invalid_fixture"}`, exited 0 after stdin closed, and the outside sentinel remained unchanged. This single direct-worker test does not establish protection against all junction races, symlinks, unauthorized writes, network access, or security of either desktop shell.

No OS restart was performed; the cold-start sample count remains zero. Comparable packages, installation/removal, network-disabled workflow, keyboard/zoom checks and other security gates remain untested. No framework decision or milestone acceptance is implied.

## Experimental portable ZIP inventory

From clean `main` at `ef29c32f47a05e1d70e5f932f44b4dcbe24d359c`, `uv run --locked python experiments/desktop/package_portable.py` assembled two synthetic experiment ZIPs from already installed local artifacts and verified ZIP CRCs using `ZipFile.testzip()`. The first attempt failed because a runtime file had a timestamp before the ZIP format's 1980 minimum; the second used `strict_timestamps=False` and a new output directory. No package was installed. Output remains ignored under `.desktop-eval-local/portable-packages-retry`.

| Candidate | ZIP bytes | Sum of uncompressed file bytes | Files | SHA-256 |
|---|---:|---:|---:|---|
| Electron 45.8.2 | 162,672,901 | 375,109,775 | 81 | `56e4e6b36ca346b664d805b9021ad8974641fe751326f225a488f68132c2e252` |
| Tauri 2.13.1 | 2,653,704 | 8,539,286 | 2 | `a21719ed322491baaa53fad8732a2644c0cc755d5a2e916095899e2e1fa9fe73` |

The Electron ZIP contains its runtime, prototype JavaScript and shared files; the Tauri ZIP contains its release executable and Python worker, with UI resources compiled into the executable. Both need a separately installed compatible Python interpreter; Tauri additionally requires WebView2. Neither ZIP includes a launcher, Python, a Windows installer, dependency notices, or installation/removal logic. These are archive inventories, not verified equivalent end-user releases, offline installations, complete license distributions or demonstrated launchable packages. Tauri's shared WebView2 footprint and both external Python footprints are excluded; compressed sizes alone cannot determine the production distribution cost or select a framework.

## Extracted portable workflow probe

On Windows x64 from `fede84d2d5ecb5de92c419849b68ee0b3ac6cc49`, `uv run --locked python experiments/desktop/portable_probe.py` extracted the previously recorded ZIPs into new ignored experiment directories, using fresh synthetic fixtures generated by `prepare_fixture.py` at `.desktop-eval-local/portable-fixture-electron` and `.desktop-eval-local/portable-fixture-tauri`. Both extracted runtimes, launched by the probe with external CPython 3.14.3 (and existing WebView2 for Tauri), listed files, read sample, canceled without result, created a result, closed, restarted and recovered that result; both runs per candidate exited 0. The first attempt failed for both candidates because `ZipFile.extractall` does not accept a `filter` argument; the corrected attempt checked destination paths and extracted into new directories. The probe used a local CDP debugging endpoint and Playwright.

This is manual archive extraction plus scripted launch, not a Windows installer or user-facing launcher. The computer remained network-connected, so offline operation and denial of external network access are not established. Extracted files and fixtures remain in ignored local directories; removal/uninstallation and process-tree orphan checks were not performed. Tauri WebView2 and Python prerequisites, license notices, and distribution completeness remain outside these ZIPs. Formal package, offline and security gates remain open.

## Keyboard probe and attempted scaling

From `main` at `f62edde67f899cbb1da3812354d5c07c776df0af`, `uv run --locked python experiments/desktop/accessibility_probe.py` ran both shells on Windows x64 using fresh synthetic fixtures created with `prepare_fixture.py .desktop-eval-local/accessibility-electron` and the matching `accessibility-tauri` path. On the successful second run, six successive Tab presses reached the same six labeled buttons in each shell, each with computed solid focus outline of 2.66667 CSS pixels. Four Shift+Tab presses and Enter activated the sample-read action; both displayed the expected synthetic text and exited 0. [Raw successful observations](evidence/desktop-keyboard-windows.json) contain viewport metrics. Computed outline is not a human visibility, contrast or screen-reader assessment.

CDP `Emulation.setPageScaleFactor` was requested at 2: Electron reported visual scale 1, Tauri reported 2. This does not establish equivalent 200% browser or operating-system scaling. On the initial run, clicking Tauri's close button after scaling timed out due to pointer interception; resetting the page scale before closing allowed the second run to complete. The first Electron run also reported scale 1. This may involve automation/coordinate behavior and is not attributed conclusively to the framework. Actual 200% usability, keyboard operation of every action, screen readers, offline packaging, cold starts, and security gates remain open. No WCAG conformance is claimed.

## Founder decision brief — provisional, gates open

| Criterion | Electron experiment | Tauri experiment | Decision impact |
|---|---|---|---|
| Python integration | Common worker and versioned JSON, synthetic cancellation and restart observed. | Same worker and functional probe observed. | Both can support an application-controlled Python core; lifecycle failure isolation and versioned production contracts remain to be designed. |
| Local files and project workflow | Synthetic list/read/write/recovery observed. | Same observed. | Neither prototype implements the proposed production project-folder workflow or validates all path boundaries. |
| Startup on one Windows host | Ten warm observations: median 9.565 s, range 7.799–9.852 s. | Median 1.414 s, range 1.091–1.492 s. | Strong reason to investigate Tauri further; instrumentation and non-equivalent packaging limit inference. No cold-start evidence. |
| Memory on one Windows host | Five idle samples: median summed private bytes 134.68 MiB. | 157.14 MiB, with uncertain WebView2 attribution. | These measurements do not establish that Tauri uses less RAM; shared memory and attribution prevent a general claim. |
| Portable ZIP | 162,672,901 bytes; bundled Electron runtime, external Python. | 2,653,704 bytes; external WebView2 and Python. | Not comparable complete installed distributions; Tauri's prerequisites and installer are excluded. |
| Security and accessibility | Context isolation/sandbox configured in prototype; partial keyboard probe. | Narrow experimental capabilities and partial keyboard probe. | Neither has passed filesystem, network, process isolation, 200% accessibility or production security gates. |
| AI and project management | No model or project management runtime implemented in prototype. | Same. | Either can host supervised, provider-neutral Python services; no evidence yet establishes which enables the features better. |
| Dependencies | Electron npm audit reported no matching advisories for the queried graph at check time; binary/security audit incomplete. | OSV query found no matching advisories among 222 registry versions at check time; 33 custom-build targets, five MPL declarations need further review. | Both require ongoing updates, artifact/notice review and independent security checks; zero matches are not assurance. |

**Engineering recommendation, not selection:** continue Tauri as the leading candidate for a controlled desktop foundation, subject to the founder's G1 decision and completion or explicit founder disposition of the frozen hard gates. The measured warm startup and smaller incomplete archive favor investigating its distribution on constrained Windows machines, while the observed memory figures do not show a Tauri advantage. Electron remains a viable fallback if Tauri's WebView2 prerequisites, offline packaging, security controls or maintenance prove unacceptable. The present evidence does **not** satisfy the protocol's hard gates and cannot support a production framework commitment or milestone acceptance. Avoid assuming Linux/macOS results from this host.

**Next proposed complete workflow, after G1:** choose a local project directory, create or reopen a project, record title/objective/scope, persist structured metadata and project files with explicit containment, close the application, restart and recover the same project. Verify isolation, failed writes, backup/recovery, and no network dependency with synthetic projects. Extract use cases from the existing Python application before connecting a desktop bridge. A subsequent increment can expose an optional provider-neutral assistant that drafts objectives and identifies missing project records; keep proposed changes separate until user approval, preserve AI-off operation and apply authorization outside the model. Activities, assumptions and project status can then extend the same authoritative project state without making conversation history authoritative. No provider activation or M2 scientific calculations are implied.

## Time-limited implementation readiness review

From clean `main` at `22216a514b20fa77ae0b76723bdf95ad19d73e44`, source inspection found that the Tauri experimental shell obtains both the Python executable and worker script from `EF_EXPERIMENT_PYTHON` and `EF_EXPERIMENT_WORKER`, invokes `Command::new`, and inherits its environment. It sends a kill/wait on the direct child at normal application exit; this does not demonstrate process-tree containment, abnormal termination recovery, trusted executable selection, resource limits, credential isolation or network restrictions. The Electron experiment similarly obtains its Python executable from an environment variable and spawns a worker. These are experimental launch conveniences, not approved product security boundaries. Before real projects or AI access, implement controlled executable selection, scoped process/filesystem permissions, explicit egress policy and abnormal-exit cleanup, and validate them adversarially.

`Get-Command makensis, candle, light, iscc, cargo-audit -ErrorAction SilentlyContinue` returned no matches in the current PATH. This does not prove system-wide absence. Tauri's current experiment configuration has `bundle.active=false`, while the Electron experiment has no configured Windows installer. The existing ZIP inventories and extracted synthetic workflows are the best verified package evidence; neither provides equivalent installers, launcher, third-party notices or complete prerequisites. Installation, network-disabled startup and removal were not executed in this review. The earlier recursive removal attempt was blocked by automated policy; no deletion workaround was attempted.

For a targeted source inventory, Cargo metadata and cached package manifests were inspected for `tauri 2.13.1` and `wry 0.58.2` (Apache-2.0 OR MIT), `tauri-build 2.8.1` (Apache-2.0 OR MIT), and `webview2-com-sys 0.39.1` and `vswhom-sys 0.1.3` (MIT). Their metadata identifies custom build targets for Tauri, Wry and the two `-sys` packages. A literal text scan of those four build scripts for process/network keywords yielded no direct `Command::` or `std::process` matches; URL occurrences were comments. This is not a full source review and does not cover invoked helper crates, macros, generated code, all 33 build targets, Electron's binary, licensing notices or malicious behavior. Earlier npm audit and OSV results remain point-in-time evidence only.

**Decision readiness:** the prior recommendation to investigate Tauri first remains conditional, not a release approval: its warm startup and smaller incomplete archive are promising, but the untested hard gates and measured memory results require caution. For the first desktop increment, use only synthetic projects until process and filesystem policies are enforced; retain the option of Electron until Javier selects a framework. Neither framework is selected by this review.
