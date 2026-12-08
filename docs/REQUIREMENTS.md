# Preliminary Requirements

These are proposed implementation requirements, not demonstrated capabilities. **M** means necessary for the first full demonstration; **E** means a later evolution. Exact quantitative test thresholds remain open.

| ID | Priority | Requirement | Proposed acceptance evidence |
|---|---|---|---|
| FR-01 | M | Capture engineering scope and constraints | Structured project with missing inputs identified |
| FR-02 | M | Adapt project methodology | Versioned plan changes appropriately after a constraint change |
| FR-03 | M | Maintain persistent project context | Resume without losing decisions and assumptions |
| FR-04 | M | Run skills and controlled tools | Reproducible inputs, outputs, versions, and execution log |
| FR-05 | M | Compare design alternatives | Feasibility and authorized criteria are explicit |
| FR-06 | M | Track result dependencies | Equipment change invalidates affected downstream calculations |
| FR-07 | M | Verify technical results | Seeded faults detected and evidence recorded |
| FR-08 | M | Require critical approval | Affected finalization blocked until reviewed |
| FR-09 | M | Produce consistent deliverables | Calculations, drawings, tables, and reports reconcile |
| FR-10 | M | Demonstrate full PV workflow | Reference case reruns against reviewed inputs |
| FR-11 | M | Delegate bounded specialist work | Task result and validation return to coordinating agent |
| FR-12 | E | Promote reviewed knowledge | Private experience cannot bypass human approval |
| NFR-01 | M | Secure and isolate execution | Permission and sandbox boundary tests |
| NFR-02 | M | Protect privacy | Consent and export/deletion controls validated |
| NFR-03 | M | Ensure reproducibility | Stable results for fixed input, algorithm, and environment |
| NFR-04 | M | Support extensibility | Domain-neutral skill contract with a PV specialization |
| NFR-05 | M | Explain results | Assumptions, sources, units, and limitations displayed |
| NFR-06 | M | Preserve initial economic accessibility | No mandatory ElectriForge charge; external costs visible |
| NFR-07 | M | Provide accessible workflows | Readability and navigation checks against later targets |
| NFR-08 | E | Support provider replacement | Documented interface and substitution test |

## Traceability requirements
Every implementation task should map to a requirement or approved decision. Every critical numerical output should have input provenance, units, algorithm version, test evidence, and a status. Each approval must identify its human authority, scope, and affected project revision.

## Missing quantitative criteria
Before implementation tests, define numerical tolerances, units, environmental and normative applicability, availability, cost ceilings, test coverage, minimum accessibility targets, and failure behavior. Never adjust thresholds after observing a failure merely to classify it as passing.

## Internationalization
English is mandatory for repository documentation (DC-026). Product UI localization is a separate design decision; no English-only end-user interface requirement is implied.
