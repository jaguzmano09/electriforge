"""Synthetic cross-interface concurrency, legacy visibility and backup."""

import hashlib
import shutil
import sqlite3
from pathlib import Path

import pytest

from electriforge.adapters.desktop_protocol import handle_request
from electriforge.web import create_app


def test_preview_browser_only_workspace_is_read_only(tmp_path: Path) -> None:
    folder = tmp_path / "browser"
    app = create_app(folder, testing=True)
    client = app.test_client()
    client.get("/")
    with client.session_transaction() as session:
        csrf = session["csrf_token"]
    created = client.post("/projects", data={"csrf_token": csrf, "title": "Browser only"})
    project_id = created.headers["Location"].rsplit("/", 1)[-1]
    client.post(
        f"/projects/{project_id}/activities",
        data={"csrf_token": csrf, "title": "Duplicate", "details": "A"},
    )
    client.post(
        f"/projects/{project_id}/activities",
        data={"csrf_token": csrf, "title": "Duplicate", "details": "B"},
    )
    db = folder / "electriforge.sqlite3"
    with sqlite3.connect(db) as connection:
        connection.execute("DROP TABLE desktop_register")
        connection.execute("DROP TABLE desktop_management")
    before = hashlib.sha256(db.read_bytes()).hexdigest()
    preview = handle_request({"version": 1, "operation": "inspect_browser", "folder": str(folder)})
    assert preview["mode"] == "read_only"
    projects = preview["projects"]
    assert isinstance(projects, list) and len(projects) == 1
    assert [entry["details"] for entry in projects[0]["activities"]] == ["A", "B"]
    assert hashlib.sha256(db.read_bytes()).hexdigest() == before
    assert not (folder / ".electriforge-project.json").exists()


def test_legacy_visibility_backup_and_browser_conflicts(tmp_path: Path) -> None:
    folder = tmp_path / "project"
    folder.mkdir()
    project = {"title": "Synthetic", "objective": "Initial", "scope": "", "exclusions": ""}
    created = handle_request(
        {"version": 1, "operation": "create", "folder": str(folder), "project": project}
    )
    project_id = str(created["project_id"])
    app = create_app(folder, testing=True)
    client = app.test_client()
    client.get("/")
    with client.session_transaction() as session:
        csrf = session["csrf_token"]
    for details in ("First original", "Conflicting detail"):
        assert (
            client.post(
                f"/projects/{project_id}/activities",
                data={"csrf_token": csrf, "title": "Duplicate", "details": details},
            ).status_code
            == 302
        )
    assert (
        client.post(
            f"/projects/{project_id}/inputs",
            data={
                "csrf_token": csrf,
                "name": "Unknown",
                "value": "",
                "unit": "m",
                "source": "Synthetic",
                "state": "pending",
            },
        ).status_code
        == 302
    )
    snapshot = handle_request({"version": 1, "operation": "open", "folder": str(folder)})
    legacy = snapshot["legacy"]
    assert isinstance(legacy, dict)
    assert [item["details"] for item in legacy["activities"]] == [
        "First original",
        "Conflicting detail",
    ]
    assert legacy["inputs"][0]["value"] is None
    assert snapshot["revision"] == 4
    stale = {
        "version": 1,
        "operation": "synthetic_propose",
        "folder": str(folder),
        "context": "Synthetic",
        "project_id": project_id,
        "revision": 1,
    }
    with pytest.raises(ValueError, match="Project changed"):
        handle_request(stale)
    with pytest.raises(ValueError, match="Project changed"):
        handle_request(
            {
                "version": 1,
                "operation": "save",
                "folder": str(folder),
                "project": project,
                "expected_project_id": project_id,
                "expected_revision": 1,
            }
        )
    rejected = client.post(
        f"/projects/{project_id}/update",
        data={"csrf_token": csrf, "revision": "1", **project, "objective": "Draft <untrusted>"},
        follow_redirects=True,
    )
    assert rejected.status_code == 409
    assert "proyecto cambió" in rejected.text
    assert 'name="objective">Draft &lt;untrusted&gt;</textarea>' in rejected.text
    assert "<dd>Initial</dd>" in rejected.text
    assert "Versión guardada" in rejected.text
    assert (
        handle_request({"version": 1, "operation": "open", "folder": str(folder)})["project"]
        == project
    )
    backup = tmp_path / "backup"
    shutil.copytree(folder, backup)
    restored = handle_request({"version": 1, "operation": "open", "folder": str(backup)})
    assert restored["legacy"] == legacy
    assert restored["project_id"] == project_id
    with sqlite3.connect(folder / "electriforge.sqlite3") as db:
        assert db.execute("SELECT count(*) FROM activities").fetchone()[0] == 2


def test_register_validation_and_preservation_for_older_clients(tmp_path: Path) -> None:
    project = {"title": "Synthetic", "objective": "", "scope": "", "exclusions": ""}
    created = handle_request(
        {"version": 1, "operation": "create", "folder": str(tmp_path), "project": project}
    )
    management: dict[str, list[str]] = {"activities": [], "assumptions": [], "pending": []}
    register = {
        "requirements": [{"status": "open", "description": "Collect requirements"}],
        "decisions": [{"status": "in_progress", "description": "Select method"}],
        "risks": [{"status": "closed", "description": "Missing input"}],
    }
    save = {
        "version": 1,
        "operation": "save",
        "folder": str(tmp_path),
        "project": project,
        "management": management,
        "register": register,
        "expected_revision": created["revision"],
        "expected_project_id": created["project_id"],
    }
    updated = handle_request(save)
    assert updated["register"] == register
    invalid = {
        **save,
        "expected_revision": updated["revision"],
        "register": {**register, "risks": [{"status": "invalid", "description": "x"}]},
    }
    with pytest.raises(ValueError, match="Invalid project register"):
        handle_request(invalid)
    assert (
        handle_request({"version": 1, "operation": "open", "folder": str(tmp_path)})["revision"]
        == updated["revision"]
    )
    legacy_client = {
        key: value for key, value in save.items() if key not in {"register", "management"}
    }
    legacy_client["expected_revision"] = updated["revision"]
    metadata_saved = handle_request(legacy_client)
    assert metadata_saved["register"] == register
    older_desktop = {key: value for key, value in save.items() if key != "register"}
    older_desktop["expected_revision"] = metadata_saved["revision"]
    assert handle_request(older_desktop)["register"] == register
    current = handle_request({"version": 1, "operation": "open", "folder": str(tmp_path)})
    with sqlite3.connect(tmp_path / "electriforge.sqlite3") as db:
        db.execute(
            "CREATE TRIGGER fail_register BEFORE INSERT ON desktop_register BEGIN SELECT RAISE(ABORT, 'simulated register failure'); END"
        )
    failing = {
        **save,
        "expected_revision": current["revision"],
        "project": {**project, "objective": "must roll back"},
    }
    with pytest.raises(sqlite3.IntegrityError, match="simulated register failure"):
        handle_request(failing)
    after = handle_request({"version": 1, "operation": "open", "folder": str(tmp_path)})
    assert after["revision"] == current["revision"]
    assert after["project"] == project
    assert after["register"] == register
