"""Synthetic, deterministic AC energy balance. No solar-yield model."""

from dataclasses import dataclass
from datetime import UTC, datetime
from decimal import ROUND_HALF_EVEN, Decimal, InvalidOperation, localcontext
from typing import TypedDict


class BalanceRow(TypedDict):
    start_utc: str
    end_utc: str
    demand_kwh: str
    generation_kwh: str
    self_consumption_kwh: str
    import_kwh: str
    export_kwh: str


class BalanceTotals(TypedDict):
    demand_kwh: str
    generation_kwh: str
    self_consumption_kwh: str
    import_kwh: str
    export_kwh: str
    demand_coverage_ratio: str | None
    self_consumption_ratio: str | None


class BalanceResult(TypedDict):
    method: str
    source_timezone: str
    units: str
    intervals: list[BalanceRow]
    totals: BalanceTotals


@dataclass(frozen=True, slots=True)
class Interval:
    start: str
    end: str
    demand_kwh: str
    generation_kwh: str


def _instant(value: str) -> datetime:
    try:
        parsed = datetime.fromisoformat(value)
        if parsed.tzinfo is None or parsed.utcoffset() != UTC.utcoffset(parsed):
            raise ValueError("Explicit UTC timestamps are required")
        return parsed.astimezone(UTC)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError("Invalid or timezone-naive timestamp") from exc


def _energy(value: str) -> Decimal:
    if not isinstance(value, str) or len(value) > 32:
        raise ValueError("Energy must be bounded decimal text in kWh")
    try:
        result = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError("Invalid energy") from exc
    if not result.is_finite() or result < 0 or result > Decimal("1000000000"):
        raise ValueError("Energy must be finite and nonnegative")
    exponent = result.as_tuple().exponent
    if not isinstance(exponent, int) or exponent < -6:
        raise ValueError("At most six decimal places are supported")
    return result


def _ratio(numerator: Decimal, denominator: Decimal) -> str | None:
    if denominator == 0:
        return None
    return str(
        (numerator / denominator).quantize(Decimal("0.00000001"), rounding=ROUND_HALF_EVEN)
    )


def calculate_balance(intervals: list[Interval], source_timezone: str) -> BalanceResult:
    """Calculate interval energy balance for a contiguous, aligned synthetic series."""
    if source_timezone != "UTC":
        raise ValueError("Only UTC source timestamps are currently supported")
    if not intervals or len(intervals) > 10000:
        raise ValueError("Between one and 10000 intervals are required")
    with localcontext() as context:
        context.prec = 50
        previous = None
        rows: list[BalanceRow] = []
        total_d = total_g = total_a = Decimal(0)
        for item in intervals:
            start, end = _instant(item.start), _instant(item.end)
            if end <= start or (previous is not None and start != previous):
                raise ValueError("Intervals must be positive, ordered and contiguous")
            demand, generation = _energy(item.demand_kwh), _energy(item.generation_kwh)
            used = min(demand, generation)
            rows.append(
                {
                    "start_utc": start.isoformat(),
                    "end_utc": end.isoformat(),
                    "demand_kwh": str(demand),
                    "generation_kwh": str(generation),
                    "self_consumption_kwh": str(used),
                    "import_kwh": str(demand - used),
                    "export_kwh": str(generation - used),
                }
            )
            total_d += demand
            total_g += generation
            total_a += used
            previous = end
        return {
            "method": "pv-ac-balance-v1",
            "source_timezone": source_timezone,
            "units": "kWh",
            "intervals": rows,
            "totals": {
                "demand_kwh": str(total_d),
                "generation_kwh": str(total_g),
                "self_consumption_kwh": str(total_a),
                "import_kwh": str(total_d - total_a),
                "export_kwh": str(total_g - total_a),
                "demand_coverage_ratio": _ratio(total_a, total_d),
                "self_consumption_ratio": _ratio(total_a, total_g),
            },
        }
