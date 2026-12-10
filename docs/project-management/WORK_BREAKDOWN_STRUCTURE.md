# Work Breakdown Structure

**Method:** deliverable-oriented hierarchical decomposition with rolling-wave refinement. M0 is decomposed to manageable work packages. Later milestones are decomposed only to outcomes until separately authorized. Parent milestone objectives are elaborated in [`../ROADMAP.md`](../ROADMAP.md).

Work-state vocabulary: `Backlog`, `Ready`, `In Progress`, `In Review`, `Blocked`, `Accepted`, `Deferred`. A work state does not by itself establish completion or acceptance. Track these additional dimensions separately for each active package:

- **Documentary completion:** `Not started`, `Draft`, `Documented`, `Document checked` (links/format/references checked).
- **Technical verification:** `Not run`, `Documentary evidence`, `Local static check`, `Executed test`, `Independent review`. State exactly what was checked; documentation cannot be reported as runtime verification.
- **Founder decision:** `Not requested`, `Pending`, `Accepted`, `Rejected`.
- **Open decisions/blockers:** list the unresolved decision or the condition preventing progress; use `None identified` only after review.

`Accepted` work state is reserved for deliverables with required evidence and authorized review. A founder decision remains pending until explicitly recorded. Estimates are person-effort, not calendar duration. All effort and named human owner fields are `TBD` because capacity and staffing are unknown.

## Level 1 — ElectriForge

| WBS ID | Milestone / objective | Priority | Dependencies | Status |
|---|---|---|---|---|
| EF-0 | Technical Foundation; establish traceable and reviewable basis for later work | P0 | Founder decisions DT/DI | In Review |
| EF-1 | Intelligent Project Workspace | P1 | EF-0 accepted; explicit M1 authorization | Backlog — unauthorized |
| EF-2 | Scientific Engineering Core | P1 | EF-0 accepted; M2 authorization; scientific contracts | Backlog — unauthorized |
| EF-3 | Photovoltaic Energy Agent | P1 | EF-1/EF-2 foundations; M3 authorization | Backlog — unauthorized |
| EF-4 | Professional Tool Execution | P2 | M3 evidence; individual tool and license approvals; M4 authorization | Backlog — unauthorized |
| EF-5 | Integrated Engineering Demonstration | P1 | M1–M4 accepted; independent benchmark; M5 authorization | Backlog — unauthorized |
| EF-6 | Comprehensive Photovoltaic Engineering | P2 | M5 accepted; scope/data/regulatory gates; M6 authorization | Backlog — unauthorized |
| EF-7 | Open Engineering Ecosystem | P2 | Demonstrated core reuse; governance, security and operations review; M7 authorization | Backlog — unauthorized |

## Level 2 — M0 work packages

