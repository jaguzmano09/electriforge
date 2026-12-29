"""SQLite persistence and project-scoped local artifact storage."""

import hashlib
import json
import sqlite3
from pathlib import Path
from uuid import uuid4

from electriforge.domain.wbs import validate_wbs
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

    def update_project_if_revision(self, project_id: str, project: Project, revision: int) -> bool:
        project.validate()
        if type(revision) is not int or revision < 1:
            raise ValueError("Invalid project revision.")
        with self.connect() as db:
            changed = db.execute(
                "UPDATE projects SET title=?,objective=?,scope=?,exclusions=?,revision=revision+1,"
                "updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now') WHERE id=? AND revision=?",
                (
                    project.title,
                    project.objective,
                    project.scope,
                    project.exclusions,
                    project_id,
                    revision,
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
                CREATE TABLE IF NOT EXISTS desktop_management (
                    project_id TEXT NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
                    kind TEXT NOT NULL CHECK(kind IN ('activities','assumptions','pending')),
                    position INTEGER NOT NULL, content TEXT NOT NULL,
                    PRIMARY KEY(project_id, kind, position)
                );
                CREATE TABLE IF NOT EXISTS desktop_register (
                    project_id TEXT NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
                    kind TEXT NOT NULL CHECK(kind IN ('requirements','decisions','risks')),
                    position INTEGER NOT NULL, status TEXT NOT NULL CHECK(status IN ('open','in_progress','closed')),
                    description TEXT NOT NULL, PRIMARY KEY(project_id, kind, position)
                );
                CREATE TABLE IF NOT EXISTS desktop_wbs (
                    project_id TEXT PRIMARY KEY REFERENCES projects(id) ON DELETE CASCADE,
                    document TEXT NOT NULL
                );
                """
            )

    def desktop_snapshot(self, project_id: str) -> dict[str, object]:
        with self.connect() as db:
            db.execute("BEGIN")
            row = db.execute(
                "SELECT title,objective,scope,exclusions,revision FROM projects WHERE id=?",
                (project_id,),
            ).fetchone()
            if row is None:
                raise LookupError("Project not found.")
            items = db.execute(
                "SELECT kind,content FROM desktop_management WHERE project_id=? ORDER BY kind,position",
                (project_id,),
            ).fetchall()
            registers = db.execute(
                "SELECT kind,status,description FROM desktop_register WHERE project_id=? ORDER BY kind,position",
                (project_id,),
            ).fetchall()
            activities = db.execute(
                "SELECT id,position,title,details FROM activities WHERE project_id=? ORDER BY position,id",
                (project_id,),
            ).fetchall()
            inputs = db.execute(
                "SELECT id,name,value,unit,source,state FROM inputs WHERE project_id=? ORDER BY rowid",
                (project_id,),
            ).fetchall()
            attachments = db.execute(
                "SELECT id,filename,size,sha256,created_at FROM attachments WHERE project_id=? ORDER BY created_at,id",
                (project_id,),
            ).fetchall()
            wbs_row = db.execute(
                "SELECT document FROM desktop_wbs WHERE project_id=?", (project_id,)
            ).fetchone()
        management: dict[str, list[str]] = {"activities": [], "assumptions": [], "pending": []}
        for item in items:
            management[item["kind"]].append(item["content"])
        register: dict[str, list[dict[str, str]]] = {
            "requirements": [],
            "decisions": [],
            "risks": [],
        }
        for item in registers:
            register[item["kind"]].append(
                {"status": item["status"], "description": item["description"]}
            )
        return {
            "project": {key: row[key] for key in ("title", "objective", "scope", "exclusions")},
            "revision": row["revision"],
            "management": management,
            "register": register,
            "wbs": json.loads(wbs_row["document"]) if wbs_row else {"packages": [], "links": []},
            "legacy": {
                "activities": [dict(item) for item in activities],
                "inputs": [dict(item) for item in inputs],
                "attachments": [dict(item) for item in attachments],
            },
        }

    def save_desktop_snapshot(
        self,
        project_id: str,
        project: Project,
        management: dict[str, list[str]],
        revision: int,
        register: dict[str, list[dict[str, str]]] | None = None,
        wbs: dict[str, object] | None = None,
    ) -> None:
        project.validate()
        if type(revision) is not int or revision < 1:
            raise ValueError("Invalid project revision.")
        if not isinstance(management, dict) or set(management) != {
            "activities",
            "assumptions",
            "pending",
        }:
            raise ValueError("Invalid management records.")
        for entries in management.values():
            if (
                not isinstance(entries, list)
                or len(entries) > 100
                or any(
                    not isinstance(item, str)
                    or not item.strip()
                    or len(item) > 500
                    or "\n" in item
                    or "\r" in item
                    for item in entries
                )
            ):
                raise ValueError(
                    "Each management record must contain 1–500 characters; maximum 100 per category."
                )
        if register is not None:
            if not isinstance(register, dict) or set(register) != {
                "requirements",
                "decisions",
                "risks",
            }:
                raise ValueError("Invalid project register.")
            for register_entries in register.values():
                if not isinstance(register_entries, list) or len(register_entries) > 100:
                    raise ValueError("Invalid project register entries.")
                for item in register_entries:
                    if (
                        not isinstance(item, dict)
                        or set(item) != {"status", "description"}
                        or item["status"] not in ("open", "in_progress", "closed")
                        or not isinstance(item["description"], str)
                        or not item["description"].strip()
                        or len(item["description"]) > 500
                        or "\n" in item["description"]
                        or "\r" in item["description"]
                    ):
                        raise ValueError(
                            "Invalid project register entry; use a valid status and description."
                        )
        if wbs is not None:
            validate_wbs(wbs, management["activities"])
        with self.connect() as db:
            if wbs is None:
                existing = db.execute(
                    "SELECT document FROM desktop_wbs WHERE project_id=?", (project_id,)
                ).fetchone()
                if existing:
                    validate_wbs(json.loads(existing["document"]), management["activities"])
            changed = db.execute(
                "UPDATE projects SET title=?,objective=?,scope=?,exclusions=?,revision=revision+1,"
                "updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now') WHERE id=? AND revision=?",
                (
                    project.title,
                    project.objective,
                    project.scope,
                    project.exclusions,
                    project_id,
                    revision,
                ),
            ).rowcount
            if changed != 1:
                raise ValueError("Project changed; reopen and review before saving.")
            db.execute("DELETE FROM desktop_management WHERE project_id=?", (project_id,))
            for kind, entries in management.items():
                db.executemany(
                    "INSERT INTO desktop_management(project_id,kind,position,content) VALUES(?,?,?,?)",
                    ((project_id, kind, index, item) for index, item in enumerate(entries)),
                )
            if register is not None:
                db.execute("DELETE FROM desktop_register WHERE project_id=?", (project_id,))
                for kind, register_entries in register.items():
                    db.executemany(
                        "INSERT INTO desktop_register(project_id,kind,position,status,description) VALUES(?,?,?,?,?)",
                        (
                            (project_id, kind, index, item["status"], item["description"])
                            for index, item in enumerate(register_entries)
                        ),
                    )
            if wbs is not None:
                db.execute(
                    "INSERT INTO desktop_wbs(project_id,document) VALUES(?,?) ON CONFLICT(project_id) DO UPDATE SET document=excluded.document",
                    (project_id, json.dumps(wbs)),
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
