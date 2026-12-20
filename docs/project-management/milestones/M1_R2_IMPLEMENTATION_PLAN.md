# M1-R2 — Intelligent Desktop Workspace

> **Founder update, 2026-12-20:** Tauri is selected for the initial experimental desktop increment. The create/open/save/restart project workflow is authorized. This selection does not close the remaining G1 security, packaging, offline or accessibility evidence, nor accept M1-R2. The status text below records the earlier baseline and is historical where it says no framework is selected.

**Founder direction:** transition to implementation on 2026-12-19 after 65 numbered approvals; preserve the existing repository. **Baseline:** EF-AB-002. **Target:** Windows local-first initially. **Additional monetary cap:** USD 0. **Status:** Architecture realignment in review; no desktop framework selected, no runtime change claimed by this documentary package. M1-R1 remains historical implemented/Windows-checked, unaccepted. M0 remains accepted; later milestones require separate gates.

## Deliverable and boundary

A working desktop engineering project workspace: user-selected project folders, structured state, safe asynchronous application bridge, supervised initial AI assistance (subject to a reviewed zero-cost viable adapter and egress consent), useful AI-off workflow, basic project-management records and experimental packaging. Reuse existing Python domain, persistence and assistant contracts where suitable. No full scientific engine, PV simulation, CAD editing, external integrations, multiuser SaaS, unlimited autonomy, paid resources or production release in this milestone.

## Work packages and dictionary (rolling wave)

PP-003 approved eight top-level packages and 58 detailed package slots. The following operational breakdown preserves the counts and names at top level; subordinate IDs and wording are a reconstructed implementation dictionary, to reconcile if exact historical lower-level records become available. A package owner is founder accountable; Codex technical contributor; specialist reviewers TBD. Effort, dates and capacity TBD. Work package completion requires linked artifacts, actual verification and designated acceptance; all remaining work Backlog unless explicitly authorized/activated.

| ID | Deliverable | Lower-level draft packages | Exit evidence |
|---|---|---|---|
| M1-R2.1 | Architecture realignment | M1-R2.1.01 Audit current repository and evidence; M1-R2.1.02 Consolidate decisions and supersession; M1-R2.1.03 Reconcile master architecture; M1-R2.1.04 Update requirements/traceability; M1-R2.1.05 Update formulation and scope; M1-R2.1.06 Review plans and agent guide; M1-R2.1.07 Publish controlled change review | Decision coverage, document consistency, preservation; review |
| M1-R2.2 | Equivalent desktop evaluation | M1-R2.2.01 Freeze common test rubric; M1-R2.2.02 Record host/tool constraints; M1-R2.2.03 Tauri minimal experiment; M1-R2.2.04 Electron minimal experiment; M1-R2.2.05 Compare bridge/security/UX; M1-R2.2.06 Compare resource and packaging evidence; M1-R2.2.07 Obtain founder framework selection | Reproducible equivalent experiments; reviewed choice |
| M1-R2.3 | Desktop foundation | M1-R2.3.01 Preserve legacy regression; M1-R2.3.02 Extract application use cases; M1-R2.3.03 Design typed bridge contracts; M1-R2.3.04 Implement chosen shell; M1-R2.3.05 Integrate managed Python process; M1-R2.3.06 Handle progress/cancel/failure; M1-R2.3.07 Verify shell and core lifecycle | Working shell/bridge with regressions, failure/restart |
| M1-R2.4 | Filesystem-first workspace | M1-R2.4.01 Define versioned project root/manifest; M1-R2.4.02 Design SQLite metadata/source-of-truth mapping; M1-R2.4.03 Open/create/list project files; M1-R2.4.04 Safe file/reference operations; M1-R2.4.05 Revision/provenance tracking; M1-R2.4.06 Backup/migration/restore; M1-R2.4.07 Verify isolation and restart | Safe roots, persistence, integrity, migration/recovery tests |
| M1-R2.5 | Security foundation | M1-R2.5.01 Desktop threat model; M1-R2.5.02 Capability and risk policy; M1-R2.5.03 Path/junction/process controls; M1-R2.5.04 Approval and audit contract; M1-R2.5.05 Credentials and egress policy; M1-R2.5.06 Adversarial checks; M1-R2.5.07 Review hard gates | Threat controls and adversarial denial tests |
| M1-R2.6 | Initial AI integration | M1-R2.6.01 Freeze intake task rubric; M1-R2.6.02 Provider-neutral request/response contract; M1-R2.6.03 Mock/disabled adapter regression; M1-R2.6.04 Assess local model/hardware; M1-R2.6.05 Assess user-authorized alternative adapters; M1-R2.6.06 Build one reviewed working adapter; M1-R2.6.07 Validate structured proposals/approval and memory; M1-R2.6.08 Record evidence and review | Reviewed adapter, offline fallback, intake/effect/egress evidence |
| M1-R2.7 | Intelligent project management | M1-R2.7.01 Project intake and scope; M1-R2.7.02 Structured requirements and assumptions; M1-R2.7.03 Milestones/WBS/activity plans; M1-R2.7.04 Dependencies and decisions; M1-R2.7.05 Risks/issues and proposed changes; M1-R2.7.06 Evidence/status/reporting; M1-R2.7.07 Integrated user review | User-controlled versioned project-management workflow |
| M1-R2.8 | Packaging and acceptance | M1-R2.8.01 Dependency and license review; M1-R2.8.02 Package experiment; M1-R2.8.03 Offline install/startup; M1-R2.8.04 Uninstall/rollback and backup; M1-R2.8.05 Accessibility and resource checks; M1-R2.8.06 Full regression and adversarial checks; M1-R2.8.07 Evidence/known limitations; M1-R2.8.08 Founder acceptance gate | Install/restart/offline/rollback and integrated evidence; founder acceptance |

