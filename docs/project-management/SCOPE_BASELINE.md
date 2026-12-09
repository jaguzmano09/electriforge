# M0 Scope Baseline

**Baseline:** M0 — Technical Foundation, authorized 2026-12-08.  
**Change control:** a change to scope, architectural decision, budget, privacy/security posture or acceptance needs founder approval and an entry in `CHANGE_REGISTER.md` / `DECISIONS.md`.

## In scope

- Consolidate DT-001–DT-010 and DI-001–DI-012 without altering intent.
- Establish M0 project-management and traceability records.
- Update roadmap to M0–M7 and distinguish authorized from proposed work.
- Evaluate listed scientific libraries, local persistence, web workspace, AI orchestration, professional application integration, development practices and GitHub project management.
- Prepare the approved Python `>=3.12,<3.15` environment with Python 3.14.3 preferred locally; configure uv, project metadata, a version-controlled lock, pytest, Ruff, and one static type checker.
- Install only reviewed, free, direct or build dependencies necessary for the M0 foundation; keep them in the project-local environment and record exact transitive versions.
- Create the minimal src-based package skeleton and technical smoke tests needed to check importability and architecture boundaries; no product behavior.
- Run safe local tests, quality checks, dependency/lock checks, and documentation checks using authorized tools.
- Propose M1 scope and acceptance criteria; do not implement it.

## Out of scope

- Product runtime behavior, UI, calculations, project persistence, agent workflows, APIs, database schema, professional application integrations, or prototype features (M1+).
- Installing skills, models, external agent frameworks, proprietary engineering software, or unrelated tools; system-wide modifications; paid software/services; M1+ dependencies.
- Running unreviewed third-party code or integration experiments.
- Remote GitHub resources/settings/issues/projects/actions, commits, pushes, releases or publication.
- External AI providers, data transfer, paid/free service activation, infrastructure, subscriptions or spending.
- Accessing, reconstructing or publishing private engineering data; controlling real equipment.
- Claiming M0 accepted before founder review.

## Deliverables and acceptance

| ID | Deliverable | Acceptance evidence |
|---|---|---|
| M0-D1 | Approved decision consolidation | DT/DI register, status and authority cross-references |
| M0-D2 | Project management baseline | Charter, scope, WBS, schedule, status, risk/issue, change and resource records |
| M0-D3 | Technical candidate evaluation | Sources, alternatives, license/cost/security caveats and explicit unverified items |
| M0-D4 | Requirements and quality baseline | Requirement-to-decision/work-package/evidence mapping; quality/security checks and gates |
| M0-D5 | Reproducible local development foundation | Project-local environment, metadata/lock, reviewed development tools, minimal package skeleton and verification evidence; no M1+ behavior |
| M0-D6 | M1 proposal | Bounded user-visible outcome, dependencies, security/test/benchmark criteria, open approvals |
| M0-D7 | M0 review package | Session status, evidence/check results, actual expenditure, blocked items, founder review decision |

## Baseline exclusions and controls

M0 ends at an accepted foundation and M1 authorization gate. An empty project-management issue board is not required; no remote configuration is authorized. If founder input is missing, record `Blocked` or `TBD`, continue unrelated authorized work, and do not invent assumptions as approved facts.
