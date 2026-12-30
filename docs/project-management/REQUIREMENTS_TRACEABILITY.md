# Requirements Traceability

> **Bounded synthetic PV increment:** DT-003, DT-004, DT-005 and DI-007 trace to the synthetic AC energy balance, versioned project request and project-scoped record. Python boundary and UI doubles were checked on Linux; native Windows Tauri integration, full suite, independent engineering review and real-data readiness remain unverified. See [evidence](evidence/PV_PROJECT_INTEGRATION_001.md). This does not accept M1-R2 or broadly authorize M2/M3.

**M1-R2 continuation:** Founder selected experimental Tauri on 2026-12-20. DT-005/DI-005 project state and DT-009 application boundaries map to `application/projects.py`, the SQLite adapter, and CR-031. The desktop project-folder workflow and its tests remain pending; M1-R2 acceptance and G1 security/package/offline/accessibility evidence are not implied.

CR-032 extends the same contract with project open and save; synthetic SQLite tests cover store reopening and project isolation. The native folder workflow, process controls and end-to-end desktop acceptance remain pending. These project records provide a future anchor for Logical Framework, WBS, schedule, budget, risk and reporting records; none is implemented by this change.

CR-033 introduces an experimental folder persistence adapter and synthetic tests for create/reopen/isolation/invalid inputs and a simulated marker write failure. DT-005 and DI-005 remain only partially implemented for desktop until the native UI, recovery and security controls are verified.

CR-034 adds explicitly requested recovery for the complete temporary-marker stage; ambiguous earlier interruptions are preserved and refused. Desktop integration, crash durability and race-safe isolation remain unverified.

CR-035 adds versioned Python request handling for the project folder operations. This is preparation only: Tauri UI, controlled process startup, project-folder authorization and end-to-end desktop verification are pending.

CR-036 adds an experimental Tauri window and selected-folder bridge for DT-005, DT-009, DI-005 and DI-006. Only startup and the missing-folder error have been observed at desktop level; end-to-end recovery, path/process security and production readiness are unverified.

CR-037 bounds worker messages and reads stdout concurrently; the selector command is asynchronous. Full desktop selection, recovery and process/filesystem security evidence remains pending.

CR-040 provides automated Tauri/Python/SQLite integration evidence for two synthetic projects and recovery after forced process restart using an explicitly compiled test-only folder hook. Native selection, graceful close, actual desktop write failures and process/filesystem security remain unverified.

CR-042 adds agent-observed normal-build Windows native-dialog automation, normal window close, restart and two-project field recovery. Manual folder discoverability, desktop-level write failures, offline and process/filesystem security remain open.

CR-043 adds path-entry guidance and an agent-observed desktop error when a synthetic directory occupies the temporary marker path. Other write failures, founder-observed discoverability, offline behavior and process/filesystem security remain unverified.

CR-044 adds user-facing interrupted-creation guidance for post-reservation write and SQLite errors; the native Windows synthetic collision probe observed the message. Early failures, crash durability and race-safe isolation remain open.

CR-045 moves worker input writing off the deadline thread and attempts direct-child cleanup on early return. A Windows native-dialog synthetic test exercised a 40,000-character request and response; timeout, broken pipe, descendant isolation and forced desktop shutdown remain unverified.

CR-046 adds direct supervisor unit tests for timeout, exited-worker pipe and nonzero exit, plus synthetic UI lock and normal/forced shutdown probes. The latter demonstrate unresolved Python descendant survival (P0 I-012); process isolation and real-data authorization remain unverified.

CR-047 partially mitigates I-012 under DT-010/DI-009: a Windows kill-on-close job, assigned before worker execution, passed observed blocked-SQLite normal/forced-close process checks and supervisor failure tests. Launch-crash and broader isolation risks remain open; no real-data authorization follows.

CR-049 advances DT-007 and DI-003/DI-009 through an opt-in, provider-independent synthetic proposal contract and explicit review/apply/save workflow. No AI provider is activated; proposal validation and project isolation are verified only to the extent recorded in `desktop/README.md` and `PROJECT_STATUS.md`.

CR-053 extends DT-007/DT-010 and DI-003/DI-009 with application-controlled synthetic request cancellation, bounded timeouts, stale-response rejection and explicit instruction/data/document boundaries. Separate UI-double and real worker-supervisor tests are recorded in `desktop/README.md`; no complete sandbox or real-provider approval is claimed.

