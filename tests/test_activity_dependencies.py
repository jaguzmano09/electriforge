"""Synthetic dependency persistence, validation and transactional behavior."""

import sqlite3
from pathlib import Path

import pytest

from electriforge.adapters.desktop_protocol import handle_request
from electriforge.adapters.project_backup import backup, restore
from electriforge.domain.activity_dependencies import dependency_order


def test_graph_validation() -> None:
    ids = ["a", "b", "c"]
    graph = {
        "durations": [
            {"activity": "a", "duration": None, "unit": None},
            {"activity": "b", "duration": "0", "unit": "h"},
        ],
        "edges": [{"predecessor": "b", "successor": "a"}],
    }
    order = dependency_order(graph, ids)
    assert order.index("b") < order.index("a")
    for bad in (
        {"durations": [], "edges": [{"predecessor": "a", "successor": "a"}]},
        {"durations": [], "edges": [{"predecessor": "missing", "successor": "a"}]},
        {
            "durations": [],
            "edges": [
                {"predecessor": "a", "successor": "b"},
                {"predecessor": "b", "successor": "a"},
            ],
        },
        {"durations": [{"activity": "a", "duration": "1", "unit": None}], "edges": []},
        {"durations": [{"activity": "a", "duration": "-1", "unit": "h"}], "edges": []},
    ):
        with pytest.raises(ValueError):
            dependency_order(bad, ids)


def test_dependency_compatibility_isolation_and_rollback(tmp_path: Path) -> None:
    one, two = tmp_path / "one", tmp_path / "two"
    one.mkdir()
    two.mkdir()
    project = {"title": "Synthetic", "objective": "", "scope": "", "exclusions": ""}
    management = {"activities": ["Survey", "Review"], "assumptions": [], "pending": []}
    wbs = {
        "packages": [{"code": "1", "parent": "", "title": "Work"}],
        "links": [{"activity": "Survey", "package": "1"}],
    }

    def call(folder: Path, operation: str, **values: object) -> dict[str, object]:
        return handle_request(
            {"version": 1, "operation": operation, "folder": str(folder), **values}
        )

    initial = call(one, "create", project=project)
    call(two, "create", project=project)
    saved = call(
        one,
        "save",
        project=project,
        management=management,
        wbs=wbs,
        expected_project_id=initial["project_id"],
        expected_revision=initial["revision"],
    )
    migrated = call(
        one,
        "migrate_activity_ids",
        expected_project_id=initial["project_id"],
        expected_revision=saved["revision"],
    )
    records = migrated["activity_records"]
    assert isinstance(records, list)
    a, b = records[0]["id"], records[1]["id"]
    graph = {
        "durations": [
            {"activity": a, "duration": None, "unit": None},
            {"activity": b, "duration": "1.5", "unit": "h"},
        ],
        "edges": [{"predecessor": b, "successor": a}],
    }
    values = {
        "project": project,
        "management": management,
        "activity_records": records,
        "wbs_ids": migrated["wbs_ids"],
        "expected_project_id": initial["project_id"],
    }
    updated = call(
        one, "save", **values, activity_dependencies=graph, expected_revision=migrated["revision"]
    )
    reopened = call(one, "open")
    assert reopened["activity_dependencies"] == graph
    assert reopened["dependency_order"] == [b, a]
    assert reopened["wbs_ids"] == migrated["wbs_ids"]
    assert call(two, "open")["activity_dependencies"] == {"durations": [], "edges": []}
    with pytest.raises(ValueError, match="Project changed"):
        call(
            one,
            "save",
            **values,
            activity_dependencies=graph,
            expected_revision=migrated["revision"],
        )
    # An older identity-aware client omits the new field; it must be preserved.
    old = call(one, "save", **values, expected_revision=updated["revision"])
    assert old["activity_dependencies"] == graph
    archive = tmp_path / "synthetic.zip"
    backup(one, archive)
    recovered = tmp_path / "recovered"
    restore(archive, recovered)
    assert call(recovered, "open")["activity_dependencies"] == graph
    with pytest.raises(ValueError):
        call(
            one,
            "save",
            project=project,
            management={**management, "activities": ["Survey"]},
            activity_records=records[:1],
            wbs_ids=migrated["wbs_ids"],
            expected_project_id=initial["project_id"],
            expected_revision=old["revision"],
        )
    with sqlite3.connect(one / "electriforge.sqlite3") as db:
        db.execute(
            "CREATE TRIGGER fail_deps BEFORE UPDATE ON desktop_activity_dependencies BEGIN SELECT RAISE(ABORT, 'dependency failure'); END"
        )
    with pytest.raises(sqlite3.IntegrityError, match="dependency failure"):
        call(
            one,
            "save",
            **{**values, "project": {**project, "title": "Must roll back"}},
            activity_dependencies={"durations": [], "edges": []},
            expected_revision=old["revision"],
        )
    after = call(one, "open")
    assert after["activity_dependencies"] == graph
    assert after["revision"] == old["revision"] and after["project"] == project
