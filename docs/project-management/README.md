# Project Management Records

> **Current management baseline EF-AB-002:** [Integrated formulation and viability](PROJECT_FORMULATION.md) establishes the Marco Lógico, EAP, MML and management rubrics; [M1-R2 plan](milestones/M1_R2_IMPLEMENTATION_PLAN.md) provides eight packages and staged execution. M0 remains accepted; historical Windows M1-R1 technically checked, acceptance pending; M1-R2 begins under controlled founder direction, later milestones gated. PP-006–015 details remain pending, to refine during work. Historical text below is preserved and superseded where it describes M1-R1 as active.

This directory is the version-controlled management baseline for ElectriForge itself. It complements the product architecture and does not represent runtime project-management functionality.

M0 is accepted; M1 is authorized and in review. M1 remains unaccepted until the founder records a separate decision.

## Authoritative sources

| Information | Authority |
|---|---|
| Founder-approved principles and decisions | [`../DECISIONS.md`](../DECISIONS.md) |
| Product requirements and acceptance intent | [`../REQUIREMENTS.md`](../REQUIREMENTS.md) |
| Product architecture and technical contracts | [`../ARCHITECTURE.md`](../ARCHITECTURE.md) and [`../TECHNICAL_DESIGN.md`](../TECHNICAL_DESIGN.md) |
| Milestone outcomes and dependency sequence | [`../ROADMAP.md`](../ROADMAP.md) |
| M0 charter and scope | [`PROJECT_CHARTER.md`](PROJECT_CHARTER.md) and [`SCOPE_BASELINE.md`](SCOPE_BASELINE.md) |
| Decomposition and work-package tracking | [`WORK_BREAKDOWN_STRUCTURE.md`](WORK_BREAKDOWN_STRUCTURE.md) |
| Relative sequence; dates and effort remain unset | [`MASTER_SCHEDULE.md`](MASTER_SCHEDULE.md) |
| Latest session status | [`PROJECT_STATUS.md`](PROJECT_STATUS.md) |
| M0 acceptance evidence | [`M0_ACCEPTANCE.md`](M0_ACCEPTANCE.md) |
| M1 scope, plan and acceptance evidence | [`SCOPE_BASELINE.md`](SCOPE_BASELINE.md), [`milestones/M1_IMPLEMENTATION_PLAN.md`](milestones/M1_IMPLEMENTATION_PLAN.md), [`M1_ACCEPTANCE.md`](M1_ACCEPTANCE.md) |
| Desktop comparison protocol and host readiness | [`DESKTOP_EXPERIMENT.md`](DESKTOP_EXPERIMENT.md) |
| Risks and issues | [`RISK_AND_ISSUE_REGISTER.md`](RISK_AND_ISSUE_REGISTER.md) |
| Requirement-to-evidence links | [`REQUIREMENTS_TRACEABILITY.md`](REQUIREMENTS_TRACEABILITY.md) |
| Scope/baseline changes | [`CHANGE_REGISTER.md`](CHANGE_REGISTER.md) |
| Quality, resources and budget limits | [`QUALITY_AND_RESOURCE_PLAN.md`](QUALITY_AND_RESOURCE_PLAN.md) |

Git history records when these documents change. The GitHub Project is a possible visualization only; it is not authoritative until separately configured and approved. Do not duplicate full requirement, design or decision text into issues. Link stable IDs instead.

## Tailoring rules

- Use a small deliverable-oriented WBS and rolling-wave planning. M0 and currently authorized M1 are decomposed to work-package level; M2–M7 remain outcome-level until authorized and sufficiently understood.
- Use `Backlog`, `Ready`, `In Progress`, `In Review`, `Blocked`, `Accepted`, and `Deferred` for work packages. `Accepted` requires recorded evidence and founder/authorized reviewer acceptance where specified.
- Report four separate states: (1) work state, (2) documentary completion (`Draft`, `Documented`, `Document checked`), (3) technical evidence level (`Not run`, `Documentary evidence`, `Local static check`, `Executed test`, `Independent review`), and (4) founder decision (`Not requested`, `Pending`, `Accepted`, `Rejected`). List unresolved decisions separately from blockers. Do not convert a passed link/format check into software or engineering verification, or a favorable review disposition into formal milestone acceptance.
- Record estimated, actual and remaining effort separately. Unknown means `TBD`, not zero. No schedule dates are set without founder capacity and dependency estimates.
- A founder decision or a scope change is recorded in the decision/change register before it changes the baseline.
- Risk severity is based on consequence and likelihood, with safety, privacy, security, licensing, authorization, and budget failures treated as acceptance blockers regardless of aggregate score.
- Status is earned from completed deliverables and evidence, not code volume, commits, elapsed time, or subjective percent complete.

## Proposed GitHub workflow (not configured)

If later approved, use one private or public repository Project with Table, Board, and Roadmap views; keep source documentation authoritative. Suggested fields: Status, Milestone, WBS ID, Requirement IDs, Priority, Risk, Estimate, Actual effort, and Acceptance evidence link. Keep dates blank until capacity is known. Suggested labels: `type:feature`, `type:bug`, `type:research`, `type:decision`, `type:security`, `type:documentation`; `priority:P0`–`P3`; `milestone:M0`–`M7`; `status:blocked`; and `needs:founder-review`.

Use repository milestones for M0–M7 only after scope/acceptance is approved; use issue forms for research, risks, defects and engineering changes. GitHub currently documents issue forms as public preview, so prefer stable Markdown templates until that status and behavior are rechecked. A proposed sync rule is one issue per actionable work package, with a single canonical WBS ID and links between issue, requirement, decision and evidence. No remote project, issue, label, milestone, action or discussion was created in M0.

GitHub suitability proposal: Projects for table/board/roadmap visualization; Issues as actionable work-package records; repository milestones for approved M0–M7 boundaries; labels for type/priority/state; Actions for later reviewed CI only; Releases only for accepted versioned deliverables; Discussions only when contribution/moderation governance is ready. Keep private engineering data out of public issues/projects.

The current official Free plan page lists Issues & Projects, 2,000 Actions minutes/month and 500 MB Packages storage for Free; public repositories using standard GitHub-hosted runners are listed as free for Actions. Projects docs list 50 fields and 50,000 items. Issue forms are currently documented as public preview. These quotas/features can change; storage/retention/add-ons and private-runner use need rechecking before activation. [GitHub plans](https://github.com/pricing), [Projects guide](https://docs.github.com/en/issues/planning-and-tracking-with-projects), [project field limits](https://docs.github.com/en/issues/planning-and-tracking-with-projects/understanding-fields/about-issue-fields), [item limits](https://docs.github.com/en/issues/planning-and-tracking-with-projects/managing-items-in-your-project/adding-items-to-your-project), [Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions), [issue forms](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository).
