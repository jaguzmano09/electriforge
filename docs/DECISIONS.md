# Decision Register

This register distinguishes founder-approved decisions from historical decisions, proposals, and unresolved questions. DT-001–DT-010 and DI-001–DI-012 were explicitly approved by the founder on 2026-12-08. M0 was accepted on 2026-12-10. M1 was separately authorized on Windows with USD 0 on 2026-12-10; M2–M7 remain unauthorized. An approved direction does not automatically approve an unreviewed package, version, model, service, implementation detail, or spend.

## Approved technical decisions

| ID | Status | Decision | Consequences and traceability |
|---|---|---|---|
| DT-001 | Approved | Local-first, web-ready execution: independent engineering core, local deterministic computation, extensible persistence, local and remote AI adapters, progressive path to remote multi-user use. | No hosting, database, frontend, or deployment technology selected. Requirements: NFR-01, NFR-02, NFR-08. |
| DT-002 | Approved | Colombia-first, internationally extensible regulatory architecture; separate universal principles from jurisdiction-specific rules and record edition, applicability, dates, provenance, and rights. | Specific RETIE, NTC, IEC, IEEE editions and compliance logic require verification and human review. No certification authority. Requirements: FR-08, NFR-05. |
| DT-003 | Approved | First functional demonstration is an AI-assisted photovoltaic energy assessment combining objective interpretation, demand/resource characterization, data quality, uncertainty, planning, deterministic simulation, energy balance, independent checks, traceable documentation, and human supervision. | Bounded initial assessment; detailed layout, electrical sizing, regulatory compliance, and economics are progressive extensions. Detailed case boundary remains to be approved. Requirements: FR-01–FR-10. |
| DT-004 | Approved | Hybrid progressive benchmarking: (1) reproducible synthetic cases, (2) independent analytical/technical/software references, (3) authorized reviewed real projects. | Include adverse and contradictory cases; predefine tolerances. Existing projects are not assumed ground truth. Requirements: FR-07, FR-10, NFR-03. |
| DT-005 | Approved | Persistent engineering project is the fundamental work unit, with versioned inputs, assumptions, methods, calculations, decisions, approvals, validations, artifacts, and history. | Conversational memory is not authoritative state. Private project data remains separate from shared knowledge. Requirements: FR-03, NFR-02. |
| DT-006 | Approved | Supervised dependency management: explicit dependencies, impact assessment, invalidation, selective recomputation, authorized execution, revalidation, and preserved history. | Recalculation does not imply engineering approval; stale outputs cannot appear current and validated. Start with deterministic calculation dependencies. Requirements: FR-06, FR-08. |
| DT-007 | Approved | Hybrid, progressive, provider-independent AI with local/remote options, AI from the first functional milestone, controlled tools, independent verification, and deterministic operation without an LLM. | Hierarchical multi-agent coordination is a long-term objective. Begin with logical roles; do not add separate agent processes or distributed orchestration before value is demonstrated. Requirements: FR-02, FR-04, FR-11, NFR-08. |
| DT-008 | Approved | Selectively reuse suitable scientific libraries, application APIs, documented CLIs, and controlled adapters while retaining authority over project state, calculations, dependencies, validation, regulatory knowledge, security, authorization, and approvals. | Evaluate suitability, security, privacy, licensing, maintenance, dependencies, costs, reproducibility, and integration. Keep external components replaceable where practical. |
| DT-009 | Approved | Evolutionary modular monolith with hexagonal architecture, explicit versioned contracts, dependency inversion, testable modules, and domain independence from infrastructure. | Use OOP where suitable and pure/immutable numerical methods where they improve reproducibility. No microservices, distributed infrastructure, or dynamic plugins without demonstrated justification. |
| DT-010 | Approved | Security and privacy by design/default with least privilege, zero implicit trust, defense in depth, secure failure, data minimization, oversight, traceability, and accountability. | Private by default; controlled tools and credentials; project isolation; prompt-injection defenses; explicit approvals; optional telemetry off by default; user-controlled data rights; consent for collective learning. External frameworks/prompts/providers/plugins are never the sole security boundary. |

## Approved implementation decisions

