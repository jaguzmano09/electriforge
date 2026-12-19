# Preliminary Requirements and Traceability

> **Active baseline EF-AB-002:** The legacy requirements below remain stable unless superseded explicitly. The M1-FR/M1-NFR browser checks refer to historical M1-R1, not M1-R2 acceptance. Additional desktop-first requirements below are implementation translations of approved direction, with measurable thresholds to freeze before experiments. No new capability is implemented by this specification.

| Requirement | Intent / prerequisite | Decision | Exit evidence |
|---|---|---|---|
| R2-FR-01 | Desktop workbench; portable application boundary independent of shell | AD-001, AD-002, AD-004 | Equivalent Tauri/Electron experiments; founder choice; local shell restart/workflow |
| R2-FR-02 | Create/open user-selected project root; manage local files/metadata with provenance and safe recovery | AD-003, DT-005, DI-005 | Native folder workflow, integrity/restart, non-destructive migration and restore |
| R2-FR-03 | Typed asynchronous requests, events, progress, cancellation, error and version handling | AD-004, CA-005 | Contract and process failure/restart/cancel tests |
| R2-FR-04 | Optional reviewed AI provider behind application policy; working AI-off path | AD-005, DT-007, DI-004 | Intake rubric, structured proposal/effect denial, disabled-mode and consent tests |
| R2-FR-05 | Project-isolated private memory with provenance and user-controlled lifecycle | AD-005, CA-006 | Cross-project, retention/export/delete, untrusted context tests |
| R2-FR-06 | Basic project management: scope, requirements, activity plan, decisions, risks, evidence and review | ML-008, PP-001–005, DI-005 | End-to-end versioned plan, approval and evidence tracking |
| R2-NFR-01 | Deny unauthorized files, process, network, secret access and stale/forged approvals | AD-008, CA-008 | Threat-driven adversarial tests; hard-gate failure blocks |
| R2-NFR-02 | Modular experimental packaging with reproducible install/offline startup/uninstall/recovery | AD-009 | Installer/resource/accessibility/license and recovery evidence |
| R2-NFR-03 | Extension/professional tool/agent contracts independent of scientific and authorization core | AD-006, AD-007, CA-007 | Contract review and mock tests; real tools only at authorized milestones |
| R2-PM-01 | Agent/human-readable decisions, traceability, project formulation, capacity, budget and acceptance records | CA-009, ML-009, VI-008, PP-001–005 | Document/ID links and evidence, unknowns explicit; no invented thresholds |

Existing PM-01–PM-07 continue to govern development; progressively refine transversal project-management controls through PP-006–015 as execution evidence becomes available.

These are proposed product requirements under approved DT-001–DT-010 and DI-001–DI-012. They are not implemented capabilities. Priority **M** denotes needed for the first coherent demonstration; **E** denotes later evolution. Exact criteria and tolerances remain subject to pre-evaluation approval. M0 management requirements follow the product requirements.

