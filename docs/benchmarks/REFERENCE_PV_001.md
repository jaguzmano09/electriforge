# REF-PV-001 — Rooftop Photovoltaic Reference Case (Restricted Inputs)

**Status:** candidate benchmark, not validated; no raw materials committed.

## Rationale
The ecosystem was informed by an earlier multi-slope rooftop photovoltaic engineering project. That work revealed recurring challenges: incomplete demand records, time-aligned irradiation, equipment selection changes, roof layout optimization, electrical checks, uncertainty in energy simulations, and contradictory summary metrics.

The original drawings, time series, scripts, equipment files, economic inputs, final deliverables, and site-specific identifiers have **not** been re-audited for this public repository. No benchmark target values, original project name, or identifying data are published here. The private study is not a permissively licensed sample dataset merely because it inspired ElectriForge.

## Proposed benchmark acquisition gate
1. Obtain explicit permission from the data owner and document reuse rights.
2. Inspect original datasets and their revision history; ensure engineering inputs come from one coherent design revision.
3. Remove or anonymize site-identifying, personal, and confidential details.
4. Separate model inputs from expected answers; independently review reference outputs.
5. Freeze source versions, units, timezone, system boundaries, tariff assumptions, and methods.
6. Establish tolerances *before* executing the agent.
7. Test geometry, generation, self-consumption, electricity imports/exports, electrical sizing, economics, reports, and uncertainty.
8. Add independent cases and adverse conditions to avoid memorizing one worked example.

## Additional adverse test ideas
Module replacement after layout approval; hourly zero versus missing resource samples; seven months of consumption incorrectly represented as a full year; generation-to-demand confused with self-consumption coverage; inconsistent inverter limits; outdated equipment datasheets; and contradictory document revisions.

## Release constraints
Until permissions and evidence are available, use synthetic or independently licensed datasets. Any future public benchmark addition requires a separate authorization and copyright/privacy review. No test of this benchmark has been executed.
