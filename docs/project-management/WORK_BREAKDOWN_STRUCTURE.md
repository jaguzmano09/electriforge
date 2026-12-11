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
| EF-0 | Technical Foundation; establish traceable and reviewable basis for later work | P0 | Founder decisions DT/DI | Accepted (2026-12-10) |
| EF-1 | Intelligent Project Workspace | P1 | EF-0 accepted; explicit M1 authorization | In Progress — Windows-only scope |
| EF-2 | Scientific Engineering Core | P1 | EF-0 accepted; M2 authorization; scientific contracts | Backlog — unauthorized |
| EF-3 | Photovoltaic Energy Agent | P1 | EF-1/EF-2 foundations; M3 authorization | Backlog — unauthorized |
| EF-4 | Professional Tool Execution | P2 | M3 evidence; individual tool and license approvals; M4 authorization | Backlog — unauthorized |
| EF-5 | Integrated Engineering Demonstration | P1 | M1–M4 accepted; independent benchmark; M5 authorization | Backlog — unauthorized |
| EF-6 | Comprehensive Photovoltaic Engineering | P2 | M5 accepted; scope/data/regulatory gates; M6 authorization | Backlog — unauthorized |
| EF-7 | Open Engineering Ecosystem | P2 | Demonstrated core reuse; governance, security and operations review; M7 authorization | Backlog — unauthorized |

## Level 2 — M0 work packages

| WBS ID / package | Objective and deliverables | Related decisions / requirements | Dependencies | Priority | Planned / actual / remaining effort | Planned / actual / forecast dates | Responsible role | Risk | Acceptance / verification | Authorization | Work state / documentary completion / technical verification / founder decision / unresolved decisions or blockers |
|---|---|---|---|---|---|---|---|---|---|---|---|
| M0.1 Project Management Foundation | Charter, scope baseline, WBS, dependency schedule and status mechanism | DI-010, DI-012; PM-01–PM-04 | Founder M0 authorization | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Founder role TBD; Codex drafts | Over-documentation; false schedule precision | Required records linked and unknowns marked TBD; review docs | M0 authorized | Accepted / Records documented and checked / Local link, whitespace, table and fence checks recorded / Founder accepted M0 2026-12-10 / Founder capacity, effort and calendar dates remain TBD |
| M0.2 Documentation and Decision Consolidation | DT/DI register, cross-document consistency, authority gates | DT/DI-001–012; PM-05; FR/NFR | Existing foundation | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Founder review; Codex drafts | Historical decisions misrepresented | IDs/status trace, English docs, non-destructive link/diff checks | M0 authorized | Accepted / Baseline consolidated and historical records preserved / M0 acceptance records cite Windows evidence and founder-supplied Linux evidence / Founder accepted M0 2026-12-10 / macOS and broader capability claims remain outside acceptance |
| M0.3 Technical Research and Technology Selection | Candidate matrix; compatibility, license, security and cost review; select the M0-only toolchain | DI-001/002/010/012; PM-06 | M0.2 | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Founder selects baseline; Codex evaluates | Transitive risk, premature scientific dependencies | Resolve universal lock; inspect direct/transitive packages, metadata, licenses and advisories before installation | Founder authorized M0 baseline and free reviewed dependencies | Accepted / M0 toolchain documented / M0 lock/audit evidence preserved; M1 dependency selection is separately recorded in CR-007 / Founder accepted M0 2026-12-10 / Full Python/platform coverage and publisher provenance are not claimed |
| M0.4 Development Infrastructure | Project-local Python environment, uv project metadata/lock, quality tools and minimal src package | DI-001/009/010/012; NFR-03/06; M0-D5 | M0.3 package selection and review | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Codex prepares; founder reviews | Supply-chain or interpreter mismatch | Locked installation and quality checks on OS-specific clean copies | M0 technical closure authorization; no system-wide changes | Accepted / LF rule and M0 evidence documented / Windows x64 checks passed on corrected SHA; Linux clean-copy checks founder-supplied on same SHA; macOS deferred / Founder accepted M0 2026-12-10 / No broader Python matrix claim |
| M0.5 Skills and Tool Governance | Record installed skill inventory and third-party adoption gates | DI-007, DI-010; NFR-01 | M0.3 | P1 | TBD / TBD / TBD | TBD / TBD / TBD | Founder approval; Codex reviews | Untrusted instructions or permissions | No installation/execution; provenance/license/permissions criteria recorded | M0 authorized for review only | Deferred / Adoption gates documented / No external skill installed / Not required for M0 acceptance / Full catalog/manifest review remains deferred; installation requires approval |
| M0.6 Security and Quality Foundation | Define quality plan, risk/issue handling, security gates and acceptance evidence | DT-004, DT-010; DI-008/009; NFR-01–09 | M0.2, M0.3 | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Qualified reviewer TBD; founder | Documented controls mistaken for implemented controls | Reviews, benchmarks and future tests mapped; critical failures block capability | M0 authorized for design | Accepted / Foundation controls and limitations documented / M0 package checks only; no application security testing in M0 / Founder accepted M0 2026-12-10 / Application controls belong to M1 and later security review |
| M0.7 Milestone Verification and Acceptance | Assemble evidence; report blockers; seek founder acceptance | DI-012; PM-07 | M0.1–M0.6 | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Founder | Overstating platform coverage | Evidence attributed by executor; limitations explicit | M0 authorized | Accepted / Accepted record and evidence attribution documented / Windows verification in repo; Linux founder-supplied; macOS deferred / Accepted 2026-12-10 / Full Python matrix, app security, engineering validity and production readiness remain outside acceptance |

