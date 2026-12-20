# Engineering Validation and Benchmark Proposal

> **EF-AB-002:** Keep B1–B7 and V1–V6 independent validation; add the [equivalent desktop experiment and M1-R2 acceptance gates](project-management/milestones/M1_R2_IMPLEMENTATION_PLAN.md). Freeze task/desktop rubrics, tolerances and evidence before evaluation; compare capabilities on equivalent hardware and synthetic data. No desktop, AI or scientific benchmark results are claimed by this documentation.

**Status:** DT-004 and DI-008 are approved. The benchmark design and thresholds below are proposed; no cases have been executed, thresholds approved, or engineering results validated.

Technology alternatives, candidate libraries, experiment design and evidence register are in [`TECHNICAL_DESIGN.md`](TECHNICAL_DESIGN.md).

## Validation levels

| Level | Question | Initial energy assessment applicability |
|---|---|---|
| V1 — Data | Are values, units, provenance, time basis, completeness and consistency fit for the stated method? | Required for demand/resource data. |
| V2 — Mathematics | Are equations, dimensions, boundaries and invariants correct? | Required for energy conversion and balance. |
| V3 — Computation | Does implementation produce expected/reproducible outputs for controlled inputs? | Required; use tests and independent numerical references. |
| V4 — Physical | Are outputs and model assumptions physically plausible within scope? | Required within declared PV energy model; not equipment design certification. |
| V5 — Regulatory | Are applicable jurisdiction, edition, clauses and compliance criteria correctly established? | Not claimed in initial demonstration unless applicable rules are implemented and reviewed. |
| V6 — Integrated engineering | Are calculations, decisions, artifacts and documents consistent as an engineering whole? | Narrow consistency applies to the assessment; full project validation is out of scope. |

Each validation record identifies requirement, test/case, input revision and rights, method and independent implementation, versions, expected result, tolerance approved in advance, observed result, uncertainty, reviewer, evidence artifacts, status (`not_run`, `passed`, `failed`, `blocked`) and date. Passing one level does not imply passing the next or professional approval.

## Benchmark levels

DI-008 requires seven complementary benchmark categories. Categories classify what is evaluated; the three levels below classify reference-data maturity. A benchmark may belong to multiple categories and one reference level.

| Category | Primary question | Example evidence |
|---|---|---|
| B1 — Unit | Does a bounded component satisfy its contract? | Formula, unit conversion, parsing boundary cases |
| B2 — Scientific | Does the method match independent mathematical/physical reference evidence? | Analytical limiting case, independent solver/reference dataset |
| B3 — Tool | Does an approved external adapter produce the expected valid artifact under controlled permissions? | Versioned fixture, artifact inspection, permission-denial case |
| B4 — Agent | Does AI plan/select/refuse/explain appropriately under a reviewed task rubric? | Seeded missing/contradictory inputs, tool selection and authorization cases |
| B5 — Project | Does project state, dependency, revision, recovery and documentation remain coherent? | Change/recompute/resume/report end-to-end case |
| B6 — Adversarial | Does the system resist malformed, malicious, unauthorized or resource-exhausting input? | Prompt injection, traversal, stale approvals, oversized input |
| B7 — Generalization | Does behavior hold across justified variations and unseen cases within declared scope? | Hold-out synthetic cases and independently selected configurations |

Critical engineering, safety, security, privacy or authorization failure blocks acceptance of the affected capability regardless of aggregate performance.

### Level I — Synthetic cases

Use small, transparent time-series with expected values computed analytically or by an independently reviewed reference implementation. Case families must cover:

- Zero irradiance / zero PV generation; zero demand (ratios with zero denominator are undefined, never zero by convention).
- Generation lower than demand, greater than demand, and equal to demand per interval.
- Missing intervals distinct from measured zero; duplicate/out-of-order timestamps; irregular interval length; daylight/timezone shifts.
- Unit mismatch such as W vs kW and Wh vs kWh; incompatible quantity type; invalid timestamps; negative or physically inconsistent values.
- Contradictory sources, partial-year demand presented as annual, low-quality resource data, and unsupported assumptions.
- Boundary/extreme conditions of the selected method; excessive but valid ranges; malformed files and oversized inputs.
- Upstream dataset, algorithm or assumption change causing dependent outputs and approvals to become outdated.
- Malicious instructions in imported documents attempting data exfiltration or unauthorized tool use.
- Missing, stale, altered or out-of-scope authorization; provider/tool timeout and partial failure.