CR-054 advances DT-005/DT-006 and DI-005/DI-009 with desktop project-management lines, transactional revision-checked saves and a project-ID/revision recheck for synthetic proposals. The concurrency token is not historical versioning or durable approval; browser records remain separate. See `evidence/M1_R2_MANAGEMENT_001.md`.

CR-055 advances DT-005/DT-006, DI-005 and DI-009 with read-only historical browser-workspace access, additive requirement/decision/risk tracking, revision-required worker/browser definition writes and cross-interface stale checks. No automatic migration, immutable history, complete backup guarantee or real-data authorization is claimed. See `evidence/M1_R2_COMPATIBILITY_001.md`.

CR-056 advances DT-005/DT-010 and DI-005/DI-009 with transient browser conflict review, synthetic closed-project backup/restore verification and abandoned unstarted-request expiry. See `evidence/M1_R2_RECOVERY_001.md`; power-loss durability, complete isolation and real-data readiness remain unverified.

CR-057 advances DT-005/DT-006 and DI-005 with a bounded project-local WBS hierarchy, activity links and optimistic revision checks. It does not implement a complete WBS dictionary, schedule, resource or budget system. See `evidence/M1_R2_WBS_001.md`.

> **EF-AB-002 traceability amendment:** Current [65-decision register](../DECISIONS.md), [requirements](../REQUIREMENTS.md), [desktop baseline](../architecture/DESKTOP_BASELINE.md), [project formulation](PROJECT_FORMULATION.md), and [M1-R2 plan](milestones/M1_R2_IMPLEMENTATION_PLAN.md) take precedence over historical M1-R1 mappings where inconsistent.

| Decision family / requirements | Current work package | Required evidence |
|---|---|---|
| AD-001–004, CA-005; R2-FR-01–03 | R2.2–R2.4 | Equivalent framework experiments; shell/bridge and root/recovery checks |
| AD-005–006, CA-006; R2-FR-04–05, R2-NFR-03 | R2.5–R2.6 | Provider/extension review, policy/consent and proposal/memory tests |
| AD-007, CA-007; R2-NFR-03 | R2 design; M2–M6 gated | Scientific independence; individual professional adapter evidence later |
| AD-008–009, CA-008; R2-NFR-01–02 | R2.2, R2.5, R2.8 | Threat gates, resource, package/offline/rollback evidence |
| AD-010, CA-001–004, CA-009–010; R2-PM-01 | R2.1, all packages | Documentary consistency and evidence handoff; architectural not software acceptance |
| ML-001–009, VI-001–009, PP-001–005; R2-PM-01, R2-FR-06 | R2.1, R2.7, transversal | Formulation/viability, traceable scope and project-management workflow; evidence and capacity TBD |

Existing M1-R1 evidence remains exactly as recorded; no new test outcomes are claimed.

Traceability is maintained by stable IDs; this table points to authoritative records rather than copying their full content. Acceptance requires evidence links to tests, benchmark records, independent reviews or approval records when implementation is authorized.

