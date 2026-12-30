"""Versioned request handler for the experimental desktop project workflow."""

import sqlite3
from contextlib import closing
from dataclasses import asdict
from pathlib import Path
from typing import Any, cast

from electriforge.adapters.project_folder import (
    create_in_folder,
    open_in_folder,
    recover_interrupted_creation,
)
from electriforge.adapters.pv_project_store import latest_pv_record, save_pv_record
from electriforge.adapters.sqlite_workspace import WorkspaceStore
from electriforge.application.assistant import SyntheticAssistant, request_proposal
from electriforge.application.critical_path import calculate_critical_path
from electriforge.domain.workspace import Project


def inspect_browser_workspace(folder: Path) -> dict[str, object]:
    """Read an explicitly selected historical workspace using SQLite read-only mode."""
    if not folder.is_absolute() or folder.is_symlink():
        raise ValueError("Select an absolute, non-linked workspace folder.")
    root = folder.resolve(strict=True)
    database = root / "electriforge.sqlite3"
    if database.is_symlink() or not database.is_file():
        raise FileNotFoundError("Historical workspace database is missing or linked.")
    with closing(sqlite3.connect(database.as_uri() + "?mode=ro", uri=True)) as db:
        db.row_factory = sqlite3.Row
        db.execute("BEGIN")
        projects = db.execute(
            "SELECT id,title,objective,scope,exclusions,revision FROM projects ORDER BY id LIMIT 26"
        ).fetchall()
        if len(projects) > 25:
            raise ValueError("Historical workspace exceeds the 25-project preview limit.")
        result = []
        for project in projects:
            project_id = project["id"]
            groups = {}
            for name, query in (
                (
                    "activities",
                    "SELECT id,position,title,details FROM activities WHERE project_id=? ORDER BY position,id LIMIT 101",
                ),
                (
                    "inputs",
                    "SELECT id,name,value,unit,source,state FROM inputs WHERE project_id=? ORDER BY rowid LIMIT 101",
                ),
                (
                    "attachments",
                    "SELECT id,filename,size,sha256,created_at FROM attachments WHERE project_id=? ORDER BY created_at,id LIMIT 101",
                ),
            ):
                rows = db.execute(query, (project_id,)).fetchall()
                if len(rows) > 100:
                    raise ValueError("Historical project exceeds the 100-entry preview limit.")
                groups[name] = [dict(row) for row in rows]
            result.append({"project": dict(project), **groups})
    return {"version": 1, "mode": "read_only", "projects": result}


