"""SQLite persistence and project-scoped local artifact storage."""

import hashlib
import sqlite3
from pathlib import Path
from uuid import uuid4

from electriforge.domain.workspace import Project


class WorkspaceStore:
    def __init__(self, root: Path) -> None:
        self.root = root.resolve()
        self.root.mkdir(parents=True, exist_ok=True)
        self.files_root = self.root / "projects"
        self.files_root.mkdir(exist_ok=True)
        self.database = self.root / "electriforge.sqlite3"
        self._initialize()

    def connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.database, timeout=10)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    def create_project(self, project_id: str, project: Project, timestamp: str) -> None:
        with self.connect() as db:
            db.execute(
                "INSERT INTO projects(id,title,objective,scope,exclusions,created_at,updated_at) VALUES(?,?,?,?,?,?,?)",
                (
                    project_id,
                    project.title,
                    project.objective,
                    project.scope,
                    project.exclusions,
                    timestamp,
                    timestamp,
                ),
            )

    def get_project(self, project_id: str) -> Project | None:
        with self.connect() as db:
            row = db.execute(
                "SELECT title, objective, scope, exclusions FROM projects WHERE id = ?",
                (project_id,),
            ).fetchone()
        if row is None:
            return None
        return Project(row["title"], row["objective"], row["scope"], row["exclusions"])

    def update_project(self, project_id: str, project: Project, timestamp: str) -> bool:
        with self.connect() as db:
            changed = db.execute(
                "UPDATE projects SET title=?, objective=?, scope=?, exclusions=?, updated_at=?, "
                "revision=revision+1 WHERE id=?",
                (
                    project.title,
                    project.objective,
                    project.scope,
                    project.exclusions,
                    timestamp,
                    project_id,
                ),
            ).rowcount
        return changed == 1

    def _initialize(self) -> None:
        with self.connect() as db:
            db.executescript(
                """
                CREATE TABLE IF NOT EXISTS projects (
                    id TEXT PRIMARY KEY, title TEXT NOT NULL, objective TEXT NOT NULL,
                    scope TEXT NOT NULL, exclusions TEXT NOT NULL, created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL, revision INTEGER NOT NULL DEFAULT 1
                );
                CREATE TABLE IF NOT EXISTS activities (
                    id TEXT PRIMARY KEY, project_id TEXT NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
                    position INTEGER NOT NULL, title TEXT NOT NULL, details TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS inputs (
                    id TEXT PRIMARY KEY, project_id TEXT NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
                    name TEXT NOT NULL, value TEXT, unit TEXT, source TEXT NOT NULL,
                    state TEXT NOT NULL CHECK(state IN ('confirmed','assumed','pending')),
                    CHECK((state = 'pending' AND value IS NULL) OR
                          (state IN ('confirmed','assumed') AND value IS NOT NULL))
                );
                CREATE TABLE IF NOT EXISTS attachments (
                    id TEXT PRIMARY KEY, project_id TEXT NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
                    filename TEXT NOT NULL, storage_name TEXT NOT NULL, size INTEGER NOT NULL,
                    sha256 TEXT NOT NULL, created_at TEXT NOT NULL
                );
                """
            )

    def project_dir(self, project_id: str) -> Path:
        return self.files_root / project_id

    def save_attachment(self, project_id: str, filename: str, data: bytes) -> dict[str, object]:
        folder = self.project_dir(project_id)
        folder.mkdir(parents=True, exist_ok=True)
        attachment_id = uuid4().hex
        storage_name = f"{attachment_id}.blob"
        digest = hashlib.sha256(data).hexdigest()
        path = folder / storage_name
        path.write_bytes(data)
        return {
            "id": attachment_id,
            "filename": Path(filename.replace("\\", "/").rsplit("/", 1)[-1]).name[:200]
            or "attachment",
            "storage_name": storage_name,
            "size": len(data),
            "sha256": digest,
        }
