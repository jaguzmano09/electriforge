"""Verify reproducible synthetic input and refusal to overwrite existing data."""

import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "experiments/desktop/shared/prepare_fixture.py"


def test_fixture_is_reproducible_and_never_overwrites(tmp_path: Path) -> None:
    spec = importlib.util.spec_from_file_location("desktop_fixture", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    first = tmp_path / "first"
    second = tmp_path / "second"
    first_manifest = module.create_fixture(first)
    second_manifest = module.create_fixture(second)
    assert first_manifest == second_manifest
    assert (first / "sample.txt").read_bytes() == (second / "sample.txt").read_bytes()
    assert (first / "sample.txt").stat().st_size == 8192
    assert len(list((first / "files").glob("*.txt"))) == 100
    before = (first / "sample.txt").read_bytes()
    with pytest.raises(FileExistsError):
        module.create_fixture(first)
    assert (first / "sample.txt").read_bytes() == before
