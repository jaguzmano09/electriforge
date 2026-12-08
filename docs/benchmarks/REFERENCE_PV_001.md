# REF-PV-001 — Rooftop Photovoltaic Reference Case (Restricted Inputs)

**Status:** anonymized conceptual reference only; not validated, not an authorized executable benchmark, and no raw materials or target values committed.

## Rationale and data boundary

ElectriForge's problem framing was informed by an earlier multi-slope rooftop PV project involving incomplete demand records, time-aligned solar resource, equipment changes, roof/layout constraints, electrical checks, energy estimates, economics and inconsistent summary metrics. These observations are contextual design input, not published ground truth.

Original drawings, time series, scripts, equipment files, financial inputs, final deliverables and site identifiers have not been re-audited or cleared for redistribution. No original project name, identifying data, reconstructed inputs or expected numerical results may be disclosed or used as a public executable case without separate rights/privacy review and founder authorization.

## Acquisition and validation gates

1. Obtain data owner permission and record specific reuse, modification and publication rights.
2. Audit source provenance, revision lineage, units, timezones, licensing and coherence of selected design revision.
3. Minimize and anonymize personal, site-identifying and confidential information; obtain privacy/legal review where applicable.
4. Separate model inputs from expected references; independent qualified reviewers establish the reference result and uncertainty.
5. Freeze system boundary, tariff (if any), method/software versions, temporal resolution and assumptions.
6. Approve quantity-specific acceptance tolerances before candidate runs.
7. Add synthetic and independently licensed cases to prevent one-project overfitting.
8. Obtain separate founder approval before executing, publishing or making this case part of a benchmark.

## Adverse-case ideas

Module/inverter/source revision changes after downstream approval; missing resource sample vs measured zero; partial-year demand treated as a full year; time-zone shift; generation-to-demand confused with demand coverage or self-consumption ratio; incompatible equipment limit; outdated datasheet; inconsistent tariff or meter boundary; contradictory document versions; stale approval; injected instruction in an imported file.

## Release constraints

Until all gates pass, use transparent synthetic cases or independently licensed references. No REF-PV-001 benchmark tests have been executed. Documentation of the case does not grant permission to access, reproduce, publish or compute with its original materials.
