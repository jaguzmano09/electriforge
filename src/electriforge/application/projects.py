"""Presentation-independent project operations for the existing workspace store."""

from datetime import UTC, datetime
from typing import Protocol
from uuid import uuid4

from electriforge.domain.workspace import Project


class ProjectRepository(Protocol):
    def create_project(self, project_id: str, project: Project, timestamp: str) -> None: ...


class ProjectService:
    def __init__(self, repository: ProjectRepository) -> None:
        self.repository = repository

    def create(self, project: Project) -> str:
        project.validate()
        project_id = uuid4().hex
        self.repository.create_project(project_id, project, datetime.now(UTC).isoformat())
        return project_id
