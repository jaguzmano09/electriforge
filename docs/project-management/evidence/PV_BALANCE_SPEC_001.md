# Synthetic PV AC energy balance: preregistered specification

Founder authorization: 2026-12-30, a bounded synthetic scientific increment; it does not accept M1-R2 or authorize unrestricted M2/M3. Inputs are aligned interval AC energy demand and generation, in kWh, at one declared meter boundary. No storage, curtailment, export cap, losses or PV yield model is included.

Each interval has ISO-8601 start and end with explicit UTC offset, the source zone UTC, positive duration, and nonnegative finite decimal-text energies. Inputs using local time require a separately reviewed conversion before this calculation. Input order must be strictly chronological, consecutive and non-overlapping; differing interval durations are permitted. Do not silently fill missing values or infer energy from power. Results preserve UTC instants, source zone and inputs. Output is a deterministic draft, not professionally validated engineering.

Per interval and for totals: self-consumption = min(generation,demand); export = generation - self-consumption; import = demand - self-consumption. Coverage = total self-consumption / total demand and self-consumption ratio = total self-consumption / total generation; either is null when its denominator is zero. Inputs have at most six fractional digits and a maximum of 1,000,000,000 kWh per interval, with at most 10,000 intervals. Decimal arithmetic uses precision 50. Ratios are rounded to 8 decimal places, half-even, only on output; energy results remain exact within those bounds.

Predefined analytical references, established before execution:

| Case | Demand / generation in kWh | Expected self-consumption, import, export | Expected ratios |
|---|---|---|---|
| PV-B01 | 3 / 1 | 1, 2, 0 | 0.33333333, 1.00000000 |
| PV-B02 | 1 / 3 | 1, 0, 2 | 1.00000000, 0.33333333 |
| PV-B03 | 0 / 0 | 0, 0, 0 | null, null |
| PV-B04 | intervals 2 / 3 and 4 / 1 | totals 3, 3, 1 | 0.50000000, 0.75000000 |

Negative, missing, nonfinite, malformed, naive, overlapping, out-of-order and gapped inputs must fail visibly; no partial result. Additional property checks establish both interval and aggregate conservation. No real input, regulatory compliance, equipment design or scientific certification is asserted.
