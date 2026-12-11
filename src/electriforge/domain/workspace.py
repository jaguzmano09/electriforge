"""Domain contracts for the local engineering project workspace."""

from dataclasses import dataclass
from enum import StrEnum


class InputState(StrEnum):
    CONFIRMED = "confirmed"
    ASSUMED = "assumed"
    PENDING = "pending"


@dataclass(frozen=True, slots=True)
class ProjectInput:
    name: str
    value: str | None
    unit: str | None
    source: str
    state: InputState

    def validate(self) -> None:
        if not self.name.strip():
            raise ValueError("Input name is required.")
        if not self.source.strip():
            raise ValueError("Input source is required.")
        if self.state is InputState.PENDING and self.value not in (None, ""):
            raise ValueError("Pending inputs cannot have a value.")
        if self.state is not InputState.PENDING and not self.value:
            raise ValueError("Confirmed and assumed inputs require a value.")


@dataclass(frozen=True, slots=True)
class Activity:
    title: str
    details: str = ""

    def validate(self) -> None:
        if not self.title.strip():
            raise ValueError("Activity title is required.")


@dataclass(frozen=True, slots=True)
class Project:
    title: str
    objective: str
    scope: str
    exclusions: str

    def validate(self) -> None:
        if not self.title.strip():
            raise ValueError("Project title is required.")
