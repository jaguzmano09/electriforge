"""Synthetic proposal contract: explicit context, no persistence, fail closed."""

from pathlib import Path
from typing import cast

import pytest

from electriforge.adapters.desktop_protocol import handle_request
from electriforge.application.assistant import (
    AssistantProposal,
    DisabledAssistant,
    ProjectAssistant,
    request_proposal,
)


class CapturingProvider:
    enabled = True

    def __init__(self) -> None:
        self.seen: list[str] = []

    def propose(self, project_context: str) -> AssistantProposal:
        self.seen.append(project_context)
        return AssistantProposal(objective="Proposed", missing_inputs=("Which source?",))


class InvalidProvider:
    enabled = True

    def propose(self, project_context: str) -> AssistantProposal:
        return cast(AssistantProposal, {"objective": "not a contract"})


class FailedProvider:
    enabled = True

    def propose(self, project_context: str) -> AssistantProposal:
        raise RuntimeError("sensitive provider detail")


def test_explicit_context_disabled_invalid_and_failure() -> None:
    provider = CapturingProvider()
    assert request_proposal(provider, "only explicit text").objective == "Proposed"
    assert provider.seen == ["only explicit text"]
    with pytest.raises(ValueError, match="disabled"):
        request_proposal(DisabledAssistant(), "context")
    with pytest.raises(ValueError, match="invalid proposal"):
        request_proposal(InvalidProvider(), "context")
    with pytest.raises(ValueError, match="proposal failed") as failure:
        request_proposal(FailedProvider(), "context")
    assert "sensitive provider detail" not in str(failure.value)
    with pytest.raises(ValueError, match="context"):
        request_proposal(cast(ProjectAssistant, provider), " ")


def test_proposal_is_read_only_and_project_isolation(tmp_path: Path) -> None:
    first, second = tmp_path / "first", tmp_path / "second"
    first.mkdir()
    second.mkdir()
    original = {"title": "Synthetic", "objective": "Initial", "scope": "", "exclusions": ""}
    for folder in (first, second):
        handle_request(
            {"version": 1, "operation": "create", "folder": str(folder), "project": original}
        )
    snapshot = handle_request({"version": 1, "operation": "open", "folder": str(first)})
    result = handle_request(
        {
            "version": 1,
            "operation": "synthetic_propose",
            "context": "explicit synthetic context",
            "folder": str(first),
            "project_id": snapshot["project_id"],
            "revision": snapshot["revision"],
        }
    )
    assert result["source"] == "synthetic"
    for folder in (first, second):
        assert (
            handle_request({"version": 1, "operation": "open", "folder": str(folder)})["project"]
            == original
        )
    with pytest.raises(ValueError, match="Invalid assistant request"):
        handle_request(
            {
                "version": 1,
                "operation": "synthetic_propose",
                "context": "text",
                "folder": str(first),
            }
        )
    with pytest.raises(ValueError, match="Invalid assistant request"):
        handle_request(
            {
                "version": 1,
                "operation": "synthetic_propose",
                "context": "text",
                "document": "untrusted",
            }
        )
    with pytest.raises(ValueError, match="Invalid operation"):
        handle_request({"version": 1, "operation": "network", "folder": str(first)})
