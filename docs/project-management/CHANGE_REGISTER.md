# Change Register

This register tracks proposed or approved changes to the ElectriForge project baseline. It is distinct from technical design decisions: use `docs/DECISIONS.md` for lasting choices and this file for requested baseline/scope changes and their disposition.

| ID | Date | Change request | Rationale / impact | Decision authority | Status / evidence |
|---|---|---|---|---|---|
| CR-001 | 2026-12-08 | Establish M0–M7 project-management structure and incorporate DI-001–DI-012 into documentation | New founder-approved implementation baseline and M0 authorization; no M1 implementation | Founder | Approved by Master Implementation Prompt v1.0; local records drafted and awaiting founder acceptance |
| CR-002 | 2026-12-08 | Apply founder review corrections to the published M0 baseline; establish that relevant documentation and this register are updated before any authorized commit, and commit messages use English | Distinguish historical and published Git baselines; correct Python-first authority language; add source-based Python readiness assessment; separate documentary completion, technical evidence, founder acceptance, open decisions and blockers; preserve an auditable change history | Founder authorized local review corrections; founder retains M0 acceptance and technology decisions | Corrections documented in `AGENTS.md`, `TECHNICAL_DESIGN.md`, `QUALITY_AND_RESOURCE_PLAN.md`, `PROJECT_STATUS.md`, `WORK_BREAKDOWN_STRUCTURE.md`, `README.md`, and `M0_ACCEPTANCE.md`; M0 remains In Review. Checks recorded in `PROJECT_STATUS.md`. No commit or push made because separate authorization was not given. |

## Change-control procedure

1. Record origin, affected baseline IDs/files, purpose and alternatives.
2. Assess scope, architecture, requirements, schedule/effort, cost, security, privacy, licensing, engineering validation and disclosure impacts.
3. Identify dependencies and acceptance evidence; assess whether founder approval is required.
4. Do not implement a consequential change before approval. Update `DECISIONS.md` if it changes a decision; update requirements/roadmap/WBS and status if it changes scope.
5. Preserve rejected/deferred requests and link the resulting change, review and evidence. Do not rewrite prior history.
