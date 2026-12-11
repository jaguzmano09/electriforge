"""Replaceable assistant port; no model or provider is activated in M1."""

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True, slots=True)
class AssistantProposal:
    objective: str | None = None
    missing_inputs: tuple[str, ...] = ()
    activities: tuple[str, ...] = ()


class ProjectAssistant(Protocol):
    @property
    def enabled(self) -> bool: ...

    def propose(self, project_context: str) -> AssistantProposal: ...


class DisabledAssistant:
    """Fail closed until a local model and evaluation are approved."""

    enabled = False

    def propose(self, project_context: str) -> AssistantProposal:
        raise RuntimeError("The optional assistant is disabled in this M1 build.")
