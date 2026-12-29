"""Synthetic backup, restore and failed-copy behavior."""

import json
import sqlite3
import zipfile
from pathlib import Path
from unittest.mock import patch

import pytest

from electriforge.adapters.project_backup import backup, restore
from electriforge.adapters.project_folder import create_in_folder, open_in_folder
from electriforge.adapters.sqlite_workspace import WorkspaceStore
from electriforge.domain.workspace import Project


def test_backup_restore_and_existing_destination(tmp_path: Path) -> None:
    source = tmp_path / "source"
    source.mkdir()
    identity = create_in_folder(source, Project("Synthetic", "Objective", "", ""))
    artifact = source / "projects" / identity / "sample.bin"
    artifact.parent.mkdir(parents=True)
    artifact.write_bytes(b"synthetic artifact")
    store = WorkspaceStore(source)
    metadata = store.save_attachment(identity, "synthetic.txt", b"synthetic attachment")
    with store.connect() as db:
        db.execute(
            "INSERT INTO attachments(id,project_id,filename,storage_name,size,sha256,created_at) VALUES(?,?,?,?,?,?,?)",
            (
                metadata["id"],
                identity,
                metadata["filename"],
                metadata["storage_name"],
                metadata["size"],
                metadata["sha256"],
                "synthetic",
            ),
        )
    archive = tmp_path / "backup.zip"
    backup(source, archive)
    target = tmp_path / "restored"
    restore(archive, target)
    assert open_in_folder(target)[0] == identity
    assert (target / artifact.relative_to(source)).read_bytes() == b"synthetic artifact"
    assert (
        target / "projects" / identity / str(metadata["storage_name"])
    ).read_bytes() == b"synthetic attachment"
    with pytest.raises(FileExistsError):
        restore(archive, target)
    with pytest.raises(ValueError):
        backup(source, archive)
    (source / "projects" / identity / str(metadata["storage_name"])).unlink()
    with pytest.raises(ValueError, match="attachment missing"):
        backup(source, tmp_path / "missing.zip")


def test_corrupt_archive_and_failed_copy_are_not_published(tmp_path: Path) -> None:
    source = tmp_path / "source"
    source.mkdir()
    create_in_folder(source, Project("Synthetic", "", "", ""))
    archive = tmp_path / "broken.zip"
    with zipfile.ZipFile(archive, "w") as output:
        output.writestr("fake.txt", "bad")
    with pytest.raises(ValueError):
        restore(archive, tmp_path / "target")
    assert not (tmp_path / "target").exists()
    destination = tmp_path / "failed.zip"
    with patch("zipfile.ZipFile.write", side_effect=OSError("synthetic failure")):
        with pytest.raises(OSError):
            backup(source, destination)
    assert not destination.exists()


def test_modified_archive_and_invalid_database_are_rejected(tmp_path: Path) -> None:
    archive = tmp_path / "tampered.zip"
    with zipfile.ZipFile(archive, "w") as output:
        output.writestr("electriforge.sqlite3", b"fake")
        output.writestr(".electriforge-project.json", "{}")
        output.writestr(
            "electriforge-backup-manifest.json",
            json.dumps(
                {
                    "version": 1,
                    "files": {
                        "electriforge.sqlite3": "wrong",
                        ".electriforge-project.json": "wrong",
                    },
                }
            ),
        )
    with pytest.raises(ValueError, match="verification failed"):
        restore(archive, tmp_path / "restored")
    source = tmp_path / "source"
    source.mkdir()
    (source / ".electriforge-project.json").write_text("{}")
    (source / "electriforge.sqlite3").write_bytes(b"invalid database")
    with pytest.raises(sqlite3.DatabaseError, match="database"):
        backup(source, tmp_path / "invalid.zip")
    assert not (tmp_path / "invalid.zip").exists()
