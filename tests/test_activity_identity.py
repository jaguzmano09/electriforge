"""Transactional migration and stable activity/WBS identity checks."""

import json
import sqlite3
from pathlib import Path

import pytest

from electriforge.adapters.desktop_protocol import handle_request


def request(folder: Path, operation: str, **values: object) -> dict[str, object]:
    return handle_request({"version": 1, "operation": operation, "folder": str(folder), **values})


def test_migration_rename_duplicates_delete_and_isolation(tmp_path: Path) -> None:
    one, two = tmp_path / "one", tmp_path / "two"
    one.mkdir()
    two.mkdir()
    project = {"title": "Synthetic", "objective": "", "scope": "", "exclusions": ""}
    initial = request(one, "create", project=project)
    request(two, "create", project=project)
    management = {"activities": ["Survey"], "assumptions": [], "pending": []}
    legacy = {
        "packages": [{"code": "1", "parent": "", "title": "Scope"}],
        "links": [{"activity": "Survey", "package": "1"}],
    }
    saved = request(
        one,
        "save",
        project=project,
        management=management,
        wbs=legacy,
        expected_project_id=initial["project_id"],
        expected_revision=initial["revision"],
    )
    migrated = request(
        one,
        "migrate_activity_ids",
        expected_project_id=initial["project_id"],
        expected_revision=saved["revision"],
    )
    records = migrated["activity_records"]
    assert isinstance(records, list) and len(records) == 1
    identity = records[0]["id"]
    stable = migrated["wbs_ids"]
    assert isinstance(stable, dict) and stable["links"] == [{"activity": identity, "package": "1"}]
    new_records = [{"id": identity, "title": "Renamed"}, {"id": "a" * 32, "title": "Renamed"}]
    with pytest.raises(ValueError, match="Duplicate activity IDs"):
        request(
            one,
            "save",
            project=project,
            management={**management, "activities": ["Renamed", "Renamed"]},
            activity_records=[new_records[0], new_records[0]],
            wbs_ids=stable,
            expected_project_id=initial["project_id"],
            expected_revision=migrated["revision"],
        )
    updated = request(
        one,
        "save",
        project=project,
        management={**management, "activities": ["Renamed", "Renamed"]},
        activity_records=new_records,
        wbs_ids=stable,
        expected_project_id=initial["project_id"],
        expected_revision=migrated["revision"],
    )
    reopened = request(one, "open")
    assert reopened["activity_records"] == new_records and reopened["wbs_ids"] == stable
    assert request(two, "open")["activity_records"] is None
    # An older revision-aware client may update other fields but cannot alter IDs by text.
    old_client = request(
        one,
        "save",
        project={**project, "objective": "Updated by legacy client"},
        management={**management, "activities": ["Renamed", "Renamed"]},
        expected_project_id=initial["project_id"],
        expected_revision=updated["revision"],
    )
    assert old_client["activity_records"] == new_records
    with pytest.raises(ValueError):
        request(
            one,
            "save",
            project=project,
            management={**management, "activities": ["Accidental overwrite"]},
            expected_project_id=initial["project_id"],
            expected_revision=old_client["revision"],
        )
    with pytest.raises(ValueError, match="uniquely named"):
        request(
            one,
            "save",
            project=project,
            management={**management, "activities": []},
            activity_records=[],
            wbs_ids=stable,
            expected_project_id=initial["project_id"],
            expected_revision=old_client["revision"],
        )
    with pytest.raises(ValueError, match="Project changed"):
        request(
            one,
            "save",
            project=project,
            management={**management, "activities": ["Renamed", "Renamed"]},
            activity_records=new_records,
            wbs_ids=stable,
            expected_project_id=initial["project_id"],
            expected_revision=migrated["revision"],
        )
    with sqlite3.connect(one / "electriforge.sqlite3") as db:
        assert (
            json.loads(db.execute("SELECT legacy_document FROM desktop_wbs_identity").fetchone()[0])
            == legacy
        )
    # Deletion requires the link to be removed explicitly in the same revision.
    removed = request(
        one,
        "save",
        project=project,
        management={**management, "activities": ["Renamed"]},
        activity_records=[new_records[1]],
        wbs_ids={"packages": stable["packages"], "links": []},
        expected_project_id=initial["project_id"],
        expected_revision=old_client["revision"],
    )
    assert removed["activity_records"] == [new_records[1]]
    assert request(one, "open")["wbs_ids"] == {"packages": stable["packages"], "links": []}
    with sqlite3.connect(one / "electriforge.sqlite3") as db:
        db.execute(
            "CREATE TRIGGER fail_identity_save BEFORE UPDATE ON desktop_wbs_identity "
            "BEGIN SELECT RAISE(ABORT, 'save failure'); END"
        )
    with pytest.raises(sqlite3.IntegrityError, match="save failure"):
        request(
            one,
            "save",
            project={**project, "title": "Must roll back"},
            management={**management, "activities": ["Changed"]},
            activity_records=[{"id": new_records[1]["id"], "title": "Changed"}],
            wbs_ids={"packages": stable["packages"], "links": []},
            expected_project_id=initial["project_id"],
            expected_revision=removed["revision"],
        )
    assert request(one, "open")["activity_records"] == [new_records[1]]
    assert request(one, "open")["revision"] == removed["revision"]


def test_ambiguous_migration_and_failed_write_preserve_original(tmp_path: Path) -> None:
    project = {"title": "Synthetic", "objective": "", "scope": "", "exclusions": ""}
    created = request(tmp_path, "create", project=project)
    project_id = str(created["project_id"])
    # Simulate a legacy conflict without using the new validator to construct it.
    with sqlite3.connect(tmp_path / "electriforge.sqlite3") as db:
        for index in (0, 1):
            db.execute(
                "INSERT INTO desktop_management VALUES(?,?,?,?)",
                (project_id, "activities", index, "Duplicate"),
            )
        db.execute(
            "INSERT INTO desktop_wbs VALUES(?,?)",
            (
                project_id,
                json.dumps(
                    {
                        "packages": [{"code": "1", "parent": "", "title": "Work"}],
                        "links": [{"activity": "Duplicate", "package": "1"}],
                    }
                ),
            ),
        )
    with pytest.raises(ValueError, match="conflict"):
        request(
            tmp_path, "migrate_activity_ids", expected_project_id=project_id, expected_revision=1
        )
    with sqlite3.connect(tmp_path / "electriforge.sqlite3") as db:
        assert db.execute("SELECT count(*) FROM desktop_activity_identity").fetchone()[0] == 0
        assert db.execute("SELECT count(*) FROM desktop_management").fetchone()[0] == 2
        assert db.execute("SELECT revision FROM projects").fetchone()[0] == 1
        db.execute("DELETE FROM desktop_management WHERE position=1")
        db.execute(
            "CREATE TRIGGER fail_migration BEFORE INSERT ON desktop_wbs_identity BEGIN SELECT RAISE(ABORT, 'migration failure'); END"
        )
    with pytest.raises(sqlite3.IntegrityError, match="migration failure"):
        request(
            tmp_path, "migrate_activity_ids", expected_project_id=project_id, expected_revision=1
        )
    with sqlite3.connect(tmp_path / "electriforge.sqlite3") as db:
        assert db.execute("SELECT count(*) FROM desktop_activity_identity").fetchone()[0] == 0
        assert db.execute("SELECT revision FROM projects").fetchone()[0] == 1
