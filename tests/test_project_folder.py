"""Synthetic project folder persistence and failure checks."""

from pathlib import Path
from unittest.mock import patch

import pytest

from electriforge.adapters.project_folder import (
    InterruptedProjectCreation,
    create_in_folder,
    open_in_folder,
    recover_interrupted_creation,
    save_in_folder,
)
from electriforge.adapters.sqlite_workspace import WorkspaceStore
from electriforge.domain.workspace import Project


def test_folder_reopen_and_isolation(tmp_path: Path) -> None:
    first, second = tmp_path / "one", tmp_path / "two"
    first.mkdir()
    second.mkdir()
    a = create_in_folder(first, Project("One", "Initial", "Scope", ""))
    b = create_in_folder(second, Project("Two", "Other", "Scope", ""))
    assert a != b
    revision = WorkspaceStore(first).desktop_snapshot(a)["revision"]
    assert isinstance(revision, int)
    save_in_folder(first, Project("One", "Updated", "New scope", "Excluded"), revision)
    assert open_in_folder(first)[1].objective == "Updated"
    assert open_in_folder(second)[1].objective == "Other"
    with pytest.raises(FileExistsError):
        create_in_folder(first, Project("Third", "", "", ""))


def test_invalid_and_failed_write(tmp_path: Path) -> None:
    with pytest.raises(ValueError):
        open_in_folder(Path("relative"))
    with pytest.raises(FileNotFoundError):
        open_in_folder(tmp_path / "missing")
    with pytest.raises(FileNotFoundError):
        open_in_folder(tmp_path)
    with patch("electriforge.adapters.project_folder.os.replace", side_effect=OSError("simulated")):
        with pytest.raises(InterruptedProjectCreation, match="Preserve the folder") as failure:
            create_in_folder(tmp_path, Project("Synthetic", "", "", ""))
        assert isinstance(failure.value.__cause__, OSError)
    with pytest.raises(ValueError, match="creation was interrupted"):
        open_in_folder(tmp_path)
    recovered_id, project = recover_interrupted_creation(tmp_path)
    assert project.title == "Synthetic"
    assert open_in_folder(tmp_path)[0] == recovered_id


def test_recovery_refuses_early_interruption_and_preserves_data(tmp_path: Path) -> None:
    marker = tmp_path / ".electriforge-project.json"
    marker.write_text('{"version":1,"state":"creating"}', encoding="utf-8")
    sentinel = tmp_path / "existing.txt"
    sentinel.write_text("preserve", encoding="utf-8")
    with pytest.raises(FileNotFoundError):
        recover_interrupted_creation(tmp_path)
    assert sentinel.read_text(encoding="utf-8") == "preserve"
    assert marker.exists()
