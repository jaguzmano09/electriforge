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


class SyntheticAssistant:
    """Opt-in deterministic fixture, not an AI model or knowledge source."""

    enabled = True

    def propose(self, project_context: str) -> AssistantProposal:
        return AssistantProposal(
            objective=f"Review the project objective using this supplied context: {project_context}",
            missing_inputs=("What constraints apply?", "Which inputs and sources are available?"),
        )


def request_proposal(provider: ProjectAssistant, context: str) -> AssistantProposal:
    """Validate an explicitly supplied context and untrusted provider response; never save."""
    if not provider.enabled:
        raise ValueError("Assistant is disabled.")
    if not isinstance(context, str) or not context.strip() or len(context) > 4000:
        raise ValueError("Supply context between 1 and 4000 characters.")
    try:
        proposal = provider.propose(context)
    except Exception as error:
        raise ValueError("Assistant proposal failed.") from error
    if (
        not isinstance(proposal, AssistantProposal)
        or not isinstance(proposal.objective, str)
        or not proposal.objective.strip()
        or len(proposal.objective) > 5000
        or not isinstance(proposal.missing_inputs, tuple)
        or len(proposal.missing_inputs) > 20
        or any(
            not isinstance(item, str) or not item.strip() or len(item) > 500
            for item in proposal.missing_inputs
        )
        or proposal.activities != ()
    ):
        raise ValueError("Assistant returned an invalid proposal.")
    return proposal
