"""Synthetic tests for the versioned desktop request contract."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

from electriforge.adapters.desktop_protocol import handle_request


def test_project_requests_and_isolation(tmp_path: Path) -> None:
    first = tmp_path / "first"
    second = tmp_path / "second"
    first.mkdir()
    second.mkdir()
    data = {"title": "Synthetic", "objective": "Initial", "scope": "Test", "exclusions": "None"}
    created = {}
    for path in (first, second):
        created[path] = handle_request(
            {"version": 1, "operation": "create", "folder": str(path), "project": data}
        )
    updated = {**data, "objective": "Changed"}
    handle_request(
        {
            "version": 1,
            "operation": "save",
            "folder": str(first),
            "project": updated,
            "expected_revision": created[first]["revision"],
            "expected_project_id": created[first]["project_id"],
        }
    )
    with pytest.raises(ValueError, match="reopen"):
        handle_request({"version": 1, "operation": "save", "folder": str(first), "project": data})
    assert (
        handle_request({"version": 1, "operation": "open", "folder": str(first)})["project"]
        == updated
    )
    assert (
        handle_request({"version": 1, "operation": "open", "folder": str(second)})["project"]
        == data
    )
    with pytest.raises(ValueError):
        handle_request({"version": 2, "operation": "open", "folder": str(first)})
    with pytest.raises(FileNotFoundError):
        handle_request({"version": 1, "operation": "open", "folder": str(tmp_path / "missing")})


def test_worker_reports_errors_and_continues(tmp_path: Path) -> None:
    request = json.dumps({"version": 1, "operation": "open", "folder": str(tmp_path)})
    result = subprocess.run(
        [sys.executable, "-m", "electriforge.desktop_worker"],
        input="not json\n" + request + "\n",
        capture_output=True,
        text=True,
        check=True,
        timeout=10,
    )
    replies = [json.loads(line) for line in result.stdout.splitlines()]
    assert len(replies) == 2
    assert all(reply["ok"] is False for reply in replies)
