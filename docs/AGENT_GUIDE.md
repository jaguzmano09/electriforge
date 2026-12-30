# Agent-oriented execution and knowledge guide

The experimental folder adapter provides explicit recovery for a complete temporary marker and matching database. It preserves ambiguous interrupted folders and does not provide race-safe filesystem isolation. Tauri project IPC and controlled Python startup remain to be implemented; use synthetic data only.

The version-1 Python request handler and line-oriented worker are experimental and do not authorize project paths. Do not expose them to untrusted callers until folder authorization, process isolation and controlled startup are implemented. The existing comparison shell is not the requested project desktop interface.

`desktop/` contains a separate experimental Windows Tauri project window (CR-036). Its folder dialog and project actions still require end-to-end verification; the fixed local worker/interpreter paths and reduced environment do not establish trusted binaries, race-safe paths, network isolation or process-tree containment. Use synthetic folders only and preserve the comparison prototype.

P0 issue I-012 remains open but partially mitigated: a Windows Job Object terminated observed Python direct and grandchild processes after normal and forced desktop closure while synthetic SQLite was locked. CR-048 demonstrates a standalone job-list nested-job case, but the Rust stable `Command` API cannot use this attribute; the existing launcher and its launch-crash gap remain. Do not authorize real project data or claim complete isolation. See CR-046–CR-048 and `desktop/README.md`.

CR-049 adds an explicitly enabled deterministic synthetic intake fixture, not an AI model. It receives only user-entered context, returns an unpersisted proposal, and requires separate apply-to-form and save actions. Clear pending proposals on context/project changes; keep the browser assistant disabled and do not activate real providers without their separate review. See `desktop/README.md`.

CR-050 identifies an already installed local Ollama/model candidate and records founder authorization for a temporary synthetic-only test. The prerecorded evaluation and 3 GiB available-RAM startup guard are in `docs/project-management/evidence/AI_INTAKE_EVALUATION.md`; the guard did not pass during this session. Do not infer provider quality or operational readiness, transmit real data, use credentials or activate remote services from this authorization.

CR-051: the founder subsequently directed a single synthetic-only attempt below the conservative 3 GiB margin. During A1 the 256 MiB watchdog terminated the temporary job before a response; A2–A5 were not run. Preserve the raw evidence, distinguish this resource stop from a model-quality result, and reassess memory before a new attempt. No real provider is connected to the desktop. I-012 remains open.

CR-052: a separately preregistered second attempt after available RAM rose above 3 GiB returned five parseable local-model outputs; strict review passed only A3, with A5 misinterpreting injected text. The fixed all-five quality gate was not met. Preserve both runs and do not present this candidate as accepted or integrated. See `docs/project-management/evidence/AI_INTAKE_EVALUATION.md`.

CR-053 adds asynchronous synthetic worker supervision with cancellation and bounded timeout; user actions and explicitly supplied project data remain distinct, and document ingestion and real-model activation remain unavailable. UI doubles and real supervisor cancellation are separate evidence. Future retests use the preregistered `docs/project-management/evidence/AI_INTAKE_HOLDOUT.md` and must retain the original A1–A5 results. I-012 remains open.

CR-054 adds desktop activities, assumptions and pending-information lines in a separate `desktop_management` SQLite table. Desktop saves compare project ID and revision in one transaction; synthetic proposals carry the project revision and are rechecked before application. The legacy direct worker save remains unversioned for compatibility, and the browser's existing records are not merged with desktop records. This is not immutable history or a complete revision-bound approval/security boundary. See `docs/project-management/evidence/M1_R2_MANAGEMENT_001.md`; I-012 and request-start recovery remain open.

CR-055 supersedes CR-054's unversioned-worker limitation: worker, browser definition updates, project service and folder helper now require revision-aware writes. The desktop can explicitly preview browser-only workspaces read only, retaining duplicates and conflicts without automatic migration. Requirements, decisions and risks are stored separately with user-entered status/description. Historical browser and desktop records remain distinct; use the backup and recovery guidance in `desktop/README.md`. I-012 and request-start recovery remain open; see `docs/project-management/evidence/M1_R2_COMPATIBILITY_001.md`.

CR-056 mitigates the abandoned unstarted assistant slot using a five-second expiry checked on the next request; it does not resolve I-012. Browser revision conflicts now show a transient draft against saved fields, and a synthetic-only closed-project backup/restore CLI verifies SQLite and attachment integrity without overwriting destinations. No power-loss, concurrent-writer or real-data guarantee follows. See `docs/project-management/evidence/M1_R2_RECOVERY_001.md`.

CR-057 adds a project-local, revision-checked WBS document with package codes, parent references and links to uniquely named desktop activities. Existing browser activities remain separate. Renaming or duplicating a linked activity without updating its link is rejected, including for older clients. This is not an immutable history or complete WBS dictionary; see `docs/project-management/evidence/M1_R2_WBS_001.md`. I-012 and backup/real-data limitations remain open.

