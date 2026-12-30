"""Experimental deterministic elapsed-time critical-path analysis."""

from typing import Any

from electriforge.domain.activity_dependencies import dependency_order


def _minutes(ticks: int) -> str:
    whole, fraction = divmod(ticks, 10000)
    return str(whole) if not fraction else f"{whole}.{fraction:04d}".rstrip("0")


def calculate_critical_path(ids: list[str], graph: dict[str, Any]) -> dict[str, Any]:
    """Return an exact critical subgraph or missing inputs; never mutate inputs."""
    if not ids or len(ids) != len(set(ids)):
        raise ValueError("At least one uniquely identified activity is required.")
    order = dependency_order(graph, ids)
    estimates = {item["activity"]: item for item in graph["durations"]}
    missing = [
        identity
        for identity in ids
        if identity not in estimates or estimates[identity]["duration"] is None
    ]
    if missing:
        return {"status": "incomplete", "missing_activity_ids": missing}
    factors = {"min": 1, "h": 60, "day": 1440}
    duration: dict[str, int] = {}
    for identity in ids:
        whole, _, fraction = estimates[identity]["duration"].partition(".")
        ticks = int(whole) * 10000 + int(fraction.ljust(4, "0"))
        duration[identity] = ticks * factors[estimates[identity]["unit"]]
    predecessors: dict[str, list[str]] = {identity: [] for identity in ids}
    successors: dict[str, list[str]] = {identity: [] for identity in ids}
    for edge in graph["edges"]:
        before, after = edge["predecessor"], edge["successor"]
        successors[before].append(after)
        predecessors[after].append(before)
    start: dict[str, int] = {}
    finish: dict[str, int] = {}
    for identity in order:
        start[identity] = max((finish[parent] for parent in predecessors[identity]), default=0)
        finish[identity] = start[identity] + duration[identity]
    total = max(finish.values())
    latest_start: dict[str, int] = {}
    latest_finish: dict[str, int] = {}
    for identity in reversed(order):
        latest_finish[identity] = min(
            (latest_start[child] for child in successors[identity]), default=total
        )
        latest_start[identity] = latest_finish[identity] - duration[identity]
    critical = {identity for identity in ids if latest_start[identity] == start[identity]}
    critical_edges = [
        edge
        for edge in graph["edges"]
        if edge["predecessor"] in critical
        and edge["successor"] in critical
        and finish[edge["predecessor"]] == start[edge["successor"]]
    ]
    counts: dict[str, int] = {}
    for identity in order:
        parents = [edge["predecessor"] for edge in critical_edges if edge["successor"] == identity]
        counts[identity] = (
            (sum(counts[parent] for parent in parents) if parents else 1)
            if identity in critical
            else 0
        )
    path_count = sum(
        counts[identity]
        for identity in critical
        if not successors[identity] and finish[identity] == total
    )
    return {
        "status": "complete",
        "unit": "elapsed_min",
        "project_duration": _minutes(total),
        "critical_path_count": str(path_count),
        "critical_edges": critical_edges,
        "activities": [
            {
                "id": identity,
                "earliest_start": _minutes(start[identity]),
                "earliest_finish": _minutes(finish[identity]),
                "latest_start": _minutes(latest_start[identity]),
                "latest_finish": _minutes(latest_finish[identity]),
                "total_float": _minutes(latest_start[identity] - start[identity]),
                "critical": identity in critical,
            }
            for identity in order
        ],
    }
