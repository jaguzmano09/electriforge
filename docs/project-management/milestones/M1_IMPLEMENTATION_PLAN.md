# M1 Implementation Plan — Local Project Workspace

**Authorization:** Founder, 2026-12-10. **Target:** Windows local execution only. **Budget:** USD 0. **Status:** In Progress; founder acceptance pending.

## Deliverables

1. Domain-neutral project records for title, objective, scope, exclusions, ordered activities, structured inputs and attachments.
2. SQLite persistence and a local file adapter with project-scoped generated identifiers.
3. A responsive, semantic, Spanish-language local browser interface, served on loopback only.
4. A replaceable assistant application boundary whose initial implementation is explicitly disabled. No model, provider, or external service is activated.
5. A synthetic anonymous scenario and automated domain, persistence, web-security, and browser restart/isolation checks.
6. Updated operating instructions, project evidence, and change records.

## Pre-implementation acceptance plan

- Create a fictional project in the browser; set objective, scope, exclusions, and at least two activities.
- Record one confirmed value with unit and synthetic source, one assumed restriction, and one pending input with an empty value.
- Upload a synthetic sample document; stop and restart the app; verify all project data and the file are retrievable in the browser.
- Create a second project and prove its detail and attachment routes cannot retrieve the first project's records.
- Verify pending remains blank, assistant is disabled, server binds to `127.0.0.1`, uploads reject unsafe/oversized cases, and user-supplied attachment text is not parsed or executed.
- Run `uv lock --check`, `pytest`, `ruff check src tests`, `ruff format --check src tests`, `mypy`, and `git diff --check`; execute the real browser flow on the available Windows host. Linux/macOS support is not claimed.

## Technical selections for this milestone

- **Web:** Flask with server-rendered templates. It fits a small local workflow and avoids a separate frontend runtime. Its built-in server is development-only; M1 is a local prototype, not a production deployment. Binding is explicitly loopback and debug is off.
- **Persistence:** Python standard-library `sqlite3` and filesystem storage; no external database service.
- **Packaging:** existing uv/pyproject/locked environment with a conventional `src` package; Hatchling remains the build backend if a runnable package entry point is needed.
- **Browser verification:** Playwright Python is a candidate for deterministic browser coverage, subject to Windows host/browser compatibility. Prefer an already installed browser; do not download browser binaries unless required and separately reviewed.
- **Rejected for M1:** a JavaScript SPA/API split and Django are unnecessary for this bounded local form workflow; `http.server` would leave routing, form security, templating and request handling to custom code.
- **Assistant:** define a narrow replaceable interface and an explicit disabled implementation. The absence of an approved local model, runtime, hardware envelope, model license review, and task evaluation rubric means no inference is activated in this USD 0 scope.

Candidate tools require exact version, license, maintenance, security and compatibility review before being added to the lock. The current selection and official references will be recorded with the dependency change entry before that implementation commit.

## Interface direction

Use local assets only, clear focus states, labels, concise form errors, and no external fonts or analytics. Proposed palette: deep ink `#102A43`, teal `#0B7A75`, warm paper `#F5F3EE`, and high-contrast dark text. This is an M1 implementation proposal, not a brand decision.

```text
+--------------------------------------------------------------+
| ElectriForge / Projects                     Assistant: Off   |
+--------------------+-----------------------------------------+
| Project list       | Project title                            |
|                    | Objective                               |
| + New project      | Scope / exclusions                      |
|                    | Activities                              |
|                    | Inputs: name | value | unit | state      |
|                    | Files: upload / retrieve                |
|                    | [Save project]                           |
+--------------------+-----------------------------------------+
```

## Security and privacy boundaries

- Use per-project database relationships and per-project artifact directories; use generated storage names, never a submitted path.
- Validate upload size and filename metadata, store uploads as opaque bytes, and serve them as downloads with a safe content disposition and generic media type.
- Escape rendered text through template autoescaping. Treat uploaded content and project text as data, not executable instructions.
- Use CSRF protection for state-changing forms, secure local session defaults, host validation, request limits, and security response headers.
- Run with debug/reloader off and bind to loopback. No outbound network access is part of the feature.
- A local application is not authenticated against other processes/users on the same OS account; this is a documented single-user local boundary, not a multi-user security claim.

## Milestone boundary

Included: project intake and organization, local persistence, attachments, and AI-off usability. Excluded: calculations, sizing, PV simulation, standards/compliance, external integrations, model/provider activation, CI, multi-user service, M2+, and M1 acceptance decision. The founder decides M1 acceptance after reviewing evidence.
