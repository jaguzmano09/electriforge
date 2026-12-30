"""Validate project-local activity estimates and predecessor graph."""

import re
from decimal import Decimal
from typing import Any


def dependency_order(value: Any, ids: list[str]) -> list[str]:
    if not isinstance(value, dict) or set(value) != {"durations", "edges"}:
        raise ValueError("Invalid activity dependencies.")
    durations, edges = value["durations"], value["edges"]
    if (
        not isinstance(durations, list)
        or not isinstance(edges, list)
        or len(durations) > 100
        or len(edges) > 500
    ):
        raise ValueError("Activity dependency limit exceeded.")
    known = set(ids)
    seen_durations: set[str] = set()
    for item in durations:
        if not isinstance(item, dict) or set(item) != {"activity", "duration", "unit"}:
            raise ValueError("Invalid duration estimate.")
        activity, duration, unit = item["activity"], item["duration"], item["unit"]
        if not isinstance(activity, str) or activity not in known or activity in seen_durations:
            raise ValueError("Duration requires one existing activity ID.")
        seen_durations.add(activity)
        if duration is None and unit is None:
            continue
        if (
            not isinstance(duration, str)
            or not re.fullmatch(r"[0-9]{1,7}(?:\.[0-9]{1,4})?", duration)
            or Decimal(duration) > Decimal("1000000")
            or unit not in ("min", "h", "day")
        ):
            raise ValueError(
                "Duration requires a nonnegative decimal and unit min, h, or day; leave both blank if unknown."
            )
    followers: dict[str, list[str]] = {identity: [] for identity in ids}
    indegree = dict.fromkeys(ids, 0)
    seen_edges: set[tuple[str, str]] = set()
    for item in edges:
        if not isinstance(item, dict) or set(item) != {"predecessor", "successor"}:
            raise ValueError("Invalid predecessor relationship.")
        before, after = item["predecessor"], item["successor"]
        if (
            not isinstance(before, str)
            or not isinstance(after, str)
            or before not in known
            or after not in known
            or before == after
            or (before, after) in seen_edges
        ):
            raise ValueError(
                "Predecessor and successor must be distinct existing activity IDs; duplicate links are not allowed."
            )
        seen_edges.add((before, after))
        followers[before].append(after)
        indegree[after] += 1
    ready = [identity for identity in ids if indegree[identity] == 0]
    order = []
    while ready:
        identity = ready.pop(0)
        order.append(identity)
        for successor in followers[identity]:
            indegree[successor] -= 1
            if indegree[successor] == 0:
                ready.append(successor)
    if len(order) != len(ids):
        raise ValueError("Activity dependency cycle detected.")
    return order