| ID | Priority | Requirement | Decision trace | Proposed acceptance evidence |
|---|---|---|---|---|
| FR-01 | M | Capture project objective, engineering scope, jurisdiction, constraints and missing inputs in structured project state. | DT-002, DT-003, DT-005 | Required-field and missing-input scenarios retained across revisions. |
| FR-02 | M3 | AI interprets the objective and proposes an evidence-aware method and plan for the first AI-assisted photovoltaic engineering demonstration. The separately authorized M1 project workspace remains useful with its assistant disabled. | DT-003, DT-007; M1 authorization recorded 2026-12-10 | Structured plan validated against a reviewed task set; unsupported assumptions surfaced. M1 has no active model/provider. |
| FR-03 | M | Persist project revisions, assumptions, decisions, approvals and artifacts; resume without treating conversation as authority. | DT-005 | Resume and compare revisions; project records independent from session log. |
| FR-04 | M2/M3 | Invoke deterministic calculations through typed, authorized use cases and preserve inputs, versions, outputs and execution record. | DT-003, DT-007, DT-008, DT-010 | Reproducible request/result trace; unauthorized call denied. Not in M1 scope. |
| FR-05 | E | Compare engineering alternatives against explicit feasibility and human-approved criteria. | DT-003, DT-005 | Criteria and assumptions trace to results. |
| FR-06 | M | Track calculation dependencies and invalidate affected derived artifacts after material input change. | DT-005, DT-006 | Mutation identifies descendants; stale output cannot remain current/validated. |
| FR-07 | M | Assess input quality and validate data, mathematics, computation and physical consistency within declared scope. | DT-003, DT-004 | Seeded faults and contradictory inputs produce findings; independent evidence recorded. |
| FR-08 | M | Enforce human approval for critical decisions and bind approval to action, parameters, scope and project revision. | DT-002, DT-003, DT-010 | Missing, stale, altered or out-of-scope approval blocks the action. |
| FR-09 | M | Produce traceable assessment documentation consistent with calculation and validation records. | DT-003, DT-005 | Report fields link to inputs, methods, versions, assumptions, results and open risks. |
| FR-10 | M | Demonstrate bounded photovoltaic energy assessment using authorized synthetic or independently licensed data. | DT-003, DT-004 | Reviewed case reruns; REF-PV-001 is excluded until permission and validation gates pass. |
| FR-11 | E | Delegate bounded work to specialist roles or agents only when justified. | DT-007 | Compare with single-agent baseline; validate returned work and maintain authority boundaries. |
| FR-12 | E | Promote project experience into shared knowledge only after abstraction, rights/privacy review, validation and human approval. | DT-005, DT-010 | Provenance and consent trail; private inputs absent from shared artifact. |
| FR-13 | M1 | Help the user establish and maintain project objectives, scope, requirements, constraints, deliverables, decisions and plans as versioned project state. | DT-005, DI-005, DI-006, DI-012 | User can review/change a proposed baseline; revision history records changes; chat is not the sole record. |
| FR-14 | E | Provide transversal engineering project-management assistance for WBS, dependency schedule, risks/issues, resources/budget, change control, progress, evidence and lessons learned. | DI-005, DI-010, DI-012 | Traceable status/forecast based on accepted work and recorded effort; unknown capacity remains unknown; agent suggestions do not authorize changes. |
| FR-15 | E | Manage professional-tool operations and their engineering artifacts as project activities with version, provenance, permission, validation and recovery records. | DT-005, DT-008, DI-007, DI-009 | Artifact and tool history links to project revision, approved action and independent inspection evidence. |
| M1-FR-01 | M1 | Create and resume a domain-neutral project with title, objective, scope, exclusions, and an ordered activity plan persisted locally. | DT-005, DI-005, DI-006, DI-012 | Browser create/edit/restart flow recovers the same project plan. |
| M1-FR-02 | M1 | Store project inputs with name, nullable value, optional unit, source, and confirmed/assumed/pending state; pending values remain empty. | DT-005, DT-010 | Form and persistence tests cover each state and reject a value for pending state. |
| M1-FR-03 | M1 | Attach and retrieve files scoped to one local project, without interpreting their contents as instructions. | DT-005, DT-010, DI-005 | Restart retrieval and cross-project access-denial tests; files stored under generated identifiers. |
| M1-FR-04 | M1 | Keep the workflow usable with the optional assistant disabled; any assistant proposal requires explicit user approval before application. | DT-007, DT-010, DI-003, DI-004 | No provider/model activation; disabled state is clear; future proposal port must not mutate project state implicitly. |
| M1-NFR-01 | M1 | Bind the local application to loopback by default and keep project data local and isolated. | DT-001, DT-005, DT-010, DI-004 | Verify bind address, no outbound calls, and isolation across projects. |
| M1-NFR-02 | M1 | Provide semantic, keyboard-operable responsive forms and feedback for the bounded workflow. | DT-009, DT-010, DI-006 | Browser inspection and automated accessibility-oriented assertions; no full WCAG conformance claim. |
| NFR-01 | M | Enforce least-privilege local tool execution, project isolation and secure failure. | DT-001, DT-010 | Adversarial permission, traversal, symlink, cross-project and resource-bound tests. |
| NFR-02 | M | Keep projects private by default and control transfer, retention, export and deletion. | DT-001, DT-005, DT-010 | Data-flow and lifecycle tests; no external transmission absent explicit policy. |
| NFR-03 | M | Reproduce results for pinned inputs, algorithms and execution environment to approved criteria. | DT-004, DT-006 | Repeatability and provenance comparison. |
| NFR-04 | M | Support domain-neutral core contracts with photovoltaic specialization. | DT-008, DT-009 | Architecture boundary checks and specialization contract tests. |
| NFR-05 | M | Explain assumptions, sources, units, uncertainty, method, validation scope and limitations. | DT-002–DT-004 | Completeness and traceability review. |
| NFR-06 | M | Avoid mandatory ElectriForge charges and disclose external/API/infrastructure costs. | DT-001, DC-018 | Dependency and operating cost inventory; budget limits. |
| NFR-07 | M | Provide accessible workflows, with later quantitative target selected before UI acceptance. | DT-009, DT-010 | Keyboard, screen reader, contrast and WCAG target checks once chosen. |
| NFR-08 | E | Replace AI providers through explicit provider interfaces without silently assuming behavioral equivalence. | DT-001, DT-007 | Provider substitution and capability/failure comparison. |
| NFR-09 | M | Preserve project revision, audit event and artifact integrity across backup/restore. | DT-005, DT-010 | Recovery and integrity checks. |