| ID | Status | Decision | Consequences and traceability |
|---|---|---|---|
| DI-001 | Approved | Python is the primary implementation language; additional languages require measurable justification. Use OOP where useful, composition, explicit contracts, typing, and modular boundaries. | Python version, packaging backend and source layout remain M0 selections. |
| DI-002 | Approved | Establish a broad scientific ecosystem from the beginning by evaluating NumPy, SciPy, pandas, SymPy, Pint, Pydantic, Matplotlib, Plotly, NetworkX, pvlib, pandapower, PyPSA, Pyomo, CVXPY, statsmodels, Shapely, and pyproj. | Candidate list only. Add only dependencies justified by an approved capability and screened for license, maintenance, compatibility, supply chain, and cost. |
| DI-003 | Approved | Use hybrid AI orchestration controlled by ElectriForge; selectively reuse frameworks/SDKs when justified. | ElectriForge retains authority over state, permissions, calculations, tools, validation, approvals, dependencies, and security. |
| DI-004 | Approved | Hybrid accessible AI with initial monetary budget USD 0; prioritize local/open resources and authorized free services. | No paid service, quota circumvention, or assumption of permanent free tiers. Hardware and resource costs still exist. Engineering core works without AI. |
| DI-005 | Approved | Local-first persistence using SQLite and local artifact storage as initial architectural direction, replaceable behind ports with future PostgreSQL evolution. Engineering project management is a transversal intelligence capability. | Preserve requirements, constraints, activities, decisions, calculations, artifacts, dependencies, approvals, risks, validation evidence, and history. No database package/service installed or provisioned by this decision. |
| DI-006 | Approved | Build a modular local browser-based engineering workspace integrating agent interaction, project management, scientific visualization, calculations, artifacts, approvals, validation, and documentation progressively. | Responsive/accessibility requirements; presentation remains independent of engineering core. Framework and implementation remain milestone-gated. |
| DI-007 | Approved | First integrated PV energy-assessment project and progressive ability to create, inspect, modify, validate, and manage artifacts in professional engineering software. | AutoCAD, Revit, FreeCAD, LibreCAD, IfcOpenShell, Bonsai, MATLAB, GNU Octave, PowerFactory, OpenDSS, MATPOWER, ATPDraw, QGIS, KiCad, LibreOffice, Excel and LaTeX are candidates, not mandatory dependencies. Prefer native APIs/SDKs, documented CLIs and structured files. Proprietary apps remain optional and require legitimate user licenses. |
| DI-008 | Approved | Use seven benchmark categories: B1 Unit, B2 Scientific, B3 Tool, B4 Agent, B5 Project, B6 Adversarial, B7 Generalization. | Independent references and preapproved quantitative tolerances. Critical engineering, security, privacy or authorization failure blocks that capability regardless of aggregate score. |
| DI-009 | Approved | Risk-based supervised autonomy with L1 authorized low-risk autonomous, L2 supervised reversible, L3 explicit approval for critical operations, L4 prohibited in initial phase. | Model cannot grant permissions. Approval binds action, parameters, scope and project revision. Prefer reversible changes. Concrete operation mapping needs threat-model design. |
| DI-010 | Approved | Codex is principal development collaborator; use incremental requirements, tests, scientific/security validation, reproducible environments, documentation, dependency governance and improvement. | Codex development skills are separate from ElectriForge engineering skills. Tool/skill installation still requires separate permission. |
| DI-011 | Approved | Apache-2.0 source licensing; private-by-default project data, telemetry off by default, authorized collective learning, respect third-party rights, progressive Colombia-first legal readiness. | Original documentation license remains open; no legal compliance/certification claim without qualified evaluation. |
| DI-012 | Approved | Use incremental functional milestones and supervised acceptance; ElectriForge development itself is managed as an engineering project. | M0 was accepted 2026-12-10; M1 was subsequently authorized for Windows-only implementation with USD 0; M2–M7 require later authorization. |

## Historical conceptual decisions

The earlier DC register below preserves history. Where a former decision could be read as conflicting with DT-001–DT-010, the newer technical baseline governs implementation design while the historical record remains visible.

