# M1 Implementation Plan — Local Project Workspace

> **Historical M1-R1 record (2026-12-10):** Preserve this original implementation plan/evidence; the active target is [M1-R2 Intelligent Desktop Workspace](M1_R2_IMPLEMENTATION_PLAN.md). No retroactive acceptance of M1-R1, no desktop/AI evidence inferred.

**Authorization:** Founder, 2026-12-10. **Target:** Windows local execution only. **Budget:** USD 0. **Status:** Implementation and Windows verification in review; founder acceptance pending.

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
- **Packaging:** uv-managed project with a `src` package, Hatchling editable build, and a locked build helper. Build isolation is disabled only for the ElectriForge project package so the pinned backend in the default dev environment can build the editable entry point.
- **Browser verification:** Playwright Python is used only for development-time browser acceptance with the already installed Microsoft Edge. No browser binaries are downloaded. Playwright's current system requirements list Windows 11+; the actual automation was executed successfully on the Windows 10 host recorded in `M1_ACCEPTANCE.md`, but this does not extend Playwright's vendor support statement.
- **Rejected for M1:** a JavaScript SPA/API split and Django are unnecessary for this bounded local form workflow; `http.server` would leave routing, form security, templating and request handling to custom code.
- **Assistant:** define a narrow replaceable interface and an explicit disabled implementation. The absence of an approved local model, runtime, hardware envelope, model license review, and task evaluation rubric means no inference is activated in this USD 0 scope.

## Locked dependency and license review

`pyproject.toml` and `uv.lock` pin a 27-package resolution for the declared Python range. Direct application runtime dependency: Flask 3.1.3 (BSD-3-Clause). Browser test dependency: Playwright 1.66.0 (Apache-2.0), with Greenlet 3.5.6 (MIT AND PSF-2.0). Locked build tools: Hatchling 1.33.0 (MIT) and Editables 0.6.0 (MIT). Flask runtime transitives are Blinker 1.9.0 (MIT), Click 8.5.1 (BSD-3-Clause), ItsDangerous 2.2.0 (BSD), Jinja2 3.1.6 (BSD), MarkupSafe 3.0.4 (BSD-3-Clause), and Werkzeug 3.1.9 (BSD-3-Clause). Build transitives include Packaging 26.4 (Apache-2.0 OR BSD-2-Clause), Pathspec 1.1.1 (MPL-2.0), Pluggy 1.7.0 (MIT), Tomlkit 0.15.3 (MIT), and Trove Classifiers 2026.9.21.13 (Apache-2.0). The packages resolve for the project's declared Python `>=3.12,<3.15` range; this M1 execution evidence is specifically CPython 3.14.3 on Windows x64. No package is Windows-only at runtime. Playwright is development-only.

Official sources: [Flask package metadata](https://pypi.org/project/Flask/), [Playwright package metadata](https://pypi.org/project/playwright/), [Playwright system requirements](https://playwright.dev/python/docs/intro#system-requirements), [Hatchling package metadata](https://pypi.org/project/hatchling/), [Editables package metadata](https://pypi.org/project/editables/0.6/), and [uv build isolation configuration](https://docs.astral.sh/uv/concepts/projects/config/#disabling-build-isolation). Flask's built-in server is development-only; this M1 application is a local prototype, not a production deployment.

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

## Implemented M1 slice

- `electriforge.domain.workspace` defines project-neutral project, activity, and structured-input contracts. Pending inputs must remain empty; confirmed and assumed inputs require a value.
- `electriforge.adapters.sqlite_workspace` owns the SQLite schema, foreign-key relationships, project-specific attachment directories, generated opaque storage names, and SHA-256 metadata.
- `electriforge.web` provides the local Flask presentation/application entry points, CSRF-protected forms, project-scoped record retrieval, bounded uploads, safe attachment downloads, host validation, and security headers. Its `main` entry point binds to `127.0.0.1` with debug and reloader disabled.
- `electriforge.application.assistant` defines a replaceable assistant port and a fail-closed disabled implementation. No assistant route or provider is active.
- Local templates and CSS provide the Spanish-language browser workflow. Runtime data defaults to `~/.electriforge`; `ELECTRIFORGE_DATA_DIR` can select another local directory.

This source code is a bounded single-user local prototype. SQL queries for page workflows currently remain in the Flask application module; a fuller repository/use-case separation may be warranted as M1 evolves, but is not required to validate this initial local flow. This implementation does not provide authentication between users of one machine, encryption at rest, malware scanning, backups, deletion UI, or production deployment.
