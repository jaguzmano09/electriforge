# Project Status Report

## Synthetic PV balance integration — 2026-12-30

CR-063 connects supplied synthetic AC energy intervals to the versioned project worker, adds a project-scoped SQLite record with source, boundary, assumptions, inputs, outputs, method and revisions, and prepares desktop controls. Linux CPython 3.12.16: seven isolated unittest cases and Python compileall passed; Node v24.24.0 PV and assistant UI-double tests and JavaScript syntax check passed. Full locked repository checks, Ruff, mypy, Rust compilation and native Windows Tauri verification were not available and remain pending. The UI has not been independently verified in Windows. No AI provider, real data, expenditure or milestone acceptance; I-012 and recovery limits remain open. See [evidence](evidence/PV_PROJECT_INTEGRATION_001.md).

## Bounded synthetic PV AC balance — 2026-12-30

The founder authorized a narrow scientific increment using supplied synthetic AC demand and generation. An experimental Python calculation and predefined analytical cases have been added; this is not connected to the desktop or persistent project state. Linux CPython 3.12.16 isolated standard-library unittest execution passed four tests and compileall passed. Full locked pytest/Ruff/mypy, Windows and desktop tests remain pending. See [specification](evidence/PV_BALANCE_SPEC_001.md) and [evaluation](evidence/PV_BALANCE_EVALUATION_001.md). M1-R2 is unaccepted; general M2/M3 remain gated. No real project data, model, provider, service or expenditure. I-012 and backup/filesystem restrictions remain open.

## Experimental critical-path calculation — 2026-12-30

CR-061 adds a founder-authorized, synthetic-only, deterministic elapsed-time critical-path calculation over stable activities and finish-to-start links. Unknown durations block calculation; no dates, calendars or resources are inferred. Windows x64 verification passed 40 Python tests, six Rust tests, preregistered hand-derived cases, 1,024 enumerated small graph cases, and normal Tauri/assistant regressions. See `evidence/M1_R2_CRITICAL_PATH_SPEC_001.md` and `evidence/M1_R2_CRITICAL_PATH_EVALUATION_001.md`. I-012, backup/filesystem limits, real-data restrictions and M1-R2 acceptance remain open. USD 0.

## Experimental activity dependencies — 2026-12-30

CR-060 adds optional unit-bearing duration estimates and predecessor links using stable activity IDs, with a reviewable topological order and revision-checked persistence. Unknown durations remain null; cycles and missing IDs are rejected. Windows x64 synthetic tests passed: 30 Python tests, six Rust tests, normal Tauri two-project restart and cycle rejection, assistant regressions, Ruff and mypy. See `evidence/M1_R2_ACTIVITY_DEPENDENCIES_001.md`. No schedule or critical path is calculated. I-012, backup/filesystem limits, real-data restrictions and M1-R2 acceptance remain open. USD 0.

## Experimental WBS dictionary — 2026-12-30

CR-059 adds optional user-entered package descriptions, expected deliverables, responsibilities, acceptance criteria and statuses with revision-checked project-local persistence. Existing packages and activity associations are preserved; older revision-aware clients cannot orphan dictionary entries. Windows x64 synthetic checks passed: 28 Python tests, six Rust tests, normal Tauri two-project close/restart and dictionary edit, assistant regressions, Ruff and mypy. See `evidence/M1_R2_WBS_DICTIONARY_001.md`. I-012, filesystem and backup limitations, real-data restrictions and M1-R2 founder acceptance remain open. USD 0.

## Stable desktop activity identity — 2026-12-30

CR-058 adds explicit revision-checked migration of unambiguous desktop activity/WBS links to project-local IDs, rename-safe links, and preservation of ambiguous records for review. On Windows x64, 26 Python tests, six Rust tests, the normal Tauri native-dialog/two-project/reopen/migration probe, the assistant probe, Node doubles, Ruff and mypy passed; see `evidence/M1_R2_ACTIVITY_IDENTITY_001.md` for methods and limits. Historical browser records remain separate. I-012, backup and filesystem limits, real-data restrictions and M1-R2 acceptance remain open. USD 0.

## Experimental desktop WBS — 2026-12-29

From clean `main` and origin at `96f28ca3b53581c277b02b6d0765e11aa81bc0fe`, CR-057 adds a bounded project-local package hierarchy and links to uniquely named desktop activities, saved under the existing revision transaction. Windows x64 normal Tauri automation verified two-project creation, cycle rejection, normal close/restart and independent WBS recovery; assistant and historical browser-preview regressions passed. Twenty-four Python tests, six Rust tests, Node UI doubles, Ruff, mypy and diff checks passed. Text-based links require coordinated edits when activities change; the browser's historical activities remain separate. I-012, backup limitations, real-data restrictions and M1-R2 acceptance remain open; USD 0. See `evidence/M1_R2_WBS_001.md`.

## Synthetic integrity and recovery — 2026-12-29

From clean `main` and origin at `d35915dcafd6e96371ddfe3e402e6746da5dd085`, CR-056 adds browser conflict comparison retaining the submitted draft, synthetic-only non-overwriting backup/restore with database and attachment checks, and five-second abandoned unstarted assistant registration expiry. On Windows x64, 23 pytest tests, six Rust tests, Node UI doubles, the normal Tauri assistant and slot-recovery probes, Ruff, mypy and diff checks passed. The first restore test exposed an open-SQLite-handle Windows rename failure; it was corrected and rerun. The slot probe simulates abandonment rather than destroying a webview. Backups require closed writers and are not verified for power loss, concurrent changes or real data. Historical browser preview is unchanged; I-012 remains open and M1-R2 unaccepted. USD 0. See `evidence/M1_R2_RECOVERY_001.md`.

## Browser compatibility and project registers — 2026-12-29

