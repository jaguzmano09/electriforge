"""Presentation-independent project operations for the existing workspace store."""

from datetime import UTC, datetime
from typing import Protocol
from uuid import uuid4

from electriforge.domain.workspace import Project


class ProjectRepository(Protocol):
    def create_project(self, project_id: str, project: Project, timestamp: str) -> None: ...

    def get_project(self, project_id: str) -> Project | None: ...

    def update_project_if_revision(
        self, project_id: str, project: Project, revision: int
    ) -> bool: ...


class ProjectService:
    def __init__(self, repository: ProjectRepository) -> None:
        self.repository = repository

    def create(self, project: Project) -> str:
        project.validate()
        project_id = uuid4().hex
        self.repository.create_project(project_id, project, datetime.now(UTC).isoformat())
        return project_id

    def open(self, project_id: str) -> Project:
        project = self.repository.get_project(project_id)
        if project is None:
            raise LookupError("Project not found.")
        return project

    def save(self, project_id: str, project: Project, revision: int) -> None:
        project.validate()
        if not self.repository.update_project_if_revision(project_id, project, revision):
            if self.repository.get_project(project_id) is None:
                raise LookupError("Project not found.")
            raise ValueError("Project changed; reopen and review before saving.")