## Level 2 — M1 work packages

| WBS ID / package | Objective and deliverables | Related decisions / requirements | Dependencies | Priority | Planned / actual / remaining effort | Planned / actual / forecast dates | Responsible role | Risk | Acceptance / verification | Authorization | Work state / documentary completion / technical verification / founder decision / unresolved decisions or blockers |
|---|---|---|---|---|---|---|---|---|---|---|---|
| M1.1 Project contracts and persistence | Domain-neutral projects, activities, inputs and SQLite schema | DT-005, DT-009, DI-005; M1-FR-01/02 | M0 accepted | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Codex; founder reviews | Schema evolution and local data integrity | CRUD, pending-value and persistence tests | M1 Windows authorization | In Review / Code and persistence design documented / Tests pass on Windows CPython 3.14.3 / M1 acceptance pending / Minimal schema; no multi-user or migration support |
| M1.2 Browser project workspace | Create/resume and edit project metadata and plan | DI-006; M1-FR-01, M1-NFR-02 | M1.1 | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Codex | Accessibility/usability gaps | Browser create and restart flow | M1 Windows authorization | In Review / Run instructions documented / Edge create/restart and 390 px overflow check passed / M1 acceptance pending / Windows only; accessibility conformance not certified |
| M1.3 Inputs and local attachments | Structured source/state fields and project-scoped opaque files | DT-010, DI-005; M1-FR-02/03 | M1.1 | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Codex | Cross-project access or path traversal | Isolation, size, path, CSRF and download tests | M1 Windows authorization | In Review / Controls documented / Pending-value, cross-project denial, filename sanitization, size rejection and byte-identical attachment recovery passed / M1 acceptance pending / No malware scanning or encryption at rest |
| M1.4 Optional assistant boundary | Replaceable port with disabled implementation and visible rationale | DT-007, DI-003/004; M1-FR-04 | M1.2 | P1 | TBD / TBD / TBD | TBD / TBD / TBD | Codex | Users mistake UI for active AI | No provider calls; assistant disabled behavior verified | M1 Windows authorization | In Review / Disabled state documented / Disabled behavior and visible AI-off browser state passed; no model/provider/network integration / M1 acceptance pending / Local model and hardware/evaluation not selected |
| M1.5 Integrated browser acceptance | Synthetic scenario, restart persistence, isolation and documentation | DT-010, DI-008/012; M1-NFR-01/02 | M1.1–M1.4 | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Founder accepts; Codex evidences | False acceptance from unit tests alone | Browser scenario, quality suite and founder review | M1 Windows authorization | In Review / Evidence recorded / Five pytest tests, quality checks, and real Edge restart/isolation scenario passed on Windows x64 / Pending founder decision / Do not call M1 accepted; Linux/macOS untested |

## Rolling-wave decomposition for M2–M7

The following remain outcomes, not authorized tasks. Break down into actionable WPs only after the corresponding milestone is approved:

- **M2:** scientific data contracts; units/time semantics; deterministic engines; reproducible environments; scientific and independent benchmarks.
- **M3:** PV methodology and energy balance; load/resource characterization; agent planning/tool choices; uncertainties; approvals and validation.
- **M4:** selected professional adapter; artifact create/inspect/modify; permissions, isolation, version compatibility and independent artifact validation.
- **M5:** accessible integrated workflow; project management; validation; dependencies; traceable reports; full benchmark/security review.
- **M6:** separate PV physical design, electrical sizing, grid, CAD/BIM, economics and regulatory work packages after each approval.
- **M7:** additional specializations, community governance, multi-user evolution and higher supervised autonomy with separate privacy/security/operational gates.