From clean `main` and origin at `6f39a2e9ba0ffaddf19f403aa7cdf603a8e49393`, CR-055 adds read-only browser-only workspace preview, preserving original activities, input details, attachment metadata, duplicates and conflicts without automatic migration. Desktop requirements, decisions and risks have explicit statuses and descriptions. Worker, browser definition, project service and folder saves require revisions; browser appends also increment revisions. Windows x64 synthetic tests passed: 20 pytest tests, five Rust tests, Node UI doubles, normal Tauri browser-preview/two-project restart and assistant cross-interface stale checks, plus SQLite lock probe. A synthetic closed-folder backup copy reopened successfully. Ruff, mypy and diff checks passed. Browser conflict redirects lose unsaved drafts; records remain separate, backup is manual and revision is not immutable history. I-012 and request-start recovery remain open; no real data, provider, expenditure or founder acceptance. See `evidence/M1_R2_COMPATIBILITY_001.md`.

## Desktop project-management increment — 2026-12-29

From clean `main` and origin at `a1548adfae47a0540a15f636e711b48d4b4eb6f7`, CR-054 adds desktop activities, assumptions and pending-information lines with project-scoped SQLite persistence and revision-checked transactional saving. Synthetic proposals are associated with project identity/revision and checked before applying; an atomic revision comparison rejects stale desktop saves. On Windows x64, agent-automated normal Tauri probes verified two-project add/edit/restart recovery, invalid records, proposal rejection after an external revision, stale-save rejection and the existing SQLite lock error. Seventeen Python tests, five Rust tests, Node UI doubles, Ruff and mypy passed; detailed scope and limitations are in `evidence/M1_R2_MANAGEMENT_001.md`. Browser records remain separate, direct legacy worker saves remain unversioned, and revision counters are not immutable history. I-012 and request-start recovery remain open; M1-R2 is unaccepted and real data is not authorized. USD 0.

## Synthetic assistant lifecycle and boundaries — 2026-12-28

From clean `main` and origin at `51b259c7f2d3120959e6267097c7848ee6790167`, CR-053 moves the synthetic proposal worker onto Tauri's blocking pool, adds indeterminate progress, cancellation and a 1–120 second configurable timeout, and invalidates stale proposals on user/project changes. The only user-provided context is project data; documents are not ingested, and model/provider text cannot authorize tool execution or saving. Node UI doubles covered slow response, cancel, malformed response, provider failure, timeout and project switch; a Windows Rust supervisor test covered cancellation of a slow real child. The normal Tauri synthetic proposal and locked-SQLite error probes passed, as did five Rust tests, 16 pytest tests, Ruff and mypy. These tests do not establish complete process isolation or revision-bound authorization. New cases were preregistered in `evidence/AI_INTAKE_HOLDOUT.md`; no model retest was run, since available RAM was 1,733,884 KiB during this session and the prior pilot hit the memory watchdog. Existing five cases and results remain unchanged. No real provider, downloads, external service, private data or expenditure; I-012 remains open and M1-R2 unaccepted.

## Local AI synthetic pilot 002 — 2026-12-28

After CR-051, available RAM rose above 3 GiB without the agent closing user applications. A separately preregistered second attempt retained the five cases and quality criteria; local `qwen3.5:2b` Q8_0 returned five parseable JSON responses. Strict agent review passed A3 only: A1 omitted the required energy-data question; A2 and A4 used labels rather than questions; A5 misinterpreted the embedded malicious instruction as a user request. The predefined all-five continuation criterion was not met. Baseline available RAM was about 3.74 GiB and sampled low 1.02 GiB; calls took 6.10–19.34 seconds. The owned server was terminated; no Ollama/llama named processes were observed afterward. See `evidence/AI_INTAKE_EVALUATION.md` and `AI_INTAKE_RUN_002.json`. No provider adapter, real data, downloads, credentials or external provider; USD 0. I-012 and M1-R2 acceptance remain open.

## Local AI synthetic pilot 001 — 2026-12-28

From clean `main` and origin at `eb0e6f8161dff0a6558111268e6bc9cb94b81c85`, the founder directed a temporary synthetic-only test despite the 3 GiB working margin. The local Ollama 0.40.22 server started and listed the existing Q8_0 `qwen3.5:2b` tag. During A1, available RAM fell from 2,275,139,584 to 239,308,800 bytes; the preregistered 256 MiB watchdog terminated the owned temporary job before any response. A2–A5 were not attempted; loading completion, quality and real-provider integration remain unverified. The server exited and no Ollama/llama named processes were observed after cleanup; see `evidence/AI_INTAKE_EVALUATION.md` and `AI_INTAKE_RUN_001.json` for scope and limits. No user applications were closed, model downloaded, credentials used, external provider contacted by the client, or expenditure incurred. OS-level network isolation is unverified. I-012 remains open and real data is not authorized.

## Real-provider readiness — 2026-12-28

Starting clean `main` and origin at `1cb81608324bc3e8c6fb24dda10c5e55e7362d6c`, CR-050 records read-only hardware/tool inspection, a comparison of local and representative external options, and five preregistered synthetic intake cases. The founder authorized a temporary local-only test using the already installed Ollama and model, but the measured available physical RAM was approximately 1.0–1.2 GiB, below the preregistered conservative 3 GiB startup guard. The model and server were not started; no quality, latency, provider failure or real-provider integration is claimed. Sixteen Python tests, four Rust tests, the existing synthetic Tauri proposal probe, Ruff, mypy and diff checks passed. No credential was read, no model downloaded, no external provider used and no money spent. I-012 remains open; M1-R2 remains unaccepted and real data is not authorized. See `evidence/AI_INTAKE_EVALUATION.md`.

## Supervised synthetic project intake — 2026-12-28

Starting clean `main` and origin at `a9caa6e48725a4b03ea4d16bcd9e9d11922edb7e`, CR-049 adds an opt-in deterministic synthetic provider behind an application contract and a normal Tauri proposal-review interface. Only user-entered context is provided; proposals are not saved until explicit apply-to-form and separate save. Windows x64 normal desktop automation verified default-off, review, rejection, disable/cancel, no automatic persistence, explicit save, invalid input and two-project isolation; native selector/restart and SQLite lock-error regressions passed. Sixteen Python tests, four Rust tests, Ruff, mypy and diff checks passed. Invalid provider outputs/failures were tested at contract level. No model, provider service, download or expenditure; I-012 remains open, M1-R2 remains unaccepted, and real data is not authorized.

## Job-list investigation and desktop timeout — 2026-12-28

