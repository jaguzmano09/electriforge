from io import BytesIO
from pathlib import Path
from typing import cast

import pytest
from flask import Flask
from flask.testing import FlaskClient

from electriforge.application.assistant import DisabledAssistant
from electriforge.domain.workspace import InputState, ProjectInput
from electriforge.web import create_app


@pytest.fixture
def app(tmp_path: Path) -> Flask:
    return create_app(tmp_path / "private-data", testing=True)


def token(client: FlaskClient) -> str:
    response = client.get("/")
    assert response.status_code == 200
    with client.session_transaction() as session:
        return cast(str, session["csrf_token"])


def create_project(client: FlaskClient, title: str) -> str:
    csrf = token(client)
    response = client.post(
        "/projects",
        data={"csrf_token": csrf, "title": title, "objective": "Organize synthetic intake"},
        follow_redirects=False,
    )
    assert response.status_code == 302
    location = response.headers.get("Location")
    assert location is not None
    return location.rsplit("/", 1)[-1]


def test_project_inputs_attachments_persist_and_are_isolated(app: Flask, tmp_path: Path) -> None:
    client = app.test_client()
    first = create_project(client, "Taller Horizonte — cubierta piloto")
    csrf = token(client)
    client.post(
        f"/projects/{first}/update",
        data={
            "csrf_token": csrf,
            "revision": "1",
            "title": "Taller Horizonte — cubierta piloto",
            "objective": "Organizar datos antes de evaluar opciones.",
            "scope": "Inventario inicial de información.",
            "exclusions": "Sin cálculos.",
        },
    )
    client.post(
        f"/projects/{first}/activities", data={"csrf_token": csrf, "title": "Reunir información"}
    )
    inputs = [
        ("Longitud del borde A", "8.4", "m", "Synthetic survey note S-01", "confirmed"),
        ("Franja libre de acceso", "0.8", "m", "Synthetic scenario assumption", "assumed"),
        (
            "Demanda eléctrica anual",
            "",
            "kWh/year",
            "Not supplied; pending project input",
            "pending",
        ),
    ]
    for name, value, unit, source, state in inputs:
        response = client.post(
            f"/projects/{first}/inputs",
            data={
                "csrf_token": csrf,
                "name": name,
                "value": value,
                "unit": unit,
                "source": source,
                "state": state,
            },
        )
        assert response.status_code == 302
    fixture = Path(__file__).parent / "fixtures" / "synthetic_roof_note.txt"
    with fixture.open("rb") as stream:
        response = client.post(
            f"/projects/{first}/attachments",
            data={"csrf_token": csrf, "file": (stream, "synthetic-roof-note.txt")},
            content_type="multipart/form-data",
        )
    assert response.status_code == 302
    second = create_project(client, "Separate synthetic project")
    first_page = client.get(f"/projects/{first}")
    second_page = client.get(f"/projects/{second}")
    assert "Organizar datos antes de evaluar opciones." in first_page.text
    assert "Longitud del borde A" in first_page.text
    assert "8.4" in first_page.text
    assert "Supuesto" in first_page.text and "Pendiente" in first_page.text
    assert "Sin valor" in first_page.text
    assert "synthetic-roof-note.txt" in first_page.text
    assert "Longitud del borde A" not in second_page.text
    assert "synthetic-roof-note.txt" not in second_page.text
    attachment_id = first_page.text.split("/attachments/")[1].split('"')[0]
    assert client.get(f"/projects/{second}/attachments/{attachment_id}").status_code == 404
    assert client.get(f"/projects/{first}/attachments/{attachment_id}").data == fixture.read_bytes()
    restarted_app = create_app(tmp_path / "private-data", testing=True)
    assert "Demanda eléctrica anual" in restarted_app.test_client().get(f"/projects/{first}").text
    pending_value = (
        restarted_app.extensions["workspace_store"]
        .connect()
        .execute("SELECT value FROM inputs WHERE project_id=? AND state='pending'", (first,))
        .fetchone()[0]
    )
    assert pending_value is None


def test_pending_value_and_assistant_fail_closed(app: Flask) -> None:
    invalid = ProjectInput("Unresolved", "3", "m", "Not yet known", InputState.PENDING)
    with pytest.raises(ValueError, match="cannot have a value"):
        invalid.validate()
    incomplete = ProjectInput("Confirmed value", None, "m", "Not yet known", InputState.CONFIRMED)
    with pytest.raises(ValueError, match="require a value"):
        incomplete.validate()
    assistant = app.extensions["project_assistant"]
    assert isinstance(assistant, DisabledAssistant)
    assert assistant.enabled is False
    with pytest.raises(RuntimeError, match="disabled"):
        assistant.propose("untrusted project or attachment text")


def test_csrf_host_validation_and_safe_headers(app: Flask) -> None:
    client = app.test_client()
    assert client.post("/projects", data={"title": "No token"}).status_code == 400
    assert client.get("/", headers={"Host": "example.org"}).status_code == 400
    response = client.get("/")
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["X-Frame-Options"] == "DENY"
    assert response.headers["Cache-Control"] == "no-store"


def test_attachment_filename_is_sanitized_and_size_is_bounded(app: Flask) -> None:
    client = app.test_client()
    project = create_project(client, "Upload boundary project")
    csrf = token(client)
    accepted = client.post(
        f"/projects/{project}/attachments",
        data={
            "csrf_token": csrf,
            "file": (BytesIO(b"synthetic opaque bytes"), "..\\..\\unsafe-name.txt"),
        },
        content_type="multipart/form-data",
    )
    assert accepted.status_code == 302
    detail = client.get(f"/projects/{project}")
    assert "unsafe-name.txt" in detail.text
    assert "..\\" not in detail.text

    oversized = client.post(
        f"/projects/{project}/attachments",
        data={
            "csrf_token": csrf,
            "file": (BytesIO(b"x" * (10 * 1024 * 1024 + 1)), "too-large.bin"),
        },
        content_type="multipart/form-data",
    )
    assert oversized.status_code == 302
    assert "10 MiB" in client.get(f"/projects/{project}").text