| Requirement / decision | Design or management control | WBS / milestone | Verification evidence / status |
|---|---|---|---|
| DT-001, DI-004, DI-005 | Local core, optional remote adapters, zero monetary budget, SQLite/local artifact direction | M1.1/M1.3 | Windows local SQLite/artifact workflow and restart recovery tested; no external provider; M1 acceptance pending |
| DT-002 | Jurisdiction/version/provenance and qualified review | M0.3; future M3/M6 | Regulatory source register and applicability review required; not implemented |
| DT-003, DI-007 | PV energy assessment; professional tools are optional and staged | M0.3, M1–M5 | Demonstration specification and synthetic/reference cases; not run |
| DT-004, DI-008 | Hybrid validation; B1–B7 categories with independent references | M0.6; future M2–M5 | Acceptance criteria and benchmark design in `VALIDATION.md`; no benchmark executed |
| DT-005, DI-005 | Project/revision as source of truth; project management as transversal capability | M1.1/M1.2 | Project metadata/activities/input persisted and browser-restart recovery checked; full revision history is not in M1 scope; acceptance pending |
| DT-006 | Dependency invalidation/recompute/revalidate | M1/M2 design; M3/M5 behavior | Mutation→descendant invalidation and approval-staleness evidence required; not run |
| DT-007, DI-003 | Application-controlled AI lifecycle and provider adapter; deterministic core without AI | M1.4/M3 | Disabled assistant port and visible AI-off state tested; no model/provider used in M1; provider comparison deferred |
| DT-008, DI-007 | Selective reuse, native APIs, narrow allowlisted adapters | M0.3; M4 | Exact tool/version/license and artifact tests required; no integrations run |
| DT-009, DI-001, DI-006 | Python-first modular monolith, hexagonal boundaries, presentation independence, local browser workspace | M1.1/M1.2 | Domain, application port, SQLite adapter and presentation packages implemented; SQL workflow queries remain in Flask module; Windows checks only |
| DT-010, DI-009, DI-011 | Least privilege, L1–L4 policy, private default, telemetry off, consent and legal gates | M1.3/M1.5 | CSRF, host, headers, size/name limits and cross-project checks passed; not an application security audit |
| DI-002 | Select dependencies from the approved scientific candidate ecosystem | M0.3 | Individual requirement/license/maintenance/compatibility assessment; no bulk installation |
| DI-010 | Development quality and skills governance; pytest/Ruff/mypy for M0 foundation | M0.4–M0.6; all milestones | Lock, smoke tests, formatting/lint, type-check and dependency audit evidence; no third-party skill installed |
| DI-012 | Evidence-based milestone plan; M0 accepted, M1 separately authorized on Windows | M0.7, M1.1–M1.5 | M0 acceptance record and Windows M1 evidence in `M1_ACCEPTANCE.md`; M1 acceptance remains pending |
| M0-D5 / M0 environment | Project-local Python `>=3.12,<3.15`, uv lock, minimal src package, no speculative scientific runtime dependencies | M0.3/M0.4 | Exact lock, 3.14.3 execution checks, 3.12/3.13 resolution/runtime distinction and locked reinstall evidence in `M0_ACCEPTANCE.md`; pristine-directory recreation remains unverified |
| FR-01–FR-12 | Product requirements in `../REQUIREMENTS.md` | M1–M7 | Requirement-specific tests/benchmark evidence to be defined at authorized milestone planning |
| FR-13–FR-15 | Engineering project-management intelligence and tool-artifact lifecycle | M1 and later authorized milestones | User-reviewed/versioned plans; evidence-based status; revision-bound tool/artifact records |
| NFR-01–NFR-09 | Security, privacy, reproducibility, accessibility, cost and persistence constraints in `../REQUIREMENTS.md` | M1–M7 | M1 loopback/CSRF/isolation and browser-flow evidence in `M1_ACCEPTANCE.md`; no security audit or accessibility conformance claim |
| PM-01–PM-07 | Formal development project management and M0 acceptance | M0.1–M0.7 | Charter, scope, WBS, schedule, status, registers and founder review |

**Traceability rule:** decision/requirement → work package → design/change → test or independent review → evidence → designated acceptance. A documentation claim must state whether evidence is documentary, locally checked, experimentally executed or independently engineering-reviewed.

M1 evidence is limited to Windows x64 CPython 3.14.3 and the specific workflow in `M1_ACCEPTANCE.md`. It does not establish Linux/macOS execution, project revision history, application security, accessibility conformance, engineering correctness or production readiness.

CR-058 extends DT-005/DI-005 revision-checked project records and DI-012 project-management foundation with project-local activity identities and reviewed migration of legacy WBS references. See `evidence/M1_R2_ACTIVITY_IDENTITY_001.md` for synthetic tests and remaining limits. WBS dictionary, schedule, resources, budget and immutable history remain future work.

CR-059 extends DT-005/DI-005 and DI-012 project-management records with a revision-checked, optional WBS dictionary. Package hierarchy and activity identity remain authoritative; schedule, resources, budget and reporting remain future work. See `evidence/M1_R2_WBS_DICTIONARY_001.md` for tests and limitations.

CR-060 extends DT-005/DI-005 and DI-012 project-management records with revision-checked activity estimates and predecessor relationships. Validation and synthetic evidence are in `evidence/M1_R2_ACTIVITY_DEPENDENCIES_001.md`; a topological order is not a schedule or critical path.

CR-061 extends DT-005/DI-005 and DI-012 with a founder-authorized synthetic critical-path experiment over CR-060 dependencies. Hand-derived acceptance cases and implementation evidence are in `evidence/M1_R2_CRITICAL_PATH_SPEC_001.md` and `evidence/M1_R2_CRITICAL_PATH_EVALUATION_001.md`; no calendar scheduling, real-data readiness or M2–M7 authorization is implied.