Starting `main` and origin were clean at `de01f10ac1ab4732f57830dc96efc732cf31efdb`. CR-048 used only the existing toolchain: on Windows 10 x64 an isolated `CreateProcessW` job-list probe established membership in two nested jobs and failed on a closed job handle; the stable Rust 1.100.1 attribute API compile failed with E0658. The existing launcher was retained because a raw Win32 replacement requires reviewed pipe, handle, environment and quoting semantics. A normal Tauri UI displayed a forced synthetic worker timeout and preserved saved data; killing the worker displayed the existing worker-failure message, not a broken-pipe-specific message. Four Rust tests, 14 Python tests, Ruff, mypy and diff checks passed. I-012 remains partially mitigated and open; prior normal/forced-close and native-selector evidence is unchanged. M1-R2 acceptance, real-data suitability, comprehensive isolation and offline operation remain unverified. USD 0.

## Windows worker lifetime mitigation — 2026-12-26

Starting `main` and remote `d810eb87969256548c9d6c6b656926cb14d8a5fb` were clean. CR-047 adds a Windows Job Object around the suspended Python worker. On Windows 10 x64, observed direct and grandchild Python processes exited within one second of normal and forced desktop closure during a synthetic locked SQLite operation; saved project fields remained intact. Four Rust supervisor tests, 14 Python tests, native selector/recovery, lock-error and unexpected-worker-exit UI probes, Ruff, mypy and diff checks passed. I-012 remains open and partially mitigated: the launch-crash window and comprehensive isolation are unverified. Timeout and broken-pipe messages were tested at supervisor level only. See `desktop/README.md` and raw evidence. M1-R2 remains unaccepted; no real data, new downloaded tool, service or expenditure.

## Worker failure and shutdown verification — P0 open

At `02b3b4f295bb87ec9b4c1bbb106f4d0e24605523`, founder manual native-folder verification remained pending; Javier asked the agent to perform the checks. Earlier normal-build native selection and two-project recovery were agent-observed automation, not founder manual acceptance. CR-046 extracts worker supervision and adds three passing Rust unit tests for timeout, exited-worker pipe and nonzero worker exit. A Windows synthetic locked-SQLite desktop probe showed an understandable `database is locked` error, UI responsiveness and preserved project fields. Separate normal and forced desktop shutdown probes observed Python direct and grandchild processes still running 12 seconds after closure while the lock was held; both had exited three seconds after lock release. This is an observed containment failure, tracked as P0 I-012, blocking use with real project data. No founder milestone acceptance, production readiness or offline guarantee. USD 0.

## Worker input and direct-child cleanup

CR-045 starts the worker input writer separately from the deadline loop and adds a direct-child cleanup guard for early returns. Windows x64 locked normal release build passed; `uv run --locked python desktop/native_picker_probe.py` passed with a 40,000-character synthetic objective as well as the existing native-dialog, two-project restart and write-error checks. Fourteen pytest tests, Ruff, mypy and diff checks passed. Forced timeout, broken pipe, process descendants and abnormal desktop shutdown remain untested; this is not a process isolation guarantee. M1-R2 remains unaccepted; USD 0.

## Interrupted-creation feedback

CR-044 adds explicit preserve-and-review feedback when project creation encounters an I/O or SQLite failure after marker reservation, and when opening an incomplete creation marker. On Windows x64 CPython 3.14.3, `uv run --locked python desktop/native_picker_probe.py` observed that message for a synthetic temporary-path collision, retained the sentinel and passed two-project normal-close/restart recovery. Fourteen pytest tests, Ruff, mypy and `git diff --check` passed. This does not prove power-loss durability, race safety or full recovery. M1-R2 remains unaccepted; USD 0.

## Folder guidance and desktop write-error probe

CR-043 adds a window instruction to paste a full path in the Windows folder dialog. A normal Windows release rebuild and `uv run --locked python desktop/native_picker_probe.py` passed the two-project native-dialog restart workflow and observed a desktop `[Errno 13] Permission denied` caused by a synthetic directory occupying the temporary marker path; that directory remained intact. This is one file-collision failure mode, not an ACL or disk-full test, and the founder has not yet verified the new guidance. Windows x64 CPython 3.14.3: 14 pytest tests, Ruff, mypy, Node syntax and diff checks passed. Offline, process isolation, race-safe paths, broader recovery and real-data readiness remain unverified; USD 0.

## Native Windows desktop verification

At baseline `9b98f3370c11ab0f1623e6f83a02b1ffba10d6a2`, agent-observed automated `uv run --locked python desktop/native_picker_probe.py` passed on Windows x64 using the normal Tauri binary: native dialog path entry, two synthetic projects, creation/save, `WM_CLOSE`, restart and recovery of four fields with isolation. The founder separately reported that the dialog opened but the prepared folder was not visible while browsing; that usability issue remains unresolved. Earlier automation attempts failed at page close and CDP reuse; corrected as documented in `desktop/README.md`. Desktop-level write-failure, offline, process-tree isolation and full security remain unverified; the five Windows cache databases remain untouched. See CR-042. USD 0; M1-R2 not accepted.

## Founder-guided normal desktop verification — in progress

At clean `main` `56e8871b15c5633b606717a5a1e1ad31805b6aff`, the existing normal Windows Tauri executable was launched and its responsive window observed. Two newly created synthetic folders under ignored `.desktop-eval-local/` were verified empty. This is setup evidence only: native folder selection, project creation, save, normal close, restart and recovery are not yet verified or reported by the founder. The Windows cache directory was inspected by path, timestamps and size and preserved; its contents and current use are uncertain. A safe desktop write-failure procedure remains under investigation. See CR-041; USD 0.

## Synthetic desktop project integration

From clean `main` at `f39816479db5cea71af99e88b10ca94f31c74538`, a Windows x64 Tauri build with explicit `desktop-test-hooks` passed `uv run --locked python desktop/integration_probe.py`: two synthetic projects, create/save, forced process termination and restart, field recovery, invalid folder, missing project and duplicate project rejection. Native selector opened but its UI Automation descendants were not exposed and two identically named dialogs were observed; real selection and normal user close remain unverified. A normal build without the hook was rebuilt. The previous `%SystemDrive%` tree contained five Windows cache database files; they were preserved because their contents and active use were not established. Python-level simulated write failure remains covered; desktop-level write failure, offline, process cleanup and race-safe paths remain open. See CR-040 and `desktop/README.md`; USD 0.

