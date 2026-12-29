"""Closed-project synthetic backup: verified archives and non-overwriting restore."""

import argparse
import hashlib
import json
import os
import sqlite3
import tempfile
import zipfile
from contextlib import closing
from pathlib import Path, PurePosixPath

MANIFEST = "electriforge-backup-manifest.json"
LIMIT = 100 * 1024 * 1024


def _integrity(path: Path) -> None:
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
        if db.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            raise ValueError("Database integrity check failed.")
        marker = json.loads(
            (path.parent / ".electriforge-project.json").read_text(encoding="utf-8")
        )
        identity = (
            marker.get("project_id")
            if isinstance(marker, dict) and marker.get("version") == 1
            else None
        )
        if (
            not isinstance(identity, str)
            or len(identity) != 32
            or any(c not in "0123456789abcdef" for c in identity)
            or db.execute("SELECT 1 FROM projects WHERE id=?", (identity,)).fetchone() is None
        ):
            raise ValueError("Project marker and database identity do not match.")
        for project_id, storage_name, size, expected in db.execute(
            "SELECT project_id,storage_name,size,sha256 FROM attachments"
        ):
            if (
                not isinstance(project_id, str)
                or len(project_id) != 32
                or any(c not in "0123456789abcdef" for c in project_id)
                or not isinstance(storage_name, str)
                or Path(storage_name).name != storage_name
                or type(size) is not int
                or size < 0
                or size > LIMIT
            ):
                raise ValueError("Invalid attachment metadata.")
            artifact = path.parent / "projects" / project_id / storage_name
            if artifact.is_symlink() or not artifact.is_file() or artifact.stat().st_size != size:
                raise ValueError("Referenced attachment missing or invalid.")
            if hashlib.sha256(artifact.read_bytes()).hexdigest() != expected:
                raise ValueError("Referenced attachment checksum mismatch.")


def backup(source: Path, destination: Path) -> None:
    if os.name != "nt":
        raise OSError("Backup is currently supported only on Windows.")
    source = source.resolve(strict=True)
    destination = destination.absolute()
    if not source.is_dir() or not (source / ".electriforge-project.json").is_file():
        raise ValueError("Project folder and marker required.")
    if destination.exists() or destination.resolve().is_relative_to(source):
        raise ValueError("Backup destination must be new and outside the project.")
    for suffix in ("-wal", "-journal", "-shm"):
        if (source / ("electriforge.sqlite3" + suffix)).exists():
            raise ValueError("Close all project writers and resolve SQLite journal files first.")
    database = source / "electriforge.sqlite3"
    _integrity(database)
    files: dict[str, str] = {}
    for root, dirs, names in os.walk(source, followlinks=False):
        for name in dirs + names:
            if (Path(root) / name).is_symlink() or (Path(root) / name).is_junction():
                raise ValueError("Linked paths are not supported.")
        for name in names:
            file = Path(root) / name
            relative = file.relative_to(source).as_posix()
            if relative == MANIFEST or file.stat().st_size > LIMIT:
                raise ValueError("Unsupported file in project.")
            files[relative] = hashlib.sha256(file.read_bytes()).hexdigest()
    fd, staging = tempfile.mkstemp(
        prefix=".electriforge-backup-", suffix=".partial", dir=destination.parent
    )
    os.close(fd)
    with zipfile.ZipFile(staging, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name in files:
            archive.write(source / name, name)
        archive.writestr(MANIFEST, json.dumps({"version": 1, "files": files}, sort_keys=True))
    _verify(Path(staging))
    os.rename(staging, destination)


def _verify(archive_path: Path) -> dict[str, str]:
    with zipfile.ZipFile(archive_path) as archive:
        names = archive.namelist()
        if len(names) > 10000 or len(names) != len(set(names)) or MANIFEST not in names:
            raise ValueError("Incomplete or duplicate archive entries.")
        if archive.getinfo(MANIFEST).file_size > 1024 * 1024:
            raise ValueError("Backup manifest exceeds size limit.")
        manifest = json.loads(archive.read(MANIFEST))
        files = (
            manifest.get("files")
            if isinstance(manifest, dict) and manifest.get("version") == 1
            else None
        )
        if not isinstance(files, dict) or set(names) != set(files) | {MANIFEST}:
            raise ValueError("Invalid backup manifest.")
        total = 0
        for name, expected in files.items():
            path = PurePosixPath(name)
            if path.is_absolute() or ".." in path.parts or "\\" in name or ":" in name:
                raise ValueError("Unsafe archive path.")
            info = archive.getinfo(name)
            total += info.file_size
            if (
                info.file_size > LIMIT
                or total > LIMIT
                or hashlib.sha256(archive.read(name)).hexdigest() != expected
            ):
                raise ValueError("Backup content verification failed.")
        if "electriforge.sqlite3" not in files or ".electriforge-project.json" not in files:
            raise ValueError("Backup lacks project metadata.")
        return files


def restore(archive_path: Path, destination: Path) -> None:
    if os.name != "nt":
        raise OSError("Restore is currently supported only on Windows.")
    destination = destination.absolute()
    if destination.exists():
        raise FileExistsError("Restore destination already exists.")
    files = _verify(archive_path)
    staging = Path(tempfile.mkdtemp(prefix=".electriforge-restore-", dir=destination.parent))
    with zipfile.ZipFile(archive_path) as archive:
        for name in files:
            target = staging.joinpath(*PurePosixPath(name).parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(archive.read(name))
    _integrity(staging / "electriforge.sqlite3")
    os.rename(staging, destination)


def main() -> None:
    parser = argparse.ArgumentParser(description="Backup or restore a closed synthetic project.")
    parser.add_argument("operation", choices=("backup", "restore"))
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    (backup if args.operation == "backup" else restore)(args.source, args.destination)


if __name__ == "__main__":
    main()
