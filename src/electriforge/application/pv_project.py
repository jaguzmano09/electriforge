"""Validate and build a traceable synthetic AC energy-balance record."""

from datetime import UTC, datetime
from typing import Any
from uuid import uuid4

from electriforge.application.pv_balance import Interval, calculate_balance

ASSUMPTIONS = (
    "AC interval energies at one user-declared boundary; no storage, "
    "curtailment, export cap or inferred PV generation."
)


def build_record(data: Any, project_id: str, source_revision: int) -> dict[str, object]:
    if not isinstance(data, dict) or set(data) != {"source", "boundary", "intervals"}:
        raise ValueError("Source, AC boundary and intervals are required.")
    source, boundary, rows = data["source"], data["boundary"], data["intervals"]
    if any(
        not isinstance(item, str) or not item.strip() or len(item) > 500
        for item in (source, boundary)
    ):
        raise ValueError("Source and boundary must each contain 1–500 characters.")
    if not isinstance(rows, list) or not 1 <= len(rows) <= 50:
        raise ValueError("Provide between 1 and 50 synthetic intervals.")
    intervals = []
    for item in rows:
        if (
            not isinstance(item, dict)
            or set(item) != {"start", "end", "demand_kwh", "generation_kwh"}
            or any(not isinstance(value, str) or len(value) > 64 for value in item.values())
        ):
            raise ValueError("Each interval needs start, end, demand and generation text.")
        intervals.append(Interval(**item))
    result = calculate_balance(intervals, "UTC")
    return {
        "record_id": uuid4().hex,
        "project_id": project_id,
        "source_project_revision": source_revision,
        "recorded_project_revision": source_revision + 1,
        "created_utc": datetime.now(UTC).isoformat(),
        "data_classification": "synthetic",
        "source": source.strip(),
        "boundary": boundary.strip(),
        "assumptions": ASSUMPTIONS,
        "input_intervals": rows,
        "result": result,
        "validation_status": "experimental_not_engineering_validated",
    }