def handle_request(request: Any) -> dict[str, object]:
    if not isinstance(request, dict) or request.get("version") != 1:
        raise ValueError("Unsupported request version.")
    operation = request.get("operation")
    if operation == "synthetic_propose":
        if (
            set(request) != {"version", "operation", "context", "folder", "project_id", "revision"}
            or not isinstance(request["context"], str)
            or not isinstance(request["folder"], str)
        ):
            raise ValueError("Invalid assistant request.")
        assistant_folder = Path(request["folder"])
        project_id, _ = open_in_folder(assistant_folder)
        snapshot = WorkspaceStore(assistant_folder).desktop_snapshot(project_id)
        if (
            request["project_id"] != project_id
            or type(request["revision"]) is not int
            or request["revision"] != snapshot["revision"]
        ):
            raise ValueError("Project changed; reopen and request a new proposal.")
        proposal = request_proposal(SyntheticAssistant(), request["context"])
        return {
            "version": 1,
            "source": "synthetic",
            "proposal": asdict(proposal),
            "project_id": project_id,
            "revision": snapshot["revision"],
        }
    folder = request.get("folder")
    if (
        not isinstance(operation, str)
        or operation
        not in {
            "create",
            "open",
            "save",
            "recover",
            "check_revision",
            "inspect_browser",
            "migrate_activity_ids",
            "critical_path",
            "synthetic_pv_run",
            "synthetic_pv_latest",
        }
        or not isinstance(folder, str)
    ):
        raise ValueError("Invalid operation or folder.")
    path = Path(folder)
    if operation == "inspect_browser":
        return inspect_browser_workspace(path)
    if operation in {"synthetic_pv_run", "synthetic_pv_latest"}:
        project_id, _ = open_in_folder(path)
        revision = request.get("expected_revision")
        if request.get("expected_project_id") != project_id or type(revision) is not int:
            raise ValueError("Project identity and revision are required.")
        database = WorkspaceStore(path).database
        if operation == "synthetic_pv_run":
            record = save_pv_record(database, project_id, revision, request.get("pv_data"))
            return {
                "version": 1,
                "project_id": project_id,
                "revision": revision + 1,
                "record": record,
            }
        record = latest_pv_record(database, project_id, revision)
        return {"version": 1, "project_id": project_id, "revision": revision, "record": record}
    if operation == "critical_path":
        project_id, _ = open_in_folder(path)
        snapshot = WorkspaceStore(path).desktop_snapshot(project_id)
        if (
            request.get("expected_project_id") != project_id
            or type(request.get("expected_revision")) is not int
            or request["expected_revision"] != snapshot["revision"]
        ):
            raise ValueError("Project changed; reopen before calculating.")
        records = snapshot["activity_records"]
        if not isinstance(records, list):
            raise ValueError("Migrate activities to stable IDs before calculating.")
        result = calculate_critical_path(
            [item["id"] for item in records],
            cast(dict[str, Any], snapshot["activity_dependencies"]),
        )
        return {"version": 1, "project_id": project_id, "revision": snapshot["revision"], **result}
    if operation == "migrate_activity_ids":
        project_id, _ = open_in_folder(path)
        if (
            request.get("expected_project_id") != project_id
            or type(request.get("expected_revision")) is not int
        ):
            raise ValueError("Project identity and revision required for migration.")
        WorkspaceStore(path).migrate_activity_ids(project_id, request["expected_revision"])
        return {
            "version": 1,
            "project_id": project_id,
            **WorkspaceStore(path).desktop_snapshot(project_id),
        }
    if operation in {"create", "save"}:
        data = request.get("project")
        names = ("title", "objective", "scope", "exclusions")
        if not isinstance(data, dict) or set(data) != set(names):
            raise ValueError("Project fields are incomplete.")
        if any(not isinstance(data[name], str) for name in names):
            raise ValueError("Project fields must be text.")
        project = Project(*(data[name] for name in names))
        if operation == "create":
            project_id = create_in_folder(path, project)
        else:
            project_id, _ = open_in_folder(path)
            if request.get("expected_project_id") != project_id:
                raise ValueError("Selected project changed; reopen before saving.")
            revision = request.get("expected_revision")
            if type(revision) is not int:
                raise ValueError("Project revision required; reopen before saving.")
            records = request.get("management")
            register = request.get("register")
            wbs = request.get("wbs")
            activity_records = request.get("activity_records")
            wbs_ids = request.get("wbs_ids")
            wbs_dictionary = request.get("wbs_dictionary")
            activity_dependencies = request.get("activity_dependencies")
            if (
                records is None
                and register is None
                and wbs is None
                and activity_records is None
                and wbs_ids is None
                and wbs_dictionary is None
                and activity_dependencies is None
            ):
                if not WorkspaceStore(path).update_project_if_revision(
                    project_id, project, revision
                ):
                    raise ValueError("Project changed; reopen and review before saving.")
            else:
                if (
                    not isinstance(records, dict)
                    or (register is not None and not isinstance(register, dict))
                    or (wbs is not None and not isinstance(wbs, dict))
                    or (activity_records is not None and not isinstance(activity_records, list))
                    or (wbs_ids is not None and not isinstance(wbs_ids, dict))
                    or (wbs_dictionary is not None and not isinstance(wbs_dictionary, list))
                    or (
                        activity_dependencies is not None
                        and not isinstance(activity_dependencies, dict)
                    )
                ):
                    raise ValueError("Invalid management records or register.")
                WorkspaceStore(path).save_desktop_snapshot(
                    project_id,
                    project,
                    cast(dict[str, list[str]], records),
                    revision,
                    cast(dict[str, list[dict[str, str]]] | None, register),
                    cast(dict[str, object] | None, wbs),
                    cast(list[dict[str, str]] | None, activity_records),
                    cast(dict[str, object] | None, wbs_ids),
                    cast(list[dict[str, str]] | None, wbs_dictionary),
                    cast(dict[str, object] | None, activity_dependencies),
                )
    elif operation == "recover":
        project_id, project = recover_interrupted_creation(path)
    else:
        project_id, project = open_in_folder(path)
    snapshot = WorkspaceStore(path).desktop_snapshot(project_id)
    return {"version": 1, "project_id": project_id, **snapshot}
