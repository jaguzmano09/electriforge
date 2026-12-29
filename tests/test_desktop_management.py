"""Synthetic project management persistence and optimistic revision checks."""

import sqlite3
from pathlib import Path

import pytest

from electriforge.adapters.desktop_protocol import handle_request


def test_management_revision_isolation_and_stale_proposal(tmp_path: Path) -> None:
    first, second = tmp_path / "one", tmp_path / "two"
    first.mkdir()
    second.mkdir()
    project = {"title": "Synthetic", "objective": "Original", "scope": "Scope", "exclusions": ""}
    a = handle_request(
        {"version": 1, "operation": "create", "folder": str(first), "project": project}
    )
    b = handle_request(
        {"version": 1, "operation": "create", "folder": str(second), "project": project}
    )
    assert a["project_id"] != b["project_id"]
    management = {
        "activities": ["Collect data"],
        "assumptions": ["Roof available"],
        "pending": ["Dimensions"],
    }
    proposal_request = {
        "version": 1,
        "operation": "synthetic_propose",
        "folder": str(first),
        "project_id": a["project_id"],
        "revision": a["revision"],
        "context": "Synthetic context",
    }
    assert handle_request(proposal_request)["revision"] == a["revision"]
    save_request = {
        "version": 1,
        "operation": "save",
        "folder": str(first),
        "project": project,
        "management": management,
        "expected_revision": a["revision"],
        "expected_project_id": a["project_id"],
    }
    saved = handle_request(save_request)
    assert saved["revision"] == 2
    assert (
        handle_request({"version": 1, "operation": "open", "folder": str(first)})["management"]
        == management
    )
    assert handle_request({"version": 1, "operation": "open", "folder": str(second)})[
        "management"
    ] == {"activities": [], "assumptions": [], "pending": []}
    with pytest.raises(ValueError, match="Project changed"):
        handle_request(proposal_request)
    with pytest.raises(ValueError, match="Project changed"):
        handle_request(save_request)
    invalid = {
        **save_request,
        "expected_revision": saved["revision"],
        "management": {**management, "pending": [""]},
    }
    with pytest.raises(ValueError, match="management record"):
        handle_request(invalid)
    assert (
        handle_request({"version": 1, "operation": "open", "folder": str(first)})["revision"]
        == saved["revision"]
    )
    wrong_project = {
        **save_request,
        "expected_revision": saved["revision"],
        "expected_project_id": b["project_id"],
    }
    with pytest.raises(ValueError, match="Selected project changed"):
        handle_request(wrong_project)

    with sqlite3.connect(first / "electriforge.sqlite3") as db:
        db.execute(
            "CREATE TRIGGER fail_management BEFORE INSERT ON desktop_management "
            "BEGIN SELECT RAISE(ABORT, 'simulated write failure'); END"
        )
    failed = {
        **save_request,
        "project": {**project, "objective": "Must roll back"},
        "expected_revision": saved["revision"],
    }
    with pytest.raises(sqlite3.IntegrityError, match="simulated write failure"):
        handle_request(failed)
    after_failure = handle_request({"version": 1, "operation": "open", "folder": str(first)})
    assert after_failure["revision"] == saved["revision"]
    assert after_failure["project"] == project
    assert after_failure["management"] == management
