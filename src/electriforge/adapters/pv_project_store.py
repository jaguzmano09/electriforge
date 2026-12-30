"""Project-scoped persistence for experimental synthetic PV balances."""

import json
import sqlite3
from pathlib import Path
from typing import Any

from electriforge.application.pv_project import build_record


def save_pv_record(database: Path, project_id: str, revision: int, data: Any) -> dict[str, object]:
    if type(revision) is not int or revision < 1:
        raise ValueError("Project identity and revision are required.")
    record = build_record(data, project_id, revision)
    with sqlite3.connect(database, timeout=10) as db:
        db.execute("PRAGMA foreign_keys = ON")
        db.execute("BEGIN IMMEDIATE")
        current = db.execute("SELECT revision FROM projects WHERE id=?", (project_id,)).fetchone()
        if current is None or current[0] != revision:
            raise ValueError("Project changed; reopen before saving the balance.")
        db.execute(
            "CREATE TABLE IF NOT EXISTS synthetic_pv_balance ("
            "record_id TEXT PRIMARY KEY, project_id TEXT NOT NULL "
            "REFERENCES projects(id) ON DELETE CASCADE, document TEXT NOT NULL)"
        )
        count = db.execute(
            "SELECT COUNT(*) FROM synthetic_pv_balance WHERE project_id=?", (project_id,)
        ).fetchone()[0]
        if count >= 100:
            raise ValueError("Synthetic PV balance record limit reached.")
        db.execute(
            "INSERT INTO synthetic_pv_balance(record_id, project_id, document) VALUES(?,?,?)",
            (record["record_id"], project_id, json.dumps(record, ensure_ascii=True)),
        )
        changed = db.execute(
            "UPDATE projects SET revision=revision+1, "
            "updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now') WHERE id=? AND revision=?",
            (project_id, revision),
        ).rowcount
        if changed != 1:
            raise ValueError("Project changed; the balance was not saved.")
    return record


def latest_pv_record(database: Path, project_id: str, revision: int) -> dict[str, object] | None:
    if type(revision) is not int or revision < 1:
        raise ValueError("Project identity and revision are required.")
    with sqlite3.connect(database, timeout=10) as db:
        db.execute("BEGIN")
        current = db.execute("SELECT revision FROM projects WHERE id=?", (project_id,)).fetchone()
        if current is None or current[0] != revision:
            raise ValueError("Project changed; reopen before reviewing the balance.")
        table = db.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='synthetic_pv_balance'"
        ).fetchone()
        if table is None:
            return None
        row = db.execute(
            "SELECT document FROM synthetic_pv_balance WHERE project_id=? ORDER BY rowid DESC LIMIT 1",
            (project_id,),
        ).fetchone()
        if row is None:
            return None
        result: dict[str, object] = json.loads(row[0])
        return result
