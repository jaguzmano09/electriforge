# Validation and Quality Strategy — Proposed

| Layer | Objective | Photovoltaic example |
|---|---|---|
| V1 — Data | Check provenance, units, completeness, timestamps | Distinguish missing irradiance from measured zero |
| V2 — Mathematics | Check formulas, dimensions, and invariants | Power/energy conversions and energy balance |
| V3 — Computation | Check implementation and independent numerical comparison | Unit, property-based, integration, and regression tests |
| V4 — Physics | Check equipment constraints and physical plausibility | PV string voltage at temperature extremes |
| V5 — Standards | Check applicable jurisdiction, edition, clause, and limits | Electrical installation and protection requirements |
| V6 — Integrated | Check system-wide and cross-document consistency | Simulation, electrical design, financial model, and report agree |

## Required evidence record
For every test, record test ID, requirement ID, tool and model versions, referenced data and permissions, expected result, acceptance tolerance, observed output, independent method, status (not run / passed / failed / blocked), reviewer, and artifacts.

## Adverse-case catalog
At minimum: irradiance zero versus missing; mismatched W, Wh, and kWh; duplicated or missing hourly samples; timezone shifts; modified module datasheet; string voltage outside operating limits; contradictory source data; unknown electricity tariff; tool failure; missing user authorization; stale calculations; malicious instructions embedded in an external document; and confidentiality boundary violations.

## Candidate metrics
Dimensional and numerical error by quantity; seeded-error detection rate; reproducibility under pinned inputs and versions; requirement and test coverage; contradiction detection; cross-document consistency; compute cost; controlled autonomy; and the ability to decline an unsafe or unsupported conclusion.

Quantitative thresholds must be agreed **before** evaluating candidate implementations. Convergence is not the same as a correct result. A checked calculation is not the same as a professionally approved design.

## Current status
No test execution, benchmark validation, professional review, certified conformance, or acceptance threshold is claimed for the conceptual foundation.
