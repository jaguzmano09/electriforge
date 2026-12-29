"""Experimental project-folder use cases; not a filesystem security boundary."""

import json
import os
import sqlite3
from pathlib import Path

from electriforge.adapters.sqlite_workspace import WorkspaceStore
from electriforge.application.projects import ProjectService
from electriforge.domain.workspace import Project

MARKER = ".electriforge-project.json"


class InterruptedProjectCreation(OSError):
    """Creation stopped after reserving the project folder."""


def _folder(folder: Path) -> Path:
    if not folder.is_absolute():
        raise ValueError("Project folder must be an absolute path.")
    if folder.is_symlink():
        raise ValueError("Symbolic link project folders are not supported.")
    resolved = folder.resolve(strict=True)
    if not resolved.is_dir():
        raise NotADirectoryError(str(folder))
    return resolved


def create_in_folder(folder: Path, project: Project) -> str:
    project.validate()
    root = _folder(folder)
    marker = root / MARKER
    if marker.exists() or marker.is_symlink() or (root / "electriforge.sqlite3").exists():
        raise FileExistsError("This folder already contains project metadata.")
    # Exclusive creation reserves the folder; an interrupted creation is intentionally visible.
    with marker.open("x", encoding="utf-8") as stream:
        stream.write('{"version":1,"state":"creating"}')
    try:
        service = ProjectService(WorkspaceStore(root))
        project_id = service.create(project)
        temporary = root / (MARKER + ".tmp")
        with temporary.open("x", encoding="utf-8") as stream:
            json.dump({"version": 1, "project_id": project_id}, stream)
        os.replace(temporary, marker)
    except (OSError, sqlite3.Error) as error:
        raise InterruptedProjectCreation(
            "Project creation was interrupted. Preserve the folder; try Recover only when "
            "the temporary marker is complete, otherwise seek review."
        ) from error
    return project_id


def open_in_folder(folder: Path) -> tuple[str, Project]:
    root = _folder(folder)
    marker = root / MARKER
    if marker.is_symlink() or not marker.is_file():
        raise FileNotFoundError("Project marker is missing or invalid.")
    document = json.loads(marker.read_text(encoding="utf-8"))
    if not isinstance(document, dict) or document.get("version") != 1:
        raise ValueError("Unsupported project marker.")
    if document.get("state") == "creating":
        raise ValueError(
            "Project creation was interrupted. Preserve the folder; try Recover or seek review."
        )
    project_id = document.get("project_id")
    if (
        not isinstance(project_id, str)
        or len(project_id) != 32
        or any(c not in "0123456789abcdef" for c in project_id)
    ):
        raise ValueError("Invalid project identity.")
    database = root / "electriforge.sqlite3"
    if database.is_symlink() or not database.is_file():
        raise FileNotFoundError("Project database is missing or invalid.")
    return project_id, ProjectService(WorkspaceStore(root)).open(project_id)


def save_in_folder(folder: Path, project: Project, expected_revision: int) -> None:
    project_id, _ = open_in_folder(folder)
    if not WorkspaceStore(_folder(folder)).update_project_if_revision(
        project_id, project, expected_revision
    ):
        raise ValueError("Project changed; reopen and review before saving.")


def recover_interrupted_creation(folder: Path) -> tuple[str, Project]:
    """Finalize a fully written pending marker; never delete ambiguous data."""
    root = _folder(folder)
    marker = root / MARKER
    temporary = root / (MARKER + ".tmp")
    if marker.is_symlink() or temporary.is_symlink():
        raise ValueError("Linked markers are not supported.")
    if not marker.is_file() or not temporary.is_file():
        raise FileNotFoundError("Recovery requires both markers; preserve the folder for review.")
    if json.loads(marker.read_text(encoding="utf-8")) != {"version": 1, "state": "creating"}:
        raise ValueError("Project is not in a recoverable creation state.")
    pending = json.loads(temporary.read_text(encoding="utf-8"))
    project_id = pending.get("project_id") if isinstance(pending, dict) else None
    if (
        not isinstance(pending, dict)
        or set(pending) != {"version", "project_id"}
        or pending.get("version") != 1
        or not isinstance(project_id, str)
        or len(project_id) != 32
        or any(c not in "0123456789abcdef" for c in project_id)
    ):
        raise ValueError("Pending project marker is invalid.")
    database = root / "electriforge.sqlite3"
    if database.is_symlink() or not database.is_file():
        raise FileNotFoundError("Project database is missing or invalid.")
    project = ProjectService(WorkspaceStore(root)).open(project_id)
    os.replace(temporary, marker)
    return project_id, project