| ID | Historical status | Decision |
|---|---|---|
| DC-001 | Approved | Extensible electrical engineering agent |
| DC-002 | Approved | Photovoltaics as first specialization |
| DC-003 | Proposed | Persistent engineering project as fundamental unit; superseded by approved DT-005 |
| DC-004 | Approved | Level 4 supervised semiautonomy as long-term goal; internal concept, not an external standard or initial release target |
| DC-005 | Approved | Open engineering ecosystem |
| DC-006 | Proposed | Avoid unnecessary model and vendor dependencies; now expressed more precisely in DT-007 and DT-008 |
| DC-007 | Proposed | Academic, professional, and research modes |
| DC-008 | Proposed | Community knowledge review and governance model |
| DC-009 | Approved | Critical engineering collaborator |
| DC-010 | Proposed | Formal constitution of project principles |
| DC-011 | Proposed | Explicit multidimensional uncertainty and provenance |
| DC-012 | Proposed | Dependency-driven invalidation and recomputation; superseded by approved DT-006 |
| DC-013 | Approved | Supervised hybrid learning |
| DC-014 | Approved | Dynamic supervised engineering methodologies |
| DC-015 | Approved | Extensible engineering environment |
| DC-016 | Approved | Hierarchical hybrid architecture; compatible with DT-007 only as a progressive logical coordination goal, not justification for early separate processes |
| DC-017 | Approved | Open intelligence ecosystem applied to electrical engineering |
| DC-018 | Approved | Initially free to use, with possible future expansion; not a zero-cost guarantee |
| DC-019 | Approved | Extensible core with a first working specialization |
| DC-020 | Approved | Centralized repository for project development |
| DC-021 | Approved | Codex as primary future coding workflow |
| DC-022 | Open | Final name, domain, and trademark clearance |
| DC-023 | Approved | Contemporary science and engineering visual direction |
| DC-024 | Approved | Apache License 2.0 for original software |
| DC-025 | Approved | ElectriForge replaces Faradia as working project name |
| DC-026 | Approved | English as official language of repository documentation |

**Language note:** DC-026 expressly requires English repository documentation. English identifiers, comments, commits, issues, and pull requests are the established repository convention in `AGENTS.md`; the product may support multiple languages.

## Proposed concrete technical choices (not approved)

Python, SQLite/local artifacts and a local browser workspace have approved direction under DI-001, DI-005 and DI-006. Specific Python versions, package set, packaging/lock tool, UI framework, provider/model, schemas and numerical thresholds remain proposals until selected and recorded. The technical evaluation report is a candidate comparison, not evidence of installed/tested capabilities.

## Authorization state

M0 was accepted on 2026-12-10 based on the Windows and founder-supplied Linux evidence in `docs/project-management/M0_ACCEPTANCE.md`; macOS was deferred. M1 was separately authorized on 2026-12-10 for the bounded Windows-local workspace in `docs/project-management/SCOPE_BASELINE.md`. M2–M7 remain unauthorized. No AI provider/service activation, paid expenditure, deployment, CI, or remote project-management resources are authorized. The founder's standing instruction authorizes reviewed commits and pushes; it does not expand implementation scope.

## Open decisions and investigations

- Detailed first-demonstration metering/system boundary, data contract, input sources, chosen model complexity, deliverables, and quantitative acceptance criteria (the high-level grid-connected, no-storage direction is approved by DI-007).
- Specific Colombian and international normative editions, permitted reference access, and rules requiring qualified legal/engineering review.
- Exact Python compatibility range, dependency/package manager/toolchain versions, local model/hardware targets, provider/data-egress policy, persistence schema/backup details, browser framework, and execution isolation mechanism.
- Quantified accuracy, physical plausibility, reproducibility, security, accessibility, and cost acceptance criteria.
- Privacy retention, consent, data export/deletion, incident response, external transfer, and multi-user access policies.
- Documentation-specific license, trademark policy, public release policy, maintainer roles, contribution agreement, appeals, and knowledge promotion controls.
- Concrete operation mapping for L1–L4 and review responsibilities for safety-relevant actions.
- Product project-management record schema, planning-agent responsibilities, allowed baseline updates, forecasting methods, and authority boundaries.
- Status of public security reports and exact revisions for candidate third-party agent runtimes before any experiment.

## Register management

For future decisions, record date, owner, context, alternatives, rationale, consequences, status, and related requirement IDs. Never retroactively label a proposal approved. Preserve superseded decisions for history rather than erasing them.