## M0 project management requirements

| ID | Priority | Requirement | Decision trace | M0 acceptance evidence |
|---|---|---|---|---|
| PM-01 | M0 | Maintain a charter and scope baseline with sponsor, authority, constraints, deliverables, exclusions and change control. | DI-010, DI-012 | `docs/project-management/PROJECT_CHARTER.md`, `SCOPE_BASELINE.md` |
| PM-02 | M0 | Maintain a hierarchical deliverable-oriented WBS with stable IDs, relationships, deliverables, acceptance, priority, status, dependencies, owner/effort fields and risk. | DI-012 | `WORK_BREAKDOWN_STRUCTURE.md`; unknown fields explicitly `TBD`; M0 decomposed, later milestones rolling-wave |
| PM-03 | M0 | Maintain dependency-based master schedule and report planned, actual and forecast dates/effort separately. | DI-012 | `MASTER_SCHEDULE.md`; no fabricated dates or capacity assumptions |
| PM-04 | M0 | Report current milestone, work-package status, evidence, risks/blockers, resource/budget use and next authorized actions after each session. | DI-010, DI-012 | `PROJECT_STATUS.md` updated at session close |
| PM-05 | M0 | Trace decisions and requirements through work packages, designs, verification evidence and acceptance. | DT-004, DT-005, DI-008, DI-012 | `REQUIREMENTS_TRACEABILITY.md` and references in WBS |
| PM-06 | M0 | Record risks, issues, decisions, changes, resource limits, costs and lessons without duplicating authoritative design details. | DI-010–DI-012 | Registers linked from PM index; actual spend remains at or below USD 0 |
| PM-07 | M0 | Require founder acceptance of M0 evidence and separate authorization before M1–M7. | DI-012 | M0 acceptance checklist/status; no later milestone functionality before gate |

## Cross-cutting project controls

Engineering project management is a transversal product capability, not simply a task list. Future user-project requirements shall cover scope, objectives, requirements, constraints, plans, activities, dependencies, decisions, risks, resources, approvals, artifacts, validation, history, reporting and recovery. The current M0 records manage ElectriForge's own development and do not assert those product capabilities are implemented. See [`project-management/README.md`](project-management/README.md).

## Requirement traceability

Implementation work must link: approved decision -> requirement -> design component/contract -> test/benchmark -> evidence -> approval. Every critical output records input provenance, units, algorithm and software versions, validation status and applicable project revision. Every approval identifies human authority, action, canonical parameters, scope and revision.

## Open quantitative criteria

Before tests are interpreted as pass/fail, approve quantity-specific numerical tolerances, time-series completeness policy, energy residual threshold, seeded-error detection target, reproducibility criterion, authorization failure target, resource/cost ceiling, minimum accessibility target, privacy retention period and failure behavior. A threshold cannot be relaxed after observing a failure without a documented decision and rerun under the new criterion.

## Language and licensing

English is the repository documentation language per DC-026. English identifiers, comments, commit text, issues and PRs follow the repository convention; UI localization is separate. Apache-2.0 applies to approved original software, not automatically to documentation, standards, datasets or dependencies.
