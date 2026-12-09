# Work Breakdown Structure

**Method:** deliverable-oriented hierarchical decomposition with rolling-wave refinement. M0 is decomposed to manageable work packages. Later milestones are decomposed only to outcomes until separately authorized. Parent milestone objectives are elaborated in [`../ROADMAP.md`](../ROADMAP.md).

Status vocabulary: `Backlog`, `Ready`, `In Progress`, `In Review`, `Blocked`, `Accepted`, `Deferred`. Estimates are person-effort, not calendar duration. All effort and named human owner fields are `TBD` because capacity and staffing are unknown.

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

| WBS ID / package | Objective and deliverables | Related decisions / requirements | Dependencies | Priority | Planned / actual / remaining effort | Planned / actual / forecast dates | Responsible role | Risk | Acceptance / verification | Authorization | Status / evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| M0.1 Project Management Foundation | Charter, scope baseline, WBS, dependency schedule and status mechanism | DI-010, DI-012; PM-01–PM-04 | Founder M0 authorization | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Founder role TBD; Codex drafts | Over-documentation; false schedule precision | Required records linked and unknowns marked TBD; review docs | M0 authorized | In Review; PM records |
| M0.2 Documentation and Decision Consolidation | DT/DI register, cross-document consistency, authority gates | DT/DI-001–012; PM-05; FR/NFR | Existing foundation | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Founder review; Codex drafts | Historical decisions misrepresented | IDs/status trace, English docs, non-destructive link/diff checks | M0 authorized | In Review; decision/docs files |
| M0.3 Technical Research and Technology Selection | Candidate matrix for science, packaging, persistence, UI, AI, integrations and GitHub | DI-001–009; PM-06 | M0.2 | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Founder selection; Codex research | Branch-tip evidence, stale pricing, unverified compatibility | Primary sources, license/cost/security alternatives; distinguish fact/recommendation/test | M0 authorized | In Review; TECHNICAL_DESIGN.md |
| M0.4 Development Infrastructure | Prepare repository hygiene and tool inventory without installing packages | DI-001, DI-010, DI-012; NFR-03, NFR-06 | M0.3 selection of safe baseline | P1 | TBD / TBD / TBD | TBD / TBD / TBD | Founder approval; Codex drafts | Premature pinning/package install | Configuration is non-executing; installed tools reported; no deps installed | M0 authorized; installs separately restricted | In Review; `.editorconfig`, `.gitignore`, tool inventory |
| M0.5 Skills and Tool Governance | Record installed skill inventory and third-party adoption gates | DI-007, DI-010; NFR-01 | M0.3 | P1 | TBD / TBD / TBD | TBD / TBD / TBD | Founder approval; Codex reviews | Untrusted instructions or permissions | No installation/execution; provenance/license/permissions criteria recorded | M0 authorized for review only | In Review; TECHNICAL_DESIGN.md |
| M0.6 Security and Quality Foundation | Define quality plan, risk/issue handling, security gates and acceptance evidence | DT-004, DT-010; DI-008/009; NFR-01–09 | M0.2, M0.3 | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Qualified reviewer TBD; founder | Documented controls mistaken for implemented controls | Reviews, benchmarks and future tests mapped; critical failures block capability | M0 authorized for design | In Review; SECURITY/VALIDATION/quality plan |
| M0.7 Milestone Verification and Acceptance | Assemble evidence; report blockers; seek founder acceptance | DI-012; PM-07 | M0.1–M0.6 | P0 | TBD / TBD / TBD | TBD / TBD / TBD | Founder | Unauthorized transition to M1 | Evidence checklist complete; founder explicitly accepts M0 and separately authorizes M1 | M0 authorized; acceptance reserved to founder | Blocked pending review |

## Rolling-wave decomposition for M1–M7

The following are outcomes, not authorized tasks. Break down into actionable WPs only after the corresponding milestone is approved:

- **M1:** persistent workspace; project create/resume; project planning records; AI-assisted intake; restart recovery; local UI and access controls.
- **M2:** scientific data contracts; units/time semantics; deterministic engines; reproducible environments; scientific and independent benchmarks.
- **M3:** PV methodology and energy balance; load/resource characterization; agent planning/tool choices; uncertainties; approvals and validation.
- **M4:** selected professional adapter; artifact create/inspect/modify; permissions, isolation, version compatibility and independent artifact validation.
- **M5:** accessible integrated workflow; project management; validation; dependencies; traceable reports; full benchmark/security review.
- **M6:** separate PV physical design, electrical sizing, grid, CAD/BIM, economics and regulatory work packages after each approval.
- **M7:** additional specializations, community governance, multi-user evolution and higher supervised autonomy with separate privacy/security/operational gates.