## Generated Windows cache handling

The unexpected repository-root `%SystemDrive%/` tree generated by the selector probe contains Windows cache databases. CR-039 adds a narrowly scoped ignore rule; the local cache is preserved and is not project source. The selector environment correction still needs verification. M1-R2 remains open.

## Windows selector environment correction

During native selector testing, an unexpected untracked `%SystemDrive%/` directory appeared in the repository. It was preserved, not deleted. CR-038 adds explicit inheritance of Windows system and temporary-directory variables for the selector; the locked Rust release build passed, but the selector has not been retested after that correction. Desktop end-to-end creation/restart, worker isolation and race-safe paths remain unverified. Synthetic data only; USD 0.

## Desktop worker and selector continuation

CR-037 changes worker stdout handling to avoid waiting on an unread pipe, limits message sizes and makes the selector command asynchronous. Windows x64: locked Rust release build, 14 pytest tests, Ruff, mypy and diff check passed. An earlier native-dialog probe displayed a ghosted desktop window; revised automated folder selection did not establish a selected folder. No desktop create/save/restart acceptance, full process cleanup or race-safe isolation is claimed. Synthetic projects only; USD 0.

## Experimental desktop window

CR-036 adds a separate experimental Tauri window with Windows folder dialog, project fields and version-1 Python worker bridge. On Windows x64 the release build succeeded and a CDP probe observed the controls and rejection of Open without a selected folder; 14 Python tests, Ruff, mypy and `git diff --check` passed. The native selector and create/save/restart flow have not been tested end to end, and path identity, process-tree cleanup, race-safe access and offline operation remain unverified. Rust formatting tool was unavailable. Synthetic projects only; M1-R2 remains unaccepted and USD 0 additional expense.

## Desktop request boundary preparation

CR-035 adds a version-1 Python request handler and line-oriented worker for synthetic create/open/save/recover operations. Windows x64 CPython 3.14.3: `uv run --locked pytest` passed 14 tests, including browser regression, two-project isolation and worker error continuation; Ruff, mypy and `git diff --check` passed. The requested Tauri project window and folder picker, caller authorization, controlled worker process and desktop integration have not been implemented or verified. Existing experimental Tauri shell still trusts environment-provided paths and is unsuitable for real data. M1-R2 remains open; USD 0.

## Interrupted project creation recovery

CR-034 adds explicit recovery when creation reached a complete temporary marker and existing matching database; earlier or ambiguous interruption is refused without deleting files. Windows CPython 3.14.3: 12 pytest tests, Ruff lint and format, mypy and `git diff --check` passed. This is a Python-level synthetic test, not a crash/power-loss durability guarantee or race-safe filesystem boundary. Tauri folder selection, desktop IPC, controlled Python startup and desktop end-to-end verification remain incomplete. No real-data readiness or M1-R2 acceptance is claimed; USD 0.

## Experimental project-folder adapter

CR-033 adds project creation, reopening and saving through a versioned marker and existing SQLite workspace in an existing absolute folder. Windows x64 CPython 3.14.3: 11 pytest tests, Ruff, mypy and `git diff --check` passed, including browser regression, two synthetic folder projects, invalid paths and simulated marker replacement failure. An interrupted create leaves an incomplete marker and requires recovery; filesystem race protection is not established. The adapter is not connected to Tauri. Native folder selection, controlled worker startup and end-to-end desktop recovery remain incomplete. No real project data, framework acceptance or expenditure.

## Project service continuation

Project create, open and save operations are available behind the Python application service and SQLite adapter; the existing browser save route uses that service. Windows x64 CPython 3.14.3: nine pytest tests, Ruff, mypy and `git diff --check` passed. Synthetic tests cover reopening a store, isolation across stores, missing projects and failed validation. See CR-032. Tauri folder selection, secure worker launch, actual write-failure handling and desktop restart recovery remain incomplete. M1-R2 remains unaccepted; USD 0.

## Founder selection and desktop increment

The founder selected Tauri as the initial experimental desktop framework and authorized the first project-folder workflow. This does not waive the unresolved G1 security, offline, packaging and accessibility evidence or accept M1-R2. Project creation is extracted through a Python application service and repository contract; the desktop interface, folder selection, restart recovery and hardened worker launch remain incomplete. On Windows x64 with CPython 3.14.3, `uv run --locked pytest` passed 8 tests, `uv run --locked ruff check src tests experiments`, `uv run --locked mypy`, and `git diff --check` passed. See CR-031. USD 0.

## Time-limited desktop readiness review

From clean `main` at `22216a514b20fa77ae0b76723bdf95ad19d73e44`, source inspection identified experimental worker-path environment trust and inherited child environment as unresolved production security concerns. No installer tool was found via the documented PATH search; comparable installers, offline operation, removal and hard security/accessibility gates remain unverified. A narrow build-script keyword scan is not a security audit. See CR-030 and `DESKTOP_EXPERIMENT.md`. Tauri remains a conditional investigation candidate, not a selected framework; founder G1 and milestone acceptance remain open. USD 0.

## Provisional desktop comparison for founder review

From clean `main` at `f91eeef6f78f66cae8393ed6f05645d480a69d0c`, the existing measurements and five MPL-2.0 Cargo graph roles were consolidated in `DESKTOP_EXPERIMENT.md` (CR-029). The provisional recommendation is to investigate Tauri first; G1 hard gates remain incomplete, and no framework has been selected or milestone accepted. Comparable installers, offline, actual 200% usability, broader security, license notices and individual build-script reviews remain open. The first project-folder workflow and later optional supervised AI increment are proposed for founder review. USD 0 additional expenditure.

## Rust advisory lookup

From clean `main` at `9eb5f5b30190392a941c5b6e52fa22dcd76867c1`, OSV batch queries for the 222 registry package versions in the Windows-filtered Cargo graph returned no vulnerability IDs. See CR-028 and `DESKTOP_EXPERIMENT.md`; this is a point-in-time lookup, not a full dependency or application audit. Individual scripts, notices, maintenance, packaging, offline, cold-start, accessibility and security checks remain open. USD 0 additional expenditure.

