# Decision Register

This register distinguishes founder-approved decisions from historical decisions, proposals, and unresolved questions. The ten technical decisions below were explicitly approved by the founder on 2026-12-08 and form the current technical design baseline. Approval establishes direction, not implementation authorization or a technology selection.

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

## Proposed technical choices (not approved)

The architecture and technology reports may recommend a Python-centered deterministic computation core, SQLite for an initial local persistence adapter, a local browser UI, typed tool contracts, an explicit state machine, and provider adapters. These remain proposals until founder approval. Any specific package, framework, model, vendor, schema, implementation status, or quantitative threshold must be recorded separately before adoption.

## Open decisions and investigations

- Exact first-demonstration project type, system boundary, inputs, and deliverable scope.
- Specific Colombian and international normative editions, permitted reference access, and rules requiring qualified legal/engineering review.
- Technology stack, local model/hardware targets, provider policy, persistence details, UI, and execution isolation mechanism.
- Quantified accuracy, physical plausibility, reproducibility, security, accessibility, and cost acceptance criteria.
- Privacy retention, consent, data export/deletion, incident response, external transfer, and multi-user access policies.
- Documentation-specific license, trademark policy, public release policy, maintainer roles, contribution agreement, appeals, and knowledge promotion controls.
- Authorization boundaries for Categories I–III and review responsibilities for safety-relevant actions.
- Status of public security reports and exact revisions for candidate third-party agent runtimes before any experiment.

## Register management

For future decisions, record date, owner, context, alternatives, rationale, consequences, status, and related requirement IDs. Never retroactively label a proposal approved. Preserve superseded decisions for history rather than erasing them.