| WBS ID / package | Objective and deliverables | Related decisions / requirements | Dependencies | Priority | Planned / actual / remaining effort | Planned / actual / forecast dates | Responsible role | Risk | Acceptance / verification | Authorization | Work state / documentary completion / technical verification / founder decision / unresolved decisions or blockers |
|---|---|---|---|---|---|---|---|---|---|---|---|
| M0.1 Project Management Foundation | Charter, scope baseline, WBS, dependency schedule and status mechanism | DI-010, DI-012; PM-01–PM-04 | Founder M0 authorization | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Founder role TBD; Codex drafts | Over-documentation; false schedule precision | Required records linked and unknowns marked TBD; review docs | M0 authorized | In Review / Documented / Local links, whitespace, fences, and table-shape checks passed / Pending / Founder capacity, effort and calendar dates TBD |
| M0.2 Documentation and Decision Consolidation | DT/DI register, cross-document consistency, authority gates | DT/DI-001–012; PM-05; FR/NFR | Existing foundation | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Founder review; Codex drafts | Historical decisions misrepresented | IDs/status trace, English docs, non-destructive link/diff checks | M0 authorized | In Review / Corrections documented / Local links, whitespace, fences, and table-shape checks passed / Pending / No other blocker identified |
| M0.3 Technical Research and Technology Selection | Candidate matrix; compatibility, license, security and cost review; select the M0-only toolchain | DI-001/002/010/012; PM-06 | M0.2 | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Founder selects baseline; Codex evaluates | Transitive risk, premature scientific dependencies | Resolve universal lock; inspect direct/transitive packages, metadata, licenses and advisories before installation | Founder authorized M0 baseline and free reviewed dependencies | In Review / M0 toolchain and exact package rationale documented / Lock resolved; exact metadata reviewed; advisory audit executed / Approved baseline; M0 acceptance pending / Python 3.12/3.13 and non-Windows runtime unverified; publisher provenance not fully attested |
| M0.4 Development Infrastructure | Project-local Python environment, uv project metadata/lock, quality tools and minimal src package | DI-001/009/010/012; NFR-03/06; M0-D5 | M0.3 package selection and review | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Codex prepares; founder reviews | Supply-chain or interpreter mismatch | Locked installation and quality checks on OS-specific clean copies | M0 technical closure authorization; no system-wide changes | In Review / Files prepared and setup documented / Windows clean clone: sync, lock, pytest, Ruff lint, mypy and diff passed; Ruff format failed due CRLF checkout. Linux install founder-reported. macOS not run / M0 acceptance pending / Resolve Windows line-ending check; obtain macOS evidence; Linux test details not independently verified; no M1 behavior |
| M0.5 Skills and Tool Governance | Record installed skill inventory and third-party adoption gates | DI-007, DI-010; NFR-01 | M0.3 | P1 | TBD / TBD / TBD | TBD / TBD / TBD | Founder approval; Codex reviews | Untrusted instructions or permissions | No installation/execution; provenance/license/permissions criteria recorded | M0 authorized for review only | In Review / Adoption gates documented / No skill execution or installation / Pending / Full manifest audit incomplete; installation requires approval |
| M0.6 Security and Quality Foundation | Define quality plan, risk/issue handling, security gates and acceptance evidence | DT-004, DT-010; DI-008/009; NFR-01–09 | M0.2, M0.3 | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Qualified reviewer TBD; founder | Documented controls mistaken for implemented controls | Reviews, benchmarks and future tests mapped; critical failures block capability | M0 authorized for design | In Review / Plans documented / No runtime security or quality controls executed / Pending / Qualified review and implementation evidence remain future work |
| M0.7 Milestone Verification and Acceptance | Assemble evidence; report blockers; seek founder acceptance | DI-012; PM-07 | M0.1–M0.6 | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Founder | Unauthorized transition to M1 | Evidence checklist complete; founder explicitly accepts M0 and separately authorizes M1 | M0 authorized; acceptance reserved to founder | In Review / OS-matrix evidence and remediation steps documented / Windows matrix has one formatting failure; Linux install is reported, not independently rerun; macOS unavailable / Pending / Windows line-ending behavior and macOS evidence remain unresolved; acceptance belongs to founder |

## Rolling-wave decomposition for M1–M7

The following are outcomes, not authorized tasks. Break down into actionable WPs only after the corresponding milestone is approved:

- **M1:** persistent workspace; project create/resume; project planning records; AI-assisted intake; restart recovery; local UI and access controls.
- **M2:** scientific data contracts; units/time semantics; deterministic engines; reproducible environments; scientific and independent benchmarks.
- **M3:** PV methodology and energy balance; load/resource characterization; agent planning/tool choices; uncertainties; approvals and validation.
- **M4:** selected professional adapter; artifact create/inspect/modify; permissions, isolation, version compatibility and independent artifact validation.
- **M5:** accessible integrated workflow; project management; validation; dependencies; traceable reports; full benchmark/security review.
- **M6:** separate PV physical design, electrical sizing, grid, CAD/BIM, economics and regulatory work packages after each approval.
- **M7:** additional specializations, community governance, multi-user evolution and higher supervised autonomy with separate privacy/security/operational gates.