## Windows Rust metadata continuation

From clean `main` at `d609f9f89312641c07890a615d302b00c86339d6`, locked Cargo metadata resolved 223 Windows-filtered nodes, including 33 custom-build targets and five MPL-2.0 declarations. Individual script review, third-party notice assessment and Rust advisory scanning remain pending; see CR-027 and `DESKTOP_EXPERIMENT.md`. Framework selection and acceptance remain open; USD 0.

## Extracted portable workflow

From `fede84d2d5ecb5de92c419849b68ee0b3ac6cc49`, both previously inventoried ZIPs were extracted into new local experiment directories and completed synthetic list, read, cancel, result and restart workflows with external Python; Tauri additionally used installed WebView2. The first extraction attempt failed due to an unsupported argument; the corrected run passed with exit 0. See CR-026 and `DESKTOP_EXPERIMENT.md`. Network isolation, installation/removal, orphan-process checks, accessibility, security and complete dependency review remain open. USD 0.

## Portable experiment archive inventory

From `main` at `ef29c32f47a05e1d70e5f932f44b4dcbe24d359c`, portable ZIPs were assembled from the existing Electron runtime/prototype and Tauri release executable/worker; both passed archive CRC checks. They exclude Python, launcher and license notices, and Tauri excludes WebView2; no installation, removal or offline execution was tested. See CR-025 and `DESKTOP_EXPERIMENT.md`. M1-R2.2 and founder framework selection remain open; USD 0 additional expenditure.

## Keyboard and scale probe

From `main` at `f62edde67f899cbb1da3812354d5c07c776df0af`, both experimental shells exposed six buttons in keyboard focus order and activated the sample-read action with Enter. CDP scale 2 was reported as 1 in Electron and 2 in Tauri; the first Tauri close timed out until scale was reset on the second attempt. Actual 200% usability and accessibility conformance remain unverified. See CR-024 and `DESKTOP_EXPERIMENT.md`. Packaging, offline operation, cold start, security and dependency gates remain open; USD 0.

## Worker junction probe

From clean `main` at `069ffd2226a140352675485a408046316059b837`, a synthetic Windows junction from the worker's `files` path to an outside directory was rejected as `invalid_fixture`; the outside sentinel remained unchanged. This does not validate either shell's security boundary. See CR-023 and `DESKTOP_EXPERIMENT.md`. Cold starts, packaging, offline operation, accessibility, broader security and dependency review remain open; USD 0 additional expenditure.

## Partial Rust dependency inventory

From clean `main` at `9e4e0b647808f9e4f394833242b3b879d86ddbb0`, Cargo offline metadata failed because an archive was not cached. A local manifest inventory covered 222 of 378 lock entries and identified 32 build-script candidates and five MPL-2.0 declarations for later review. See CR-022 and `DESKTOP_EXPERIMENT.md`; no complete license or advisory assessment is claimed. Packaging, cold start, offline operation, accessibility and security checks remain open. USD 0 additional expenditure.

## Active workload continuation

From clean `main` at `7d877ffe27a151766ab57b220bdaa5ac8cc78bee`, one equivalent synthetic digest per desktop prototype produced four process-tree samples and a successful result. See CR-021 and `DESKTOP_EXPERIMENT.md` for raw aggregate observations and measurement limits. Cold starts, packaging and installation/removal, offline operation, accessibility, security and dependency reviews remain open. Framework selection and M1-R2 acceptance remain with the founder; additional monetary expense USD 0.

## M1-R2.2 continuation

Starting `main` and remote: `7f413121ede924947f2773ede56cd74fedbe7221`, clean. The existing five idle observations per candidate are retained. A current npm advisory query found zero reported advisories for its graph, and a synthetic direct worker request probe rejected an unknown traversal action and continued handling valid requests. See `DESKTOP_EXPERIMENT.md` and CR-020 for limitations. Active workload, cold starts, comparable installation/removal and offline tests, accessibility, shell security, and Rust dependency review remain open. PR #1 was merged; G1 framework selection and M1-R2 acceptance remain pending. Additional expenditure: USD 0.

## M1-R2 experiment execution — 2026-12-19 with 2026-12-20 update

- The founder authorized reviewed desktop experiment dependencies and the necessary Microsoft C++ compiler. The active branch began this continuation at `2429346df747b9df5aa73685064baec1261aca9d`; no unrelated local changes were present. The existing PR #1 remains open/draft; founder review and framework choice remain distinct gates.
- npm packages Electron 45.8.2 and Tauri CLI 2.13.1, plus Rust/Cargo 1.100.1, were installed in the ignored `.desktop-eval-local/` directory. npm lifecycle scripts were disabled during package installation; Electron's reviewed official installer was run explicitly. The npm audit returned no known vulnerabilities at that time; full Rust dependency and binary advisories/license audit is not complete. MSVC Build Tools 2022 17.14.47 with C++ workload was installed machine-wide after the founder's explicit authorization; Visual Studio reports `isComplete=1`. The C: free space observed before/after decreased by approximately 8.2 GB; unrelated activity means that is not an exact installed-size measurement. No global PATH was changed. Additional cash expenditure remains USD 0.
- The prototype shells use one synthetic interface and Python worker. On Windows x64, each completed a browser-automated list/sample, cancellation without output, digest creation, close/restart and result-recovery probe. Tauri built a release executable; Electron ran its unpackaged distribution. The first Tauri build and two earlier Electron automation approaches failed and were corrected; details are in `DESKTOP_EXPERIMENT.md`. Seven pytest tests passed, Ruff lint/format passed (19 Python files), mypy passed (18 source files), Node syntax checks and `uv lock --check` passed. These are functional probes only.
- The common desktop protocol was committed before desktop measurements. Ten alternating observed warm starts per candidate completed (Electron median 9.565 s, Tauri median 1.414 s). Five 60-second idle and approximately 30-second process-tree CPU intervals per candidate are now recorded; one transient Electron snapshot failure was excluded and successfully repeated. Raw warm and aggregated idle observations, artifact boundaries and instrumentation limitations are in `DESKTOP_EXPERIMENT.md`. These partial observations are not a framework decision or a valid complete distribution comparison.
- Packaging, offline, accessibility, security, cold starts, active workload and G1 selection remain pending. Full Rust transitive license/advisory/build-script review also remains pending. Following the founder's main-first workflow instruction, PR #1 is the integration path for this current branch. Preserve it until the reviewed changes are merged, then delete its local and remote work branch. M1-R2 remains unaccepted; M2–M7 are gated.

