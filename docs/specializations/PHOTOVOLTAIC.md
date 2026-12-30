# Photovoltaic Engineering — First Specialization

> **Bounded increment, 2026-12-30:** The founder authorized an experimental synthetic-only AC energy balance using supplied demand and generation. Its [specification](../project-management/evidence/PV_BALANCE_SPEC_001.md) and [evaluation](../project-management/evidence/PV_BALANCE_EVALUATION_001.md) state the evidence and limits. This standalone code does not model PV yield or authorize real projects, general M2/M3 scope, or milestone acceptance. Earlier statements below about all implementation awaiting M3 are superseded only for this narrowly scoped experiment.

**Approved:** photovoltaic engineering is ElectriForge's first specialization (DC-002, DT-003).
**Approved initial project direction (DI-007):** integrated grid-connected photovoltaic energy assessment without storage. The rooftop/commercial-industrial user segment is not specified. Exact metering boundary, input format, model level, jurisdictional claims and acceptance criteria still require design/review; implementation is not authorized before M3 approval.

## First demonstration boundary proposal

Start with synchronized demand and PV AC generation (or the lowest model level approved after method comparison) and calculate import/export/self-consumption by interval. Include AI-assisted objective interpretation, data quality, uncertainty, method planning, tool coordination and traceable explanation from the first functional milestone. Keep calculations deterministic and independently verifiable.

Do not imply roof geometry/layout, module or inverter selection, string design, conductor sizing, protection/grounding, regulatory compliance, storage, export limitation or financial performance in the first assessment unless separately scoped and approved. `REF-PV-001` remains restricted and non-executable until its documented permission and review gates are met.

## Candidate engineering skills (not implemented or validated)

| ID | Procedure | Principal outputs / controls |
|---|---|---|
| PV-001 | Demand characterization | Load profile, coverage and data quality |
| PV-002 | Time-series processing | Alignment, time zone, interval semantics, missing-vs-zero findings |
| PV-003 | Solar resource characterization | Source, plane, units, resolution and uncertainty |
| PV-004 | Orientation assessment | Azimuth/tilt conventions and consequences |
| PV-005 | Roof geometry | Usable area, obstacles, access and safety constraints |
| PV-006 | Module layout | Reproducible count, spacing and exclusion zones |
| PV-007 | Datasheet analysis | Versioned equipment parameters and source |
| PV-008 | Inverter selection | Electrical and operational compatibility |
| PV-009 | PV string configuration | Voltage/current checks under specified conditions |
| PV-010 | Energy simulation | Documented AC estimate, model and losses |
| PV-011 | Energy balance | Self-consumption, imports, exports and distinct ratios |
| PV-012 | Conductors | Ampacity, voltage drop, temperature and installation assumptions |
| PV-013 | Protection and grounding | Applicable reviewed protection and grounding checks |
| PV-014 | Financial analysis | Cash flows, NPV, IRR, payback and scenarios |
| PV-015 | Multi-criteria comparison | Feasible alternatives, priorities and sensitivity |
| PV-016 | Independent audit | Consistency, reproducibility, evidence and open issues |

Each skill should eventually have a stable ID/version, objective, typed required inputs/units, preconditions, method, allowed tools, restrictions, outputs, validation requirements, sources, authorization requirements and limitations. Procedure texts do not establish validated competence.

## Energy balance definitions

For aligned intervals with nonnegative AC generation `G` and demand `D` expressed as energy on the same boundary, without storage, curtailment or export constraints:

- Self-consumption `A = min(G, D)`.
- Export `X = max(G - D, 0)`.
- Import `I = max(D - G, 0)`.
- Invariant: `G = A + X` and `D = A + I` per interval and in sum.
- **Demand coverage / self-sufficiency ratio:** `sum(A) / sum(D)`.
- **PV self-consumption ratio:** `sum(A) / sum(G)`.
- **Generation-to-demand ratio:** `sum(G) / sum(D)`.

These are distinct quantities. Each ratio is undefined when its denominator is zero. Annual totals alone may conceal interval mismatch. Do not apply the equations unchanged to batteries, curtailment, export caps, mismatched meter boundaries or interval aggregation artifacts.

## Scientific methodology candidates

Choose complexity according to the question and reference evidence:

1. **Balance-only:** supplied AC generation series plus demand; validates balance and data pipeline, but does not model PV yield.
2. **Energy estimate:** irradiance/resource, plane-of-array conversion where needed, module temperature, DC/AC conversion and declared losses; produces an estimate conditional on the input resource and assumptions.
3. **Expanded simulation:** shading, availability, inverter efficiency/clipping and selected electrical constraints, with appropriate input/source quality.

The first demonstration's method level remains open. Potential scientific library candidate: `pvlib-python`; its presence does not settle model selection, input quality or independent validation. Compare selected methods against independent analytical and software references. Record algorithm, package/software versions, model parameters, units, time resolution, uncertainty and limitations.

Time-series requirements: define sample start/end and timezone; align intervals; convert power to energy using interval duration and documented integration assumptions; preserve daylight-saving/source-time semantics; reject or explicitly handle missing, duplicate and irregular samples. Missing data is not measured zero. Do not sum kW values as kWh without integration.

## Evidence and scope limitation

Use the validation framework in `../VALIDATION.md`. V1–V3 are mandatory for a bounded energy assessment; V4 applies within the selected physical energy model; V5 is not claimed without verified applicable rules; V6 is limited to consistency of the assessment's inputs, calculations, decisions and report. A numerical output is not professional design approval.
