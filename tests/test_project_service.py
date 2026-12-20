"""Verify project creation without presentation dependencies."""

import pytest

from electriforge.application.projects import ProjectService
from electriforge.domain.workspace import Project


def test_creation_validates_before_persisting() -> None:
    class Repository:
        def __init__(self) -> None:
            self.records: list[tuple[str, Project, str]] = []

        def create_project(self, project_id: str, project: Project, timestamp: str) -> None:
            self.records.append((project_id, project, timestamp))

    repository = Repository()
    service = ProjectService(repository)
    with pytest.raises(ValueError):
        service.create(Project("", "Objective", "Scope", ""))
    assert not repository.records
    project = Project("Synthetic", "Objective", "Scope", "")
    project_id = service.create(project)
    assert repository.records[0][0] == project_id
    assert repository.records[0][1] == project