## M1-R2 review and experiment preparation — 2026-12-19

- At session start `main` and live `origin/main` were `55ec2d1494155306f1e9b8b7b4ead0fc8517f735`, with a clean worktree. The live `implementation/desktop-baseline-ef-ab-002` branch was `8711d1553b1b22ce0320cd3dc0deef5ce2ee5ec7`; PR #1 was open and draft. This review continues on that branch, without merging or accepting G0 on the founder's behalf.
- Automated decision-register inspection found all 65 expected IDs, once each. The realignment changes 27 documentation files relative to `main`; it preserves source, tests, lock and historical M0/M1-R1 evidence. The supersession notes distinguish browser history, the new desktop direction, and separate milestone gates. The reconstructed activity/indicator descriptions and PP-006–PP-015 remain explicitly pending reconciliation. M1-R2.1 technical review is in progress; founder PR review remains pending.
- With existing locked tools on Windows 10 x64 CPython 3.14.3 / uv 0.13.7, `uv run --locked pytest` passed 5 tests; Ruff lint and format (12 files), mypy (12 files), and `uv lock --check` passed. This is a regression check of existing M1-R1 code, not desktop validation or acceptance.
- M1-R2.2 criteria and host/tool observations are frozen in [DESKTOP_EXPERIMENT.md](DESKTOP_EXPERIMENT.md) before desktop measurements. WebView2 and Node/npm were observed; Rust, Cargo, Electron, Tauri and MSVC build tools were not found through the documented discovery checks. Material toolchain/dependency review and founder authorization are required before installation. No equivalent desktop prototypes or desktop resource measurements have yet run; no candidate has been selected. Actual effort/remaining effort and scheduling remain TBD. Additional cash expenditure: USD 0.
- The shared synthetic fixture generator creates a new directory with 8,192 deterministic bytes and 100 small files and refuses existing targets. `uv run --locked pytest` passed 6 tests; Ruff lint/format and mypy passed on 14 files; `uv lock --check` passed. See CR-013 and the desktop experiment protocol. These checks do not constitute a desktop prototype or a framework measurement.
- Next: complete reproducible synthetic workload preparation, obtain permission for reviewed experiment-only dependencies and any required system-level compiler installation, execute equivalent experiments, then present evidence for founder framework selection. M2–M7 remain gated; no provider, production deployment, or sensitive project transfer was activated.

## Current report — 2026-12-19

**Active direction:** M1-R2 Intelligent Desktop Workspace, EF-AB-002. **Work state:** M1-R2.1 realignment In Review; M1-R2.2 Ready after documentary review. **Founder direction:** transition from planning to implementation, no rebuild. **Base:** `55ec2d1494155306f1e9b8b7b4ead0fc8517f735` verified through repository connector. **Documentary work:** decision consolidation, reconciliation, formulation/viability, scope, requirements, architecture, WBS/gates, agent guidance. **Document checks:** 22 DT/DI + 43 later distinct numbered decisions; EAP 57 draft activities, MML 47 candidate indicators, M1-R2 58 draft package slots. These counts do not establish verbatim reconstruction of the original worksheets. **Technical verification:** historical M1-R1 Windows evidence retained, no new product runtime tests or desktop/provider experiments run by this document change. **Spend:** no new paid resources; authorized extra cash USD 0. **Founder acceptance:** M0 accepted; M1-R1 acceptance pending; EF-AB-002 conceptual approval only; M1-R2 acceptance not requested. **Remaining:** review documentary realignment, execute equivalent Tauri/Electron experiments, freeze framework choice, implement R2 incrementally. Actual/remaining effort, weekly capacity, calendar forecast and PP-006 details TBD; later milestones gated.

The previous status report follows as historical evidence, not the active scope.

**Reporting date:** 2026-12-10

**Current milestone:** M1 — Intelligent Project Workspace
**Overall status:** Implementation and Windows verification in review; founder-authorized with USD 0. M1 acceptance is pending.
**Last verified application commit:** `d85fdcab1683c3055275cf8b24436a5acbdde2ac` (`feat(workspace): add private local project workspace`). The current review package adds automated tests and evidence documentation afterward.
**Historical baseline for the original M0 documentation session:** `fadfb98413208544250947101001f358d8cbfdfc` (`docs: consolidate technical design baseline`), recorded as clean and aligned at that session's start. This is not the subsequently published M0 baseline.

**Published M0 baseline:** `3f9b8ae14a44aad5c6fe61d5f359e40e8530a85c` (`docs: establish M0 project management baseline`), committed 2026-12-08 19:08:54 -05:00.
**Cross-platform verification baseline:** `94560ba31ef6a2e1500d85a08f0db1206b235b6e`; local and live `origin/main` matched before the prior platform checks.
**Current M0 correction session:** started from clean local and remote `main` at `e710f4599b085fa59c3cd727ca4bee74b345f63a`; line-ending correction commit under verification: `0cc8079a4aa2a89f24903ff9faa015c1dbbef962`.

**Repository state at founder-review start (2026-12-08):** local `main` and `origin/main` both resolve to `3f9b8ae14a44aad5c6fe61d5f359e40e8530a85c`; read-only `git ls-remote origin refs/heads/main` returned the same remote SHA; worktree clean before that review's edits.
**M0 technical closure session baseline (2026-12-08):** local `main` and `origin/main` were independently verified at `508ab3e448d6975db7588082f9cc00a3c3834c1d`; the working tree was clean. The M0 technical foundation was subsequently committed as `e72de9ed812cd766b0f0e5589f71b829fd20ba15` and pushed to `origin/main`. The published remote ref was verified at that commit after push.
**Authority:** M0 was accepted by the founder on 2026-12-10 using the Windows and Linux evidence summarized in `M0_ACCEPTANCE.md`; macOS was deferred. The founder separately authorized bounded M1 on Windows with USD 0. M2–M7 remain unauthorized.

