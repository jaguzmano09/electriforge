"""Private, loopback-only browser workspace for M1."""

import hmac
import os
import secrets
import sqlite3
from datetime import UTC, datetime
from pathlib import Path
from uuid import uuid4

from flask import (
    Flask,
    abort,
    flash,
    redirect,
    render_template,
    request,
    send_file,
    session,
    url_for,
)
from werkzeug.exceptions import RequestEntityTooLarge
from werkzeug.wrappers import Response

from electriforge.adapters.sqlite_workspace import WorkspaceStore
from electriforge.application.assistant import DisabledAssistant
from electriforge.domain.workspace import InputState, Project, ProjectInput

MAX_UPLOAD_BYTES = 10 * 1024 * 1024


def create_app(data_dir: Path | None = None, testing: bool = False) -> Flask:
    app = Flask(__name__, template_folder="templates", static_folder="static")
    app.config.update(
        SECRET_KEY=secrets.token_hex(32),
        MAX_CONTENT_LENGTH=MAX_UPLOAD_BYTES + 1024 * 1024,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Strict",
        SESSION_COOKIE_SECURE=False,
        TESTING=testing,
        TRUSTED_HOSTS=["127.0.0.1", "localhost"],
    )
    root = data_dir or Path(os.environ.get("ELECTRIFORGE_DATA_DIR", Path.home() / ".electriforge"))
    store = WorkspaceStore(Path(root))
    app.extensions["workspace_store"] = store
    app.extensions["project_assistant"] = DisabledAssistant()

    @app.before_request
    def restrict_host_and_csrf() -> None:
        if request.host.split(":", 1)[0] not in {"127.0.0.1", "localhost"}:
            abort(400)
        if request.method in {"POST", "PUT", "PATCH", "DELETE"}:
            sent = request.form.get("csrf_token", "")
            expected = session.get("csrf_token", "")
            if not expected or not hmac.compare_digest(sent, expected):
                abort(400, "Invalid form token. Reload and try again.")

    @app.after_request
    def security_headers(response: Response) -> Response:
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; style-src 'self'; form-action 'self'; frame-ancestors 'none'; base-uri 'self'"
        )
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Cache-Control"] = "no-store"
        return response

    @app.context_processor
    def csrf_context() -> dict[str, str]:
        token = session.setdefault("csrf_token", secrets.token_urlsafe(32))
        return {"csrf_token": token}

    @app.errorhandler(RequestEntityTooLarge)
    def upload_too_large(_error: RequestEntityTooLarge) -> tuple[str, int]:
        return "El archivo supera el límite de 10 MiB.", 413

    @app.get("/")
    def index() -> str:
        with store.connect() as db:
            projects = db.execute(
                "SELECT id, title, objective, updated_at FROM projects ORDER BY updated_at DESC"
            ).fetchall()
        return render_template("index.html", projects=projects, assistant_enabled=False)

    @app.post("/projects")
    def create_project() -> Response:
        project_id = uuid4().hex
        now = datetime.now(UTC).isoformat()
        record = Project(
            request.form.get("title", "").strip(),
            request.form.get("objective", "").strip(),
            request.form.get("scope", "").strip(),
            request.form.get("exclusions", "").strip(),
        )
        try:
            record.validate()
        except ValueError as error:
            flash(str(error), "error")
            return redirect(url_for("index"))
        with store.connect() as db:
            db.execute(
                "INSERT INTO projects(id,title,objective,scope,exclusions,created_at,updated_at) VALUES(?,?,?,?,?,?,?)",
                (
                    project_id,
                    record.title,
                    record.objective,
                    record.scope,
                    record.exclusions,
                    now,
                    now,
                ),
            )
        return redirect(url_for("project_detail", project_id=project_id))

    @app.get("/projects/<project_id>")
    def project_detail(project_id: str) -> str:
        with store.connect() as db:
            project = db.execute("SELECT * FROM projects WHERE id=?", (project_id,)).fetchone()
            if project is None:
                abort(404)
            activities = db.execute(
                "SELECT * FROM activities WHERE project_id=? ORDER BY position", (project_id,)
            ).fetchall()
            inputs = db.execute(
                "SELECT * FROM inputs WHERE project_id=? ORDER BY rowid", (project_id,)
            ).fetchall()
            attachments = db.execute(
                "SELECT * FROM attachments WHERE project_id=? ORDER BY created_at", (project_id,)
            ).fetchall()
        return render_template(
            "project.html",
            project=project,
            activities=activities,
            inputs=inputs,
            attachments=attachments,
            assistant_enabled=False,
        )

    def touch_project(db: sqlite3.Connection, project_id: str) -> None:
        changed = db.execute(
            "UPDATE projects SET updated_at=?, revision=revision+1 WHERE id=?",
            (datetime.now(UTC).isoformat(), project_id),
        ).rowcount
        if changed == 0:
            abort(404)

    @app.post("/projects/<project_id>/update")
    def update_project(project_id: str) -> Response:
        record = Project(
            request.form.get("title", "").strip(),
            request.form.get("objective", "").strip(),
            request.form.get("scope", "").strip(),
            request.form.get("exclusions", "").strip(),
        )
        try:
            record.validate()
        except ValueError as error:
            flash(str(error), "error")
            return redirect(url_for("project_detail", project_id=project_id))
        with store.connect() as db:
            touch_project(db, project_id)
            db.execute(
                "UPDATE projects SET title=?,objective=?,scope=?,exclusions=? WHERE id=?",
                (record.title, record.objective, record.scope, record.exclusions, project_id),
            )
        flash("Proyecto guardado.", "success")
        return redirect(url_for("project_detail", project_id=project_id))

    @app.post("/projects/<project_id>/activities")
    def add_activity(project_id: str) -> Response:
        title = request.form.get("title", "").strip()
        details = request.form.get("details", "").strip()
        if not title:
            flash("Escribe el nombre de la actividad.", "error")
            return redirect(url_for("project_detail", project_id=project_id))
        activity_id = uuid4().hex
        with store.connect() as db:
            project_exists = db.execute(
                "SELECT 1 FROM projects WHERE id=?", (project_id,)
            ).fetchone()
            if not project_exists:
                abort(404)
            position = db.execute(
                "SELECT COALESCE(MAX(position),0)+1 FROM activities WHERE project_id=?",
                (project_id,),
            ).fetchone()[0]
            db.execute(
                "INSERT INTO activities(id,project_id,position,title,details) VALUES(?,?,?,?,?)",
                (activity_id, project_id, position, title, details),
            )
            touch_project(db, project_id)
        return redirect(url_for("project_detail", project_id=project_id))

    @app.post("/projects/<project_id>/inputs")
    def add_input(project_id: str) -> Response:
        try:
            state = InputState(request.form.get("state", ""))
            value = request.form.get("value", "").strip() or None
            item = ProjectInput(
                request.form.get("name", "").strip(),
                value,
                request.form.get("unit", "").strip() or None,
                request.form.get("source", "").strip(),
                state,
            )
            item.validate()
        except (ValueError, TypeError) as error:
            flash(str(error) or "Estado de dato no válido.", "error")
            return redirect(url_for("project_detail", project_id=project_id))
        with store.connect() as db:
            exists = db.execute("SELECT 1 FROM projects WHERE id=?", (project_id,)).fetchone()
            if not exists:
                abort(404)
            db.execute(
                "INSERT INTO inputs(id,project_id,name,value,unit,source,state) VALUES(?,?,?,?,?,?,?)",
                (
                    uuid4().hex,
                    project_id,
                    item.name,
                    item.value,
                    item.unit,
                    item.source,
                    item.state.value,
                ),
            )
            touch_project(db, project_id)
        return redirect(url_for("project_detail", project_id=project_id))

    @app.post("/projects/<project_id>/attachments")
    def add_attachment(project_id: str) -> Response:
        upload = request.files.get("file")
        if upload is None or not upload.filename:
            flash("Selecciona un archivo.", "error")
            return redirect(url_for("project_detail", project_id=project_id))
        data = upload.stream.read(MAX_UPLOAD_BYTES + 1)
        if not data or len(data) > MAX_UPLOAD_BYTES:
            flash("El archivo debe contener datos y no superar 10 MiB.", "error")
            return redirect(url_for("project_detail", project_id=project_id))
        with store.connect() as db:
            if db.execute("SELECT 1 FROM projects WHERE id=?", (project_id,)).fetchone() is None:
                abort(404)
            metadata = store.save_attachment(project_id, upload.filename, data)
            db.execute(
                "INSERT INTO attachments(id,project_id,filename,storage_name,size,sha256,created_at) VALUES(?,?,?,?,?,?,?)",
                (
                    metadata["id"],
                    project_id,
                    metadata["filename"],
                    metadata["storage_name"],
                    metadata["size"],
                    metadata["sha256"],
                    datetime.now(UTC).isoformat(),
                ),
            )
            touch_project(db, project_id)
        flash("Archivo adjuntado. Su contenido se conserva como dato opaco.", "success")
        return redirect(url_for("project_detail", project_id=project_id))

    @app.get("/projects/<project_id>/attachments/<attachment_id>")
    def download_attachment(project_id: str, attachment_id: str) -> Response:
        with store.connect() as db:
            attachment = db.execute(
                "SELECT filename,storage_name FROM attachments WHERE id=? AND project_id=?",
                (attachment_id, project_id),
            ).fetchone()
        if attachment is None:
            abort(404)
        path = store.project_dir(project_id) / attachment["storage_name"]
        if not path.is_file() or path.is_symlink():
            abort(404)
        return send_file(
            path,
            as_attachment=True,
            download_name=attachment["filename"],
            mimetype="application/octet-stream",
            conditional=False,
        )

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok", "assistant": "disabled"}

    return app


def main() -> None:
    host = "127.0.0.1"
    port = int(os.environ.get("ELECTRIFORGE_PORT", "5000"))
    create_app().run(host=host, port=port, debug=False, use_reloader=False)