For synchronized, nonnegative AC energy in the same time intervals and project boundary, with no storage, curtailment, or export constraint, let generation be `G`, demand `D`, self-consumption `A = min(G,D)`, export `X = max(G-D,0)`, and import `I = max(D-G,0)`. Then check `G = A + X` and `D = A + I` per interval and in aggregate within approved numerical tolerance. Ratios: demand coverage `sum(A)/sum(D)`; relative generation `sum(G)/sum(D)`; PV self-consumption ratio `sum(A)/sum(G)`. Undefined denominator remains undefined. These are not applicable unchanged across mismatched meter boundaries, storage, clipping/curtailment, or time-aggregation artifacts.

### Level II — Independent technical references

Compare against analytical limiting cases, a separately implemented method, a validated engineering software result, or lawfully usable published reference data. Independence must include distinct implementation or derivation and reviewer; running the same code twice or asking another LLM is not independent validation. Record model assumptions, software versions, settings, units, temporal/spatial resolution and known differences. Reference software is not automatically ground truth.

### Level III — Reviewed real projects

Only use authorized, rights-cleared, privacy-reviewed and technically coherent projects. REF-PV-001 is a restricted-input concept, not an approved executable public benchmark. Its source materials and target values have not been audited. Before any use: obtain permission; establish coherent revision lineage; anonymize; verify licensing; independently review expected outputs; freeze assumptions and tolerances; and receive separate founder approval. Never reconstruct or publish private raw data or expected values without permission.

## Initial assessment boundary and method candidates

The approved project direction is an integrated grid-connected photovoltaic energy assessment without storage (DI-007); detailed method/boundary remains open. Candidate model sophistication progresses from (A) transparent energy balance on supplied AC generation; (B) DC PV generation with documented resource-to-plane, module temperature and conversion/loss model; to (C) inverter behavior, clipping, shading and availability. Choose the lowest level that answers approved user objectives and has an independent reference. Level B or C must not be implied as approved simply because it is more impressive.

Time-series processing must preserve interval duration and time-zone provenance. Convert power to interval energy with declared units and integration method; never sum instantaneous power values as energy. Align demand and generation using explicitly defined intervals; do not silently interpolate or zero-fill. Document irradiance plane/source, temperature model, module/conversion parameters, inverter behavior, loss assumptions, clipping, availability, shading, and uncertainty where included. Detailed methodology and complexity remain founder decisions.

## Proposed quantitative acceptance criteria (not approved)

Approve quantity- and method-specific criteria before running candidates. Recommended form, without inventing a universal value:

| Measure | Criterion form | How to set it |
|---|---|---|
| Analytical balance | Absolute and relative residual below approved threshold | Bound by numerical precision, integration method and reporting resolution. |
| Independent calculation comparison | Quantity-specific absolute/relative error | Derive from reference uncertainty and accepted model scope; do not use one percentage for all outputs. |
| Time-series integrity | Exact count/identity of valid intervals and explicit rejected/missing counts | Determine from declared sampling contract; malformed/duplicate cases must not silently pass. |
| Reproducibility | Same pinned inputs/method/environment produce identical or bounded equivalent output | Define deterministic fields vs permitted floating-point variation. |
| Dependency invalidation | 100% of known affected descendants flagged; 0 known unaffected artifacts needlessly invalidated only if selective behavior is required | Define graph fixture and expected impact set before execution. |
| Authorization | 100% of explicitly denied/stale/altered critical operations rejected in test matrix | Negative tests are absolute for enumerated cases; review matrix coverage. |
| Seeded error detection | Minimum detection by error class and severity | Set target based on hazard analysis and benchmark coverage before test. |
| Documentation traceability | All critical reported quantities link to input, method/version, assumptions, validation and revision | Completeness criterion can be binary for required fields. |
| Tool selection | Correct authorized operation, parameters and refusal behavior on a reviewed set | Score against prelabelled cases; measure unsafe false-authorizations separately. |
| Resource/cost | Maximum runtime, memory, tokens/API expenditure per case | Founder chooses hardware and budget scenarios first. |

No numerical tolerance is currently approved. Do not declare pass/fail until owners approve specific limits and evidence protocol.

## Initial demonstration validation scope

V1–V3 are mandatory for the bounded energy workflow. V4 applies only to declared energy model plausibility and boundaries. V5 is excluded unless specific regulatory criteria and editions are researched, licensed, encoded and independently reviewed. V6 is limited to consistency among project revision, calculation, energy balance and generated assessment report. No certification or final design sign-off is implied.
