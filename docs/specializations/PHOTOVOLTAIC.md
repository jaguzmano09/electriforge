# Photovoltaic Engineering — First Specialization

**Approved:** photovoltaic engineering is the first specialization. **Proposed demonstration scope:** grid-connected commercial/industrial rooftop PV for self-consumption, without storage. Confirm project type, jurisdiction, limits, and acceptance criteria before implementation.

## Candidate skills
| ID | Engineering skill | Main output and control |
|---|---|---|
| PV-001 | Demand characterization | Load profile and coverage/quality assessment |
| PV-002 | Time-series processing | Alignment, timezone, missing-versus-zero handling |
| PV-003 | Solar resource | Source, plane, units, resolution, and uncertainty |
| PV-004 | Orientation assessment | Azimuth, tilt, conventions, and consequences |
| PV-005 | Roof geometry | Usable area, obstacles, safety and access constraints |
| PV-006 | Module layout | Reproducible count, spacing, exclusion zones |
| PV-007 | Datasheet analysis | Versioned module/equipment electrical parameters |
| PV-008 | Inverter selection | Electrical and operational compatibility |
| PV-009 | PV string configuration | Voltage/current checks at expected extremes |
| PV-010 | Energy simulation | Documented AC energy estimates and losses |
| PV-011 | Energy balance | Self-consumption, imports, exports, and coverage |
| PV-012 | Conductors | Ampacity, voltage drop, temperature and installation conditions |
| PV-013 | Protection and grounding | Applicable protection, bonding, and standards checks |
| PV-014 | Financial analysis | Cash flows, NPV, IRR, payback, assumptions, scenarios |
| PV-015 | Multi-criteria comparison | Feasible alternatives, priorities, sensitivity |
| PV-016 | Independent audit | Consistency, reproducibility, evidence, open issues |

These skills are proposed procedures, not validated or implemented functionality.

## Simplified energy-balance invariant
For synchronized intervals with AC generation G and load demand D, expressed as non-negative kWh across the same energy boundary, and **without storage or curtailment**:

- Self-consumption A = min(G, D)
- Export X = max(G - D, 0)
- Import I = max(D - G, 0)
- Check: G = A + X, and D = A + I

Across a series:
- Demand coverage = sum(A) / sum(D).
- Relative PV generation = sum(G) / sum(D).
- PV self-consumption ratio = sum(A) / sum(G).

Where a denominator is zero, the ratio is undefined. Do not apply these relations unchanged to battery operation, export limits, time-aggregation artifacts, multiple metering boundaries, or curtailed generation. Matching annual totals alone is not enough; the balance must be evaluated on aligned time intervals.

## Simulation and electrical design constraints
Document irradiance transposition to the array plane, temperature, shading, availability, clipping, electrical and inverter losses, and uncertainty according to the approved scope. Never treat missing observations as measured zero. Never confuse W and Wh.

Use actual equipment documentation, local environmental conditions, and applicable electrical standards when assessing PV strings, conductors, protection, grounding, interconnection, and safety distances. A rule of thumb is never a substitute for a reviewed final design.

## Required outputs
Engineering calculation report; supported drawings and equipment specifications; time series, reproducible scripts and data provenance; energy and economic analysis; alternative comparison; decisions and assumptions log; independent validation report; human approval record.

Changing a module, inverter, layout, tariff, or source dataset must trigger a dependency review and possible recomputation.

See the privacy-preserving [reference case plan](../benchmarks/REFERENCE_PV_001.md).
