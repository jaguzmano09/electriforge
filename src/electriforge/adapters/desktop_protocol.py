"""Versioned request handler for the experimental desktop project workflow."""

from dataclasses import asdict
from pathlib import Path
from typing import Any

from electriforge.adapters.project_folder import (
    create_in_folder,
    open_in_folder,
    recover_interrupted_creation,
    save_in_folder,
)
from electriforge.application.assistant import SyntheticAssistant, request_proposal
from electriforge.domain.workspace import Project


def handle_request(request: Any) -> dict[str, object]:
    if not isinstance(request, dict) or request.get("version") != 1:
        raise ValueError("Unsupported request version.")
    operation = request.get("operation")
    if operation == "synthetic_propose":
        if set(request) != {"version", "operation", "context"} or not isinstance(
            request["context"], str
        ):
            raise ValueError("Invalid assistant request.")
        proposal = request_proposal(SyntheticAssistant(), request["context"])
        return {"version": 1, "source": "synthetic", "proposal": asdict(proposal)}
    folder = request.get("folder")
    if (
        not isinstance(operation, str)
        or operation not in {"create", "open", "save", "recover"}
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
            save_in_folder(path, project)
            project_id, project = open_in_folder(path)
    elif operation == "recover":
        project_id, project = recover_interrupted_creation(path)
    else:
        project_id, project = open_in_folder(path)
    return {"version": 1, "project_id": project_id, "project": asdict(project)}