**M1-R2.2 execution:** The pre-measurement protocol, approved experimental toolchain, functional probes and partial Windows performance observations are in [DESKTOP_EXPERIMENT.md](../DESKTOP_EXPERIMENT.md). Required comparison and security/package gates remain incomplete; no framework is selected.

## Dependency and control logic

Preserve PP-004's 51 aggregated activity slots across packages (6, 7, 6, 6, 6, 7, 6, 7) and G0–G7 control events. Detailed network IDs, durations, lag/lead and exact FS/SS/FF/SF links must be reconciled and checked before computing CPM/PERT. This practical coarse network is not the final 51-activity network. FS is default; SS/FF or SF requires explicit rationale and no cycles. Cross-cutting security, docs and regression run from start; do not double-count PM effort.

| Gate | Evidence / dependency | Authority |
|---|---|---|
| G0 | Realignment reviewed; active scope and M1-R1 evidence preserved | Founder review of PR |
| G1 | Common desktop rubric and equivalent experiments; hard gates pass | Founder selects framework |
| G2 | Shell, application bridge and process lifecycle checked | Technical review |
| G3 | Workspace roots/persistence/recovery verified with synthetic fixtures | Technical/security review |
| G4 | Security and approval/egress controls verified before real provider | Founder approves provider/egress scope |
| G5 | Reviewed AI task rubric and supervised proposal workflow; AI-off works | Founder review |
| G6 | Basic project management and evidence workflow completed | Founder review |
| G7 | Packaged desktop, regressions, accessibility, security and known limits | Founder accepts M1-R2; M2 separately authorized |

G0 → G1 → G2 → G3 → G4 → G5 → G6 → G7 is the control chain, not a computed critical path. Portions of threat modeling, documentation, mock adapter tests and core extraction can overlap only when requirements and controls are frozen and no unauthorized scope is introduced. PP-006 remains proposed, actual availability TBD; illustrative estimate is not a calendar commitment.

## Immediate Codex work order

1. Read AGENTS.md, decision register, desktop baseline, formulation, requirements, current scope and this plan. Verify branch and diff from historic main `55ec2d1494155306f1e9b8b7b4ead0fc8517f735`.
2. Complete/review M1-R2.1. Preserve historical M0/M1 acceptance files and code. Resolve documentation discrepancies and trace every approved decision; report reconstructed details, unknowns and checks. No false runtime claims.
3. Prepare controlled M1-R2.2 desktop proof, using the same rubric and synthetic local workload for both candidates. Freeze thresholds and prerequisites before experiments; record versions, rights, costs and all results. If tools/host unavailable, report blocker; do not arbitrarily select a winner.
4. Upon framework selection, incrementally extract Flask-coupled use cases into portable Python application services while preserving startup behavior and existing tests. Use typed ports, not direct UI-to-SQL; then build selected shell, native folder workflow and asynchronous bridge.
5. Continue through G2–G7 in scoped commits; progressively integrate approved AI, not postponed until after all work, and never treat inference as engineering validation. Commit/push reviewed focused changes with English documentation, tests, change record and evidence. No approval of later milestones by implication.

Use synthetic data; no paid dependencies, external transfer, secret disclosure or proprietary CAD operation. Report the exact commands/results and platform limitations. See [agent guide](../../AGENT_GUIDE.md).