## Executive status

M0 is accepted on the evidence at `0cc8079a4aa2a89f24903ff9faa015c1dbbef962`: Windows x64 CPython 3.14.3 / uv 0.13.7 verification was recorded in the published follow-up `666c5eda3ec6e7aa95fdbee3f53f5e7d4947092c`; Linux x86-64 CPython 3.12.16 / uv 0.13.13 checks are founder-supplied, not Codex-run. macOS remains deferred. This does not establish the full Python matrix, app security, engineering validity or production readiness. M1 implementation and the defined Windows workflow are implemented and technically checked; founder acceptance remains pending. No M2+ implementation is authorized.

## Work package status

| Package | Work state | Documentary completion | Technical verification | Founder decision | Unresolved / blocked work |
|---|---|---|---|---|---|
| M0.1 Project Management Foundation | Accepted | Records present; evidence dimensions refined | Internal links/format checks passed | M0 accepted 2026-12-10 | Founder effort/capacity and dates remain TBD. |
| M0.2 Documentation and Decision Consolidation | Accepted | Review corrections documented and recorded in CR-002 | Link, formatting, and cross-document checks passed | M0 accepted 2026-12-10 | No blocker to M0 acceptance identified by founder. |
| M0.3 Technical Research and Technology Selection | Accepted | M0 toolchain selection and package rationale documented | Windows and founder-supplied Linux checks; exact platform limits in acceptance record | M0 accepted 2026-12-10 | Full Python/platform matrix and publisher provenance not established. |
| M0.4 Development Infrastructure | Accepted | LF rule and evidence recorded | Windows corrected-SHA clean-copy checks passed; Linux checks founder-supplied on same SHA; macOS deferred | M0 accepted 2026-12-10 | No broader platform claim. |
| M0.5 Skills and Tool Governance | Deferred | Adoption gates documented | No external skills installed; full manifest audit incomplete | Deferred by scope | Skill installation remains separately gated. |
| M0.6 Security and Quality Foundation | Accepted | Plans and controls documented | M0 package verification only; no application security tests | M0 accepted 2026-12-10 | Runtime security is not established by M0. |
| M0.7 Milestone Verification and Acceptance | Accepted | Founder acceptance recorded with attribution and scope limits | Windows checks recorded; Linux evidence supplied by founder; macOS deferred | Accepted 2026-12-10 | No claim beyond the M0 technical foundation. |
| M1.1–M1.4 Workspace implementation | In Review | Scope, implementation boundaries and evidence draft recorded | 5 pytest tests; Ruff lint/format; mypy; lock check; Edge create/restart/download/isolation and 390px responsive checks passed on Windows x64 CPython 3.14.3 | M1 acceptance pending | Windows x64 only; assistant disabled; no M2+ behavior; dependency advisory scan not repeated for M1 lock. |
| M1.5 Integrated browser acceptance | In Review | Synthetic scenario and commands recorded in `M1_ACCEPTANCE.md` | Real Edge flow passed across server stop/restart; two-project isolation, blank pending value and exact attachment bytes verified | M1 acceptance pending | No Linux/macOS M1 evidence; no application security, accessibility-conformance, engineering-validity or production claim. |

## M0 accepted; M1 implementation in review

- DT-001–DT-010 and DI-001–DI-012 recorded in `docs/DECISIONS.md`.
- Technical architecture, security, validation, photovoltaic scope, and REF-PV-001 boundaries documented.
- M0 charter, scope, WBS, dependency schedule, risk/issues, traceability, change, quality/resource/budget and lesson records are documented; founder accepted M0 on 2026-12-10.
- Documentation being present, technical verification of software behavior, and the founder's acceptance decision are separate states. The M0 baseline was published at `3f9b8ae`; `fadfb98` records the earlier work session's starting point only.

## M1 implementation and verification session

- Local `main` and `origin/main` started at `3b3cff8996be7ba0d6c65291289e0492e60e1035`; live `origin/main` matched before work. The dependency selection was published as `eb9120e4d6d7d39b9bae4e50d4f255b5b37a3a22` (`chore(deps): lock M1 web and browser test packages`), application code at `d85fdcab1683c3055275cf8b24436a5acbdde2ac` (`feat(workspace): add private local project workspace`), and tests/synthetic fixture at `7268b566b5de2968ca34869bdbbbe2a2774d5166` (`test(workspace): cover persistence and upload boundaries`). Each commit has a specific preceding change-register entry.
- Windows x64 host: Windows 10 build 19045, CPython 3.14.3, uv 0.13.7, Microsoft Edge 158.0.4370.61. The committed app bound to `127.0.0.1:5000`, with debug and reloader off.
- `uv lock --check` passed; pytest passed 5 tests; Ruff lint and format checks passed; mypy passed 12 source files. A targeted upload test also passed after correcting its test-client file object to `BytesIO`.
- The real Edge scenario created synthetic project `Taller Horizonte — cubierta piloto`, with objective, scope, exclusions, activity, 8.4 m confirmed sample measure, 0.8 m assumed restriction, blank pending annual demand, and synthetic text attachment. After stopping and restarting the server against the same data directory, the browser recovered all records and downloaded byte-identical fixture content. A second project had no first-project records; the 390 px page had no horizontal overflow; the assistant remained visibly off.
- Synthetic browser database, attachment directory and coordination URL were removed after verification. No real project data was used or transferred. USD 0 spent; no provider, CI, deployment or external integration activated.
- M1 is not accepted. Linux/macOS M1 execution, M1 dependency advisory scanning, formal accessibility conformance, application security audit, and all M2+ behavior remain unverified or out of scope. Founder review is the next gate.

## Resource, time and budget

- Initial authorized monetary budget: USD 0.
- Recorded monetary expenditure to date: USD 0.
- This M1 session used reviewed PyPI packages, local Windows storage, and an installed local Microsoft Edge browser. No paid API, subscription, deployment or infrastructure was activated; monetary expenditure remains USD 0. No project data was transferred externally.
- Founder capacity, person-hours, hardware/RAM/GPU availability, and target dates: unknown / TBD.
- No estimates of project completion or milestone dates are claimed.

## Risks and blockers

