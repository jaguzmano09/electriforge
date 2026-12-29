"""Synthetic WBS validation, persistence and concurrency."""

from pathlib import Path

import pytest

from electriforge.adapters.desktop_protocol import handle_request


def test_wbs_persistence_conflicts_and_isolation(tmp_path: Path) -> None:
    one, two = tmp_path / "one", tmp_path / "two"
    one.mkdir()
    two.mkdir()
    project = {"title": "Synthetic", "objective": "", "scope": "", "exclusions": ""}
    a = handle_request(
        {"version": 1, "operation": "create", "folder": str(one), "project": project}
    )
    handle_request({"version": 1, "operation": "create", "folder": str(two), "project": project})
    management = {"activities": ["Survey"], "assumptions": [], "pending": []}
    wbs = {
        "packages": [
            {"code": "1", "parent": "", "title": "Project"},
            {"code": "1.1", "parent": "1", "title": "Survey package"},
        ],
        "links": [{"activity": "Survey", "package": "1.1"}],
    }
    save = {
        "version": 1,
        "operation": "save",
        "folder": str(one),
        "project": project,
        "management": management,
        "wbs": wbs,
        "expected_project_id": a["project_id"],
        "expected_revision": a["revision"],
    }
    saved = handle_request(save)
    assert handle_request({"version": 1, "operation": "open", "folder": str(one)})["wbs"] == wbs
    assert handle_request({"version": 1, "operation": "open", "folder": str(two)})["wbs"] == {
        "packages": [],
        "links": [],
    }
    with pytest.raises(ValueError, match="Project changed"):
        handle_request(save)
    for bad_packages in (
        [{"code": "A", "parent": "missing", "title": "A"}],
        [{"code": "A", "parent": "B", "title": "A"}, {"code": "B", "parent": "A", "title": "B"}],
        [{"code": "A", "parent": "", "title": ""}],
    ):
        with pytest.raises(ValueError):
            handle_request(
                {
                    **save,
                    "expected_revision": saved["revision"],
                    "wbs": {"packages": bad_packages, "links": []},
                }
            )
    with pytest.raises(ValueError, match="uniquely named"):
        handle_request(
            {
                **save,
                "expected_revision": saved["revision"],
                "management": {**management, "activities": ["Survey", "Survey"]},
            }
        )
    with pytest.raises(ValueError, match="uniquely named"):
        handle_request(
            {
                key: value
                for key, value in {
                    **save,
                    "expected_revision": saved["revision"],
                    "management": {**management, "activities": []},
                }.items()
                if key != "wbs"
            }
        )
    assert (
        handle_request({"version": 1, "operation": "open", "folder": str(one)})["revision"]
        == saved["revision"]
    )
