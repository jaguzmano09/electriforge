"""Synthetic project folder persistence and failure checks."""

from pathlib import Path
from unittest.mock import patch

import pytest

from electriforge.adapters.project_folder import create_in_folder, open_in_folder, save_in_folder
from electriforge.domain.workspace import Project


def test_folder_reopen_and_isolation(tmp_path: Path) -> None:
    first, second = tmp_path / "one", tmp_path / "two"
    first.mkdir()
    second.mkdir()
    a = create_in_folder(first, Project("One", "Initial", "Scope", ""))
    b = create_in_folder(second, Project("Two", "Other", "Scope", ""))
    assert a != b
    save_in_folder(first, Project("One", "Updated", "New scope", "Excluded"))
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
        with pytest.raises(OSError, match="simulated"):
            create_in_folder(tmp_path, Project("Synthetic", "", "", ""))
    with pytest.raises(ValueError):
        open_in_folder(tmp_path)