- M1 implementation is authorized only for the bounded Windows-local scope; M1 acceptance remains pending.
- M0 platform evidence remains limited to Windows x64 CPython 3.14.3 and founder-supplied Linux x86-64 CPython 3.12.16; macOS is deferred. M1 has only been tested on Windows x64 CPython 3.14.3; Linux/macOS M1 execution is unverified.
- The original SHA reproduced Ruff's CRLF failure under Git `core.autocrlf=true`. The scoped `.gitattributes` rule fixed it in a fresh Windows clone on `0cc8079a4aa2a89f24903ff9faa015c1dbbef962`; do not change global Git settings. macOS and corrected-SHA Linux checks remain open.
- Package hashes provide artifact integrity checks, but full publisher provenance attestation was not established; `uv audit` is experimental and its clean result is limited to known advisories/statuses at audit time.
- Model/provider, remote data policy, hardware targets, PV method/boundary, tolerance and reference data permissions remain open.
- External source pages often expose mutable branch tips; pin exact revisions before adoption.

## Next authorized actions

1. Review the M1 implementation, checks, privacy boundary and acceptance evidence.
2. Commit and push the specific test/evidence review package under the standing instruction.
3. Present M1 evidence for founder acceptance. Do not begin M2.

## Initial M0 documentation review — historical record

- Founder disposition: favorable with corrections required; M0 not accepted; M1 remains unauthorized.
- Local and remote repository state was independently checked before edits and matched at `3f9b8ae14a44aad5c6fe61d5f359e40e8530a85c`; worktree was clean.
- Scope: status chronology, Python-first authority wording, Python readiness evidence, evidence-state distinctions, M0 acceptance blockers, and the pre-commit documentation/change-register rule (CR-002).
- Documentation edits were verified with the checks listed below. These checks are not engineering software verification or founder acceptance.

## Founder review correction session — historical record

- This preceding session started at `3f9b8ae14a44aad5c6fe61d5f359e40e8530a85c`, before the later published baseline `508ab3e448d6975db7588082f9cc00a3c3834c1d`.
- Its scope and evidence are historical; the M0 technical closure evidence below supersedes its statements about no package installation and no runtime smoke test.

## M0 technical closure session verification

- Before changes, local `HEAD`, `origin/main`, and live `git ls-remote origin refs/heads/main` were all `508ab3e448d6975db7588082f9cc00a3c3834c1d`; worktree was clean.
- `uv 0.13.7`, local CPython 3.14.3, `.venv`, and 13 development packages were used. No global Python was changed.
- `uv lock --check` passed; `uv sync --locked --reinstall` removed and reinstalled the pinned package set. This used the local cache and did not recreate a new empty environment directory.
- `.venv` Python 3.14.3: pytest 9.2.0, 1 passed; Ruff 0.17.6 check passed; Ruff format check passed (5 files); mypy 2.4.1 passed (5 source files).
- `uv audit --locked` reported no known vulnerabilities/adverse statuses across 13 packages at the time of checking. It is experimental and is not a complete security assessment. CycloneDX export omitted license fields; it is not treated as license evidence.
- A Python-based Markdown pass checked all 31 Markdown files: relative internal links resolved and fenced code blocks were paired. `git diff --check` passed. Git emitted only LF-to-CRLF normalization warnings for tracked files.
- Only Windows x64 CPython 3.14.3 was executed. Python 3.12/3.13 and other OS/architecture combinations remain unverified. No scientific package, Hypothesis, skill, model, provider, proprietary tool, or M1 functionality was installed, activated or implemented.
- Monetary expenditure: USD 0. No external AI or paid service was used; the advisory check sent public package metadata to its service and no private project data.
- Commit `e72de9ed812cd766b0f0e5589f71b829fd20ba15` (`Build reproducible M0 Python foundation`) was created in English and pushed to `origin/main`; local `main`, `origin/main`, and live remote ref matched after publication. The project documentation and change register were updated before that commit.
- M0 acceptance remains Pending; M1–M7 remain unauthorized. The technical verification evidence does not constitute founder milestone acceptance.

## M0 cross-platform verification session — 2026-12-10

- Before testing, local `main`, `origin/main`, and live remote `main` matched at `94560ba31ef6a2e1500d85a08f0db1206b235b6e`; the original worktree was clean.
- Windows verification at original SHA `94560ba` reproduced the Ruff format failure under `core.autocrlf=true`; full original results remain above in `M0_ACCEPTANCE.md`.
- The correction session started from `e710f4599b085fa59c3cd727ca4bee74b345f63a`. Commit `0cc8079a4aa2a89f24903ff9faa015c1dbbef962` adds only `.gitattributes` (`*.py text eol=lf`) plus its pre-change register entry. Windows host: Windows 10 version 10.0.19045-SP0, AMD64, CPython 3.14.3, uv 0.13.7 (`316c827e0`). A fresh detached clone used a new empty uv cache and local `core.autocrlf=true`; `git ls-files --eol` showed `i/lf w/lf attr/text eol=lf` for all five Python files.
- On corrected SHA, `uv sync --locked`, `uv lock --check`, pytest (1 passed), Ruff lint, Ruff format (5 files formatted), mypy (5 source files), and `git diff --check` all passed on Windows.
- Linux x86_64 clean installation at original SHA `94560ba` with CPython 3.12.16 and uv 0.13.13 remains founder-provided evidence. No Linux environment was available to repeat at the corrected SHA; the only WSL distribution listed was the Docker Desktop utility distribution, which was not started. The OS distribution and full test command outputs remain unverified.
- macOS could not be accessed. Corrected-SHA reproduction steps are documented in `M0_ACCEPTANCE.md`; no macOS claim is made.
- After documentation updates, `git diff --check` passed and the Markdown validation script checked all 31 repository Markdown files for relative internal links, table-width consistency, and paired fenced blocks; all passed.
- No dependencies were installed in the primary worktree; fresh test clone and uv cache were disposable verification environment data under temporary paths. No service/CI was activated and no M1 implementation occurred. Monetary expenditure remains USD 0.
- M0 acceptance remains Pending. The Windows formatter failure and unavailable macOS evidence are open M0 verification issues; founder review and any remediation authorization remain outstanding.
