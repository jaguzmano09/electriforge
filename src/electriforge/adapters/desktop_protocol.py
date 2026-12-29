"""Versioned request handler for the experimental desktop project workflow."""

from dataclasses import asdict
from pathlib import Path
from typing import Any, cast

from electriforge.adapters.project_folder import (
    create_in_folder,
    open_in_folder,
    recover_interrupted_creation,
    save_in_folder,
)
from electriforge.adapters.sqlite_workspace import WorkspaceStore
from electriforge.application.assistant import SyntheticAssistant, request_proposal
from electriforge.domain.workspace import Project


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
        or operation not in {"create", "open", "save", "recover", "check_revision"}
        or not isinstance(folder, str)
    ):
        raise ValueError("Invalid operation or folder.")
    path = Path(folder)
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
            if "expected_revision" in request or "management" in request:
                if request.get("expected_project_id") != project_id:
                    raise ValueError("Selected project changed; reopen before saving.")
                records = request.get("management")
                revision = request.get("expected_revision")
                if not isinstance(records, dict) or type(revision) is not int:
                    raise ValueError("Invalid management records or revision.")
                WorkspaceStore(path).save_desktop_snapshot(
                    project_id, project, cast(dict[str, list[str]], records), revision
                )
            else:
                save_in_folder(path, project)
    elif operation == "recover":
        project_id, project = recover_interrupted_creation(path)
    else:
        project_id, project = open_in_folder(path)
    snapshot = WorkspaceStore(path).desktop_snapshot(project_id)
    return {"version": 1, "project_id": project_id, **snapshot}
