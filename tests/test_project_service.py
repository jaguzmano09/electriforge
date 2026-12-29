"""Verify project creation without presentation dependencies."""

import pytest

from electriforge.adapters.sqlite_workspace import WorkspaceStore
from electriforge.application.projects import ProjectService
from electriforge.domain.workspace import Project


def test_creation_validates_before_persisting() -> None:
    class Repository:
        def __init__(self) -> None:
            self.records: list[tuple[str, Project, str]] = []

        def create_project(self, project_id: str, project: Project, timestamp: str) -> None:
            self.records.append((project_id, project, timestamp))

        def get_project(self, project_id: str) -> Project | None:
            return next((item[1] for item in self.records if item[0] == project_id), None)

        def update_project_if_revision(
            self, project_id: str, project: Project, revision: int
        ) -> bool:
            return False

    repository = Repository()
    service = ProjectService(repository)
    with pytest.raises(ValueError):
        service.create(Project("", "Objective", "Scope", ""))
    assert not repository.records
    project = Project("Synthetic", "Objective", "Scope", "")
    project_id = service.create(project)
    assert repository.records[0][0] == project_id
    assert repository.records[0][1] == project


def test_persistence_isolation_and_failed_validation(tmp_path: object) -> None:
    from pathlib import Path

    assert isinstance(tmp_path, Path)
    first_root = tmp_path / "first"
    first = ProjectService(WorkspaceStore(first_root))
    project_id = first.create(Project("Synthetic", "Initial", "Scope", ""))
    first.save(project_id, Project("Synthetic", "Updated", "New scope", ""), 1)
    with pytest.raises(ValueError):
        first.save(project_id, Project("", "Invalid", "", ""), 2)
    reopened = ProjectService(WorkspaceStore(first_root))
    assert reopened.open(project_id).objective == "Updated"
    second = ProjectService(WorkspaceStore(tmp_path / "second"))
    with pytest.raises(LookupError):
        second.open(project_id)
    with pytest.raises(LookupError):
        second.save(project_id, Project("Other", "", "", ""), 1)
    with pytest.raises(ValueError, match="Project changed"):
        first.save(project_id, Project("Synthetic", "Stale", "", ""), 1)
