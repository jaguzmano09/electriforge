# Preliminary Requirements and Traceability

These are proposed implementation requirements under approved DT-001–DT-010. They are not implemented capabilities. Priority **M** denotes needed for the first coherent demonstration; **E** denotes later evolution. Exact criteria and tolerances remain subject to pre-evaluation approval.

| ID | Priority | Requirement | Decision trace | Proposed acceptance evidence |
|---|---|---|---|---|
| FR-01 | M | Capture project objective, engineering scope, jurisdiction, constraints and missing inputs in structured project state. | DT-002, DT-003, DT-005 | Required-field and missing-input scenarios retained across revisions. |
| FR-02 | M | AI interprets the objective and proposes an evidence-aware method and plan from the first functional milestone. | DT-003, DT-007 | Structured plan validated against a reviewed task set; unsupported assumptions surfaced. |
| FR-03 | M | Persist project revisions, assumptions, decisions, approvals and artifacts; resume without treating conversation as authority. | DT-005 | Resume and compare revisions; project records independent from session log. |
| FR-04 | M | Invoke deterministic calculations through typed, authorized use cases and preserve inputs, versions, outputs and execution record. | DT-003, DT-007, DT-008, DT-010 | Reproducible request/result trace; unauthorized call denied. |
| FR-05 | E | Compare engineering alternatives against explicit feasibility and human-approved criteria. | DT-003, DT-005 | Criteria and assumptions trace to results. |
| FR-06 | M | Track calculation dependencies and invalidate affected derived artifacts after material input change. | DT-005, DT-006 | Mutation identifies descendants; stale output cannot remain current/validated. |
| FR-07 | M | Assess input quality and validate data, mathematics, computation and physical consistency within declared scope. | DT-003, DT-004 | Seeded faults and contradictory inputs produce findings; independent evidence recorded. |
| FR-08 | M | Enforce human approval for critical decisions and bind approval to action, parameters, scope and project revision. | DT-002, DT-003, DT-010 | Missing, stale, altered or out-of-scope approval blocks the action. |
| FR-09 | M | Produce traceable assessment documentation consistent with calculation and validation records. | DT-003, DT-005 | Report fields link to inputs, methods, versions, assumptions, results and open risks. |
| FR-10 | M | Demonstrate bounded photovoltaic energy assessment using authorized synthetic or independently licensed data. | DT-003, DT-004 | Reviewed case reruns; REF-PV-001 is excluded until permission and validation gates pass. |
| FR-11 | E | Delegate bounded work to specialist roles or agents only when justified. | DT-007 | Compare with single-agent baseline; validate returned work and maintain authority boundaries. |
| FR-12 | E | Promote project experience into shared knowledge only after abstraction, rights/privacy review, validation and human approval. | DT-005, DT-010 | Provenance and consent trail; private inputs absent from shared artifact. |
| NFR-01 | M | Enforce least-privilege local tool execution, project isolation and secure failure. | DT-001, DT-010 | Adversarial permission, traversal, symlink, cross-project and resource-bound tests. |
| NFR-02 | M | Keep projects private by default and control transfer, retention, export and deletion. | DT-001, DT-005, DT-010 | Data-flow and lifecycle tests; no external transmission absent explicit policy. |
| NFR-03 | M | Reproduce results for pinned inputs, algorithms and execution environment to approved criteria. | DT-004, DT-006 | Repeatability and provenance comparison. |
| NFR-04 | M | Support domain-neutral core contracts with photovoltaic specialization. | DT-008, DT-009 | Architecture boundary checks and specialization contract tests. |
| NFR-05 | M | Explain assumptions, sources, units, uncertainty, method, validation scope and limitations. | DT-002–DT-004 | Completeness and traceability review. |
| NFR-06 | M | Avoid mandatory ElectriForge charges and disclose external/API/infrastructure costs. | DT-001, DC-018 | Dependency and operating cost inventory; budget limits. |
| NFR-07 | M | Provide accessible workflows, with later quantitative target selected before UI acceptance. | DT-009, DT-010 | Keyboard, screen reader, contrast and WCAG target checks once chosen. |
| NFR-08 | E | Replace AI providers through explicit provider interfaces without silently assuming behavioral equivalence. | DT-001, DT-007 | Provider substitution and capability/failure comparison. |
| NFR-09 | M | Preserve project revision, audit event and artifact integrity across backup/restore. | DT-005, DT-010 | Recovery and integrity checks. |

## Requirement traceability

Implementation work must link: approved decision -> requirement -> design component/contract -> test/benchmark -> evidence -> approval. Every critical output records input provenance, units, algorithm and software versions, validation status and applicable project revision. Every approval identifies human authority, action, canonical parameters, scope and revision.

## Open quantitative criteria

Before tests are interpreted as pass/fail, approve quantity-specific numerical tolerances, time-series completeness policy, energy residual threshold, seeded-error detection target, reproducibility criterion, authorization failure target, resource/cost ceiling, minimum accessibility target, privacy retention period and failure behavior. A threshold cannot be relaxed after observing a failure without a documented decision and rerun under the new criterion.

## Language and licensing

English is the repository documentation language per DC-026. English identifiers, comments, commit text, issues and PRs follow the repository convention; UI localization is separate. Apache-2.0 applies to approved original software, not automatically to documentation, standards, datasets or dependencies.
