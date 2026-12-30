"""Synthetic dictionary compatibility, rollback and revision checks."""

import sqlite3
from pathlib import Path

import pytest

from electriforge.adapters.desktop_protocol import handle_request


def test_dictionary_compatibility_and_atomicity(tmp_path: Path) -> None:
    one, two = tmp_path / "one", tmp_path / "two"
    one.mkdir()
    two.mkdir()
    project = {"title": "Synthetic", "objective": "", "scope": "", "exclusions": ""}
    management = {"activities": ["Survey"], "assumptions": [], "pending": []}
    wbs = {
        "packages": [{"code": "1", "parent": "", "title": "Survey"}],
        "links": [{"activity": "Survey", "package": "1"}],
    }

    def call(folder: Path, operation: str, **values: object) -> dict[str, object]:
        return handle_request(
            {"version": 1, "operation": operation, "folder": str(folder), **values}
        )

    a = call(one, "create", project=project)
    call(two, "create", project=project)
    saved = call(
        one,
        "save",
        project=project,
        management=management,
        wbs=wbs,
        expected_project_id=a["project_id"],
        expected_revision=a["revision"],
    )
    assert saved["wbs_dictionary"] == []
    entry = {
        "code": "1",
        "description": "Inspect",
        "deliverable": "Notes",
        "responsible": "Reviewer",
        "acceptance": "Reviewed",
        "status": "open",
    }
    updated = call(
        one,
        "save",
        project=project,
        management=management,
        wbs=wbs,
        wbs_dictionary=[entry],
        expected_project_id=a["project_id"],
        expected_revision=saved["revision"],
    )
    assert call(one, "open")["wbs_dictionary"] == [entry]
    assert call(two, "open")["wbs_dictionary"] == []
    with pytest.raises(ValueError, match="Project changed"):
        call(
            one,
            "save",
            project=project,
            management=management,
            wbs=wbs,
            wbs_dictionary=[],
            expected_project_id=a["project_id"],
            expected_revision=saved["revision"],
        )
    for bad in (
        [{**entry, "status": "done"}],
        [{**entry, "code": "missing"}],
        [entry, entry],
        [{**entry, "responsible": "x" * 501}],
    ):
        with pytest.raises(ValueError):
            call(
                one,
                "save",
                project=project,
                management=management,
                wbs=wbs,
                wbs_dictionary=bad,
                expected_project_id=a["project_id"],
                expected_revision=updated["revision"],
            )
    # Older clients omit dictionary: preserve it and reject an orphaning WBS edit.
    old = call(
        one,
        "save",
        project=project,
        management=management,
        wbs=wbs,
        expected_project_id=a["project_id"],
        expected_revision=updated["revision"],
    )
    assert old["wbs_dictionary"] == [entry]
    with pytest.raises(ValueError, match="Dictionary code"):
        call(
            one,
            "save",
            project=project,
            management=management,
            wbs={"packages": [], "links": []},
            expected_project_id=a["project_id"],
            expected_revision=old["revision"],
        )
    with sqlite3.connect(one / "electriforge.sqlite3") as db:
        db.execute(
            "CREATE TRIGGER fail_dictionary BEFORE UPDATE ON desktop_wbs_dictionary BEGIN SELECT RAISE(ABORT, 'dictionary failure'); END"
        )
    with pytest.raises(sqlite3.IntegrityError, match="dictionary failure"):
        call(
            one,
            "save",
            project={**project, "title": "Must roll back"},
            management=management,
            wbs=wbs,
            wbs_dictionary=[{**entry, "description": "changed"}],
            expected_project_id=a["project_id"],
            expected_revision=old["revision"],
        )
    reopened = call(one, "open")
    assert reopened["wbs_dictionary"] == [entry]
    assert reopened["revision"] == old["revision"]
    assert reopened["project"] == project


def test_optional_fields_and_explicit_dictionary_removal(tmp_path: Path) -> None:
    project = {"title": "Synthetic", "objective": "", "scope": "", "exclusions": ""}
    management: dict[str, list[str]] = {"activities": [], "assumptions": [], "pending": []}
    wbs = {"packages": [{"code": "A", "parent": "", "title": "Work"}], "links": []}
    base = {"version": 1, "folder": str(tmp_path)}
    created = handle_request({**base, "operation": "create", "project": project})
    empty = {
        "code": "A",
        "description": "",
        "deliverable": "",
        "responsible": "",
        "acceptance": "",
        "status": "",
    }
    saved = handle_request(
        {
            **base,
            "operation": "save",
            "project": project,
            "management": management,
            "wbs": wbs,
            "wbs_dictionary": [empty],
            "expected_project_id": created["project_id"],
            "expected_revision": created["revision"],
        }
    )
    assert saved["wbs_dictionary"] == [empty]
    removed = handle_request(
        {
            **base,
            "operation": "save",
            "project": project,
            "management": management,
            "wbs": {"packages": [], "links": []},
            "wbs_dictionary": [],
            "expected_project_id": created["project_id"],
            "expected_revision": saved["revision"],
        }
    )
    assert removed["wbs_dictionary"] == []
