# Synthetic AC PV energy balance — initial evaluation

Baseline: `c3373c1da4d69dcf1faa75f1617530642c12b2c2`. Scope: standalone experimental Python calculation, synthetic data only. The specification and analytical reference expectations in [PV_BALANCE_SPEC_001.md](PV_BALANCE_SPEC_001.md) were written before execution.

## Executed checks

In the selected Linux executor, CPython 3.12.16:

- `PYTHONPATH=src python -m unittest discover -s tests -v` in an isolated directory containing only the new module and its test: **4 tests passed**. These include the four analytical cases, 64 nonnegative integer conservation combinations, and invalid/missing/nonfinite/time gap/overlap/timezone rejection.
- `python -m compileall -q src tests`: passed.

These checks used the Python standard library and no project runtime dependencies. They were not the full repository test suite. pytest, Ruff and mypy were not available in this execution environment and were not run. Windows execution, desktop integration, integration with persisted project state and the existing locked environment remain unverified. No new dependency, external service, paid resource, private data, model or user device was used. This is software verification on bounded synthetic inputs, not independent engineering validation or professional acceptance.

## Limits and next work

UTC timestamps only; aligned contiguous AC kWh supplied by the caller; no missing intervals, power integration, storage, losses, curtailment or modeled PV generation. Quantities lack source-record persistence and uncertainty metadata. Ratios are rounded only at output; bounded input precision is specified. Before any practical use, independently review the equations, meter boundary, time-series conversions and inputs, add project revision/provenance recording and meaningful physical reference cases, and rerun the complete locked checks on the target Windows host. I-012 and filesystem, privacy and recovery risks remain open. No M1-R2 acceptance or general M2/M3 authorization is implied.