**Canonical architecture:** EF-AB-002. This guide complements, never overrides, [AGENTS.md](../AGENTS.md), the [decision register](DECISIONS.md), [requirements](REQUIREMENTS.md), [desktop baseline](architecture/DESKTOP_BASELINE.md), and [M1-R2 plan](project-management/milestones/M1_R2_IMPLEMENTATION_PLAN.md).

## Distinguish agent roles

Development agents (Codex and other reviewed development tools) modify the repository within founder authorization. Runtime engineering agents use typed operations controlled by ElectriForge, whose outputs are untrusted proposals. Neither approves its own work, grants itself rights, acts as project sponsor or certifies engineering. Development-agent skills and runtime skills have separate trust, installation, version and approval lifecycles.

## Session contract

Read authoritative records in AGENTS.md order; establish git branch/SHA, worktree status, active gate, decision/requirement/WBS IDs, assumptions, permitted tools/data and acceptance criteria. Work on a bounded increment; preserve existing code and history. If a detail is unknown, mark TBD and proceed only where safe. Do not spend, transmit external data, install unreviewed dependencies or override controls. Audit candidate skills/frameworks before running them. Record evidence before committing; require real tests, not imagined results.

Each session leaves a resumable checkpoint in [PROJECT_STATUS](project-management/PROJECT_STATUS.md) and [CHANGE_REGISTER](project-management/CHANGE_REGISTER.md):
- active milestone/package, actual base/head SHA and changed files;
- decision/requirement links, implementation intent, alternatives and unresolved assumptions;
- exact commands, observed outputs, environment, evidence file and limitations;
- risks/issues, actual spend, estimated/actual/remaining effort (unknown = TBD);
- remaining work, next allowed action, blocked actions and required human approval.

The [traceability register](project-management/REQUIREMENTS_TRACEABILITY.md) links requirements to tests and evidence. Use stable Markdown headings/IDs and structured tables; structured schemas/manifests may be added when justified. Do not copy full specifications into multiple agent prompts or issues; link authoritative sources and version them.

Knowledge remains scoped: general science, reviewed specialization knowledge, private project records, private lessons, and approved shared knowledge. Never expose actual projects, credentials, drawings, provider prompts or copyrighted standards in public repository files, even if a local agent can read them.

## Codex kickoff

Start M1-R2.1 review, then the equal Tauri/Electron experiment (M1-R2.2). Respect gate G1: no framework is preselected. After founder selection, implement the native shell and Python application boundary progressively, preserving the historical browser regression. The detailed work order is [M1-R2](project-management/milestones/M1_R2_IMPLEMENTATION_PLAN.md). Keep English repository records and report to Javier in Spanish.

## Desktop activity identity handoff

CR-058 adds explicit, revision-checked migration of uniquely resolvable desktop activity/WBS links to project-local IDs; see `project-management/evidence/M1_R2_ACTIVITY_IDENTITY_001.md`. Preserve ambiguous legacy data for review, historical browser records separately, and reject stale saves. Project revision is not immutable history. I-012, backup/filesystem limitations and synthetic-only restrictions remain open.

## Desktop WBS dictionary handoff

CR-059 adds an optional per-package dictionary, saved transactionally with the project revision. Package codes connect dictionary records to the hierarchy; preserve old-client data and reject orphaning edits. See `project-management/evidence/M1_R2_WBS_DICTIONARY_001.md`. I-012 and synthetic-only, backup and filesystem limits remain open.

## Desktop activity dependency handoff

CR-060 stores optional duration estimates and predecessor links using stable project-local activity IDs with revision checks. Preserve unknown values, older-client compatibility and graph validation. The displayed dependency order is not a schedule. See `project-management/evidence/M1_R2_ACTIVITY_DEPENDENCIES_001.md`. I-012 and synthetic-only, backup and filesystem limits remain open.

## Experimental critical-path handoff

CR-061 adds a read-only, revision-bound calculation of a synthetic project critical subgraph under explicitly defined continuous elapsed-time assumptions. Preserve missing durations as unknown and distinguish 24-hour elapsed days from working days. The calculation does not schedule dates or allocate resources. See `project-management/evidence/M1_R2_CRITICAL_PATH_SPEC_001.md` and `M1_R2_CRITICAL_PATH_EVALUATION_001.md`. I-012 and synthetic-only, backup and filesystem limits remain open.

## Synthetic PV project integration

The bounded synthetic AC energy balance can be saved through the version-1 project worker using explicit source, AC boundary and UTC kWh interval inputs. The SQLite record contains original inputs, assumptions, method and project revisions. Native Windows compilation and desktop verification remain pending; see `project-management/evidence/PV_PROJECT_INTEGRATION_001.md`. The desktop UI displays only the latest stored record; this is not immutable history, engineering validation, a PV production model or authorization for real data. I-012 remains open.
