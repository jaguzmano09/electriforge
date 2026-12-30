"""Hand-derived preregistered synthetic critical-path references."""

from copy import deepcopy
from pathlib import Path

import pytest

from electriforge.application.critical_path import calculate_critical_path


def graph(values: dict[str, str | None], edges: list[tuple[str, str]]) -> dict[str, object]:
    return {
        "durations": [
            {"activity": identity, "duration": value, "unit": "min" if value is not None else None}
            for identity, value in values.items()
        ],
        "edges": [{"predecessor": first, "successor": second} for first, second in edges],
    }


@pytest.mark.parametrize(
    ("values", "edges", "total", "critical", "count", "floats"),
    [
        ({"A": "2", "B": "3"}, [("A", "B")], "5", {"A", "B"}, "1", {}),
        (
            {"A": "2", "B": "3", "C": "5", "D": "1"},
            [("A", "B"), ("B", "D"), ("A", "C"), ("C", "D")],
            "8",
            {"A", "C", "D"},
            "1",
            {"B": "2"},
        ),
        (
            {"A": "2", "B": "3", "C": "3", "D": "1"},
            [("A", "B"), ("B", "D"), ("A", "C"), ("C", "D")],
            "6",
            {"A", "B", "C", "D"},
            "2",
            {},
        ),
        ({"A": "0", "B": "2"}, [("A", "B")], "2", {"A", "B"}, "1", {}),
        ({"A": "2", "B": "3", "C": "3"}, [("A", "B")], "5", {"A", "B"}, "1", {"C": "2"}),
        ({"A": "2", "B": "2"}, [], "2", {"A", "B"}, "2", {}),
        ({"A": "0", "B": "0"}, [("A", "B")], "0", {"A", "B"}, "1", {}),
    ],
)
def test_hand_derived_cases(
    values: dict[str, str | None],
    edges: list[tuple[str, str]],
    total: str,
    critical: set[str],
    count: str,
    floats: dict[str, str],
) -> None:
    data = graph(values, edges)
    original = deepcopy(data)
    result = calculate_critical_path(list(values), data)
    assert result["project_duration"] == total
    assert result["critical_path_count"] == count
    by_id = {item["id"]: item for item in result["activities"]}
    assert {identity for identity, item in by_id.items() if item["critical"]} == critical
    assert {(edge["predecessor"], edge["successor"]) for edge in result["critical_edges"]} == {
        (before, after) for before, after in edges if before in critical and after in critical
    }
    for identity, expected in floats.items():
        assert by_id[identity]["total_float"] == expected
    assert data == original


def test_unknown_units_invalid_and_precision() -> None:
    from decimal import localcontext

    chain = calculate_critical_path(["A", "B"], graph({"A": "2", "B": "3"}, [("A", "B")]))
    assert chain["activities"] == [
        {
            "id": "A",
            "earliest_start": "0",
            "earliest_finish": "2",
            "latest_start": "0",
            "latest_finish": "2",
            "total_float": "0",
            "critical": True,
        },
        {
            "id": "B",
            "earliest_start": "2",
            "earliest_finish": "5",
            "latest_start": "2",
            "latest_finish": "5",
            "total_float": "0",
            "critical": True,
        },
    ]
    assert calculate_critical_path(["A", "B"], graph({"A": "2", "B": None}, [("A", "B")])) == {
        "status": "incomplete",
        "missing_activity_ids": ["B"],
    }
    durations = {
        "durations": [
            {"activity": "A", "duration": "0.0001", "unit": "h"},
            {"activity": "B", "duration": "0.0001", "unit": "day"},
        ],
        "edges": [{"predecessor": "A", "successor": "B"}],
    }
    assert calculate_critical_path(["A", "B"], durations)["project_duration"] == "0.15"
    with localcontext() as context:
        context.prec = 2
        assert calculate_critical_path(["A", "B"], durations)["project_duration"] == "0.15"
    with pytest.raises(ValueError):
        calculate_critical_path([], graph({}, []))
    with pytest.raises(ValueError, match="cycle"):
        calculate_critical_path(["A", "B"], graph({"A": "1", "B": "1"}, [("A", "B"), ("B", "A")]))


def test_revision_bound_calculation_does_not_save(tmp_path: Path) -> None:
    from electriforge.adapters.desktop_protocol import handle_request

    project = {"title": "Synthetic", "objective": "", "scope": "", "exclusions": ""}
    base = {"version": 1, "folder": str(tmp_path)}
    created = handle_request({**base, "operation": "create", "project": project})
    saved = handle_request(
        {
            **base,
            "operation": "save",
            "project": project,
            "management": {"activities": ["A", "B"], "assumptions": [], "pending": []},
            "expected_project_id": created["project_id"],
            "expected_revision": created["revision"],
        }
    )
    migrated = handle_request(
        {
            **base,
            "operation": "migrate_activity_ids",
            "expected_project_id": created["project_id"],
            "expected_revision": saved["revision"],
        }
    )
    records = migrated["activity_records"]
    assert isinstance(records, list)
    ids = [item["id"] for item in records]
    request = {
        **base,
        "operation": "critical_path",
        "expected_project_id": created["project_id"],
        "expected_revision": migrated["revision"],
    }
    assert handle_request(request)["missing_activity_ids"] == ids
    saved_graph = handle_request(
        {
            **base,
            "operation": "save",
            "project": project,
            "management": {"activities": ["A", "B"], "assumptions": [], "pending": []},
            "activity_records": records,
            "wbs_ids": migrated["wbs_ids"],
            "activity_dependencies": graph({ids[0]: "2", ids[1]: "3"}, [(ids[0], ids[1])]),
            "expected_project_id": created["project_id"],
            "expected_revision": migrated["revision"],
        }
    )
    with pytest.raises(ValueError, match="Project changed"):
        handle_request(request)
    before = handle_request({**base, "operation": "open"})
    result = handle_request({**request, "expected_revision": saved_graph["revision"]})
    assert result["project_duration"] == "5" and result["critical_path_count"] == "1"
    assert handle_request({**base, "operation": "open"}) == before


def test_small_dags_against_exhaustive_path_enumeration() -> None:
    from itertools import combinations, product

    ids = ["A", "B", "C", "D"]
    possible = list(combinations(ids, 2))
    for flags in product((False, True), repeat=len(possible)):
        edges = [edge for edge, enabled in zip(possible, flags, strict=True) if enabled]
        predecessors = {identity: [a for a, b in edges if b == identity] for identity in ids}
        successors = {identity: [b for a, b in edges if a == identity] for identity in ids}
        paths: list[list[str]] = []

        def visit(path: list[str]) -> None:
            if not successors[path[-1]]:
                paths.append(path)
            for nxt in successors[path[-1]]:
                visit([*path, nxt])

        for identity in ids:
            if not predecessors[identity]:
                visit([identity])
        for numbers in product((0, 1), repeat=4):
            duration = dict(zip(ids, numbers, strict=True))
            lengths = [sum(duration[identity] for identity in path) for path in paths]
            longest = max(lengths)
            expected = [
                path for path, length in zip(paths, lengths, strict=True) if length == longest
            ]
            result = calculate_critical_path(
                ids, graph({identity: str(duration[identity]) for identity in ids}, edges)
            )
            assert result["project_duration"] == str(longest)
            assert result["critical_path_count"] == str(len(expected))
            assert {item["id"] for item in result["activities"] if item["critical"]} == {
                identity for path in expected for identity in path
            }
            assert {
                (edge["predecessor"], edge["successor"]) for edge in result["critical_edges"]
            } == {(a, b) for path in expected for a, b in zip(path, path[1:])}
