"""Validation for a bounded, project-local work breakdown structure."""

from typing import Any


def validate_wbs(value: Any, activities: list[str]) -> None:
    if not isinstance(value, dict) or set(value) != {"packages", "links"}:
        raise ValueError("Invalid WBS structure.")
    packages, links = value["packages"], value["links"]
    if (
        not isinstance(packages, list)
        or not isinstance(links, list)
        or len(packages) > 100
        or len(links) > 100
    ):
        raise ValueError("WBS supports at most 100 packages and links.")
    parents: dict[str, str] = {}
    for item in packages:
        if not isinstance(item, dict) or set(item) != {"code", "parent", "title"}:
            raise ValueError("Invalid WBS package.")
        code, parent, title = item["code"], item["parent"], item["title"]
        if (
            not isinstance(code, str)
            or not code
            or len(code) > 32
            or not all(c.isascii() and (c.isalnum() or c in "-_.") for c in code)
        ):
            raise ValueError("Invalid WBS code.")
        if (
            code in parents
            or not isinstance(parent, str)
            or not isinstance(title, str)
            or not title.strip()
            or len(title) > 200
            or any(c in title for c in "|\r\n")
        ):
            raise ValueError("Duplicate WBS code or invalid title/parent.")
        parents[code] = parent
    for code, parent in parents.items():
        seen = {code}
        while parent:
            if parent not in parents or parent in seen:
                raise ValueError("WBS parent missing or cycle detected.")
            seen.add(parent)
            parent = parents[parent]
    linked: set[str] = set()
    for item in links:
        if not isinstance(item, dict) or set(item) != {"activity", "package"}:
            raise ValueError("Invalid WBS activity link.")
        activity, package = item["activity"], item["package"]
        if (
            not isinstance(activity, str)
            or not isinstance(package, str)
            or any(c in activity for c in "|\r\n")
            or package not in parents
            or activities.count(activity) != 1
            or activity in linked
        ):
            raise ValueError(
                "WBS link requires one uniquely named activity and an existing package."
            )
        linked.add(activity)


def validate_stable_wbs(value: Any, ids: list[str]) -> None:
    """Reuse hierarchy rules with activity IDs as unambiguous link keys."""
    validate_wbs(value, ids)


def validate_dictionary(value: Any, codes: set[str]) -> None:
    """Validate optional dictionary records against the saved package codes."""
    if not isinstance(value, list) or len(value) > 100:
        raise ValueError("Invalid WBS dictionary.")
    seen: set[str] = set()
    fields = {"code", "description", "deliverable", "responsible", "acceptance", "status"}
    for entry in value:
        if not isinstance(entry, dict) or set(entry) != fields:
            raise ValueError("Invalid WBS dictionary entry.")
        if any(
            not isinstance(entry[field], str)
            or len(entry[field]) > 500
            or any(c in entry[field] for c in "|\r\n")
            for field in fields
        ):
            raise ValueError("Invalid WBS dictionary text.")
        code = entry["code"]
        if code not in codes or code in seen:
            raise ValueError("Dictionary code must identify one existing package.")
        if entry["status"] not in ("", "open", "in_progress", "closed"):
            raise ValueError("Invalid WBS dictionary status.")
        seen.add(code)
