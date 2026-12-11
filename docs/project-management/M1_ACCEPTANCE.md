# M1 — Local Project Workspace Acceptance Evidence

**Status:** Implemented and technically checked on Windows; founder acceptance pending.
**Authorization:** Windows-only, USD 0, dated 2026-12-10.
**Scope:** Local, single-user browser workspace with assistant disabled. No engineering calculations, external integrations, CI, or M2+ functionality.

## Verification environment

- Windows NT 10.0.19045.0 x64.
- CPython 3.14.3; uv 0.13.7.
- Microsoft Edge 158.0.4370.61, controlled by Playwright 1.66.0. No browser download or separate service was activated.
- Application revision under test: `d85fdcab1683c3055275cf8b24436a5acbdde2ac`. The automated tests and synthetic fixture are recorded in commit `7268b566b5de2968ca34869bdbbbe2a2774d5166`; this report records their Windows evidence.
- Test project data was written to a disposable repository-local directory and removed after verification. No original project data was used.
- Startup logs showed `http://127.0.0.1:5000`; debug and auto-reloader were off.

## Automated checks

| Command | Result |
|---|---|
| `uv lock --check` | Passed; 27 locked packages resolved, including build, runtime, and development dependencies. |
| `uv run pytest` | Passed: 5 tests, covering domain input rules, persistence across app-factory restart, attachment retrieval, project isolation, CSRF, host allowlist, headers, upload filename sanitization and size limit, and disabled assistant behavior. |
| `uv run ruff check src tests` | Passed. |
| `uv run ruff format --check src tests` | Passed. |
| `uv run mypy` | Passed: 12 source/test files checked. |
| `git diff --check` | Passed after documentation formatting corrections. |

The first pytest invocation hit a Windows permission error while scanning the account's shared temporary directory. The test configuration now uses the ignored project-local `.pytest-tmp` base directory; the standard `uv run pytest` command then passed. An initial browser script assertion also failed because it inspected a textarea's rendered text instead of its field value; the corrected browser assertion reads the field value and passed.

During this session, the new upload-boundary test initially supplied bytes in a form the Flask test client did not interpret as an uploaded file. The fixture was corrected to use `BytesIO`; the targeted test and then the full suite passed. This was a test-harness correction, not a relaxed product check.

## Browser workflow

1. Created the fictional project `Taller Horizonte — cubierta piloto` in Microsoft Edge.
2. Recorded objective, scope and exclusions, then added an activity.
3. Entered the synthetic confirmed value `8.4 m` with synthetic source, assumed access-strip value `0.8 m`, and pending annual demand with an empty value.
4. Uploaded `tests/fixtures/synthetic_roof_note.txt`.
5. Stopped the application process and restarted it using the same data directory.
6. Reopened the project URL in Edge and verified project fields, activity, all input states, blank pending value, visible disabled assistant, and byte-for-byte attachment download.
7. Created another project in the browser and verified it showed no data or attachment from the first project.
8. At a 390-pixel viewport, confirmed the document did not overflow horizontally.

The browser scenario was rerun against the committed application revision in separate create and verify phases. The server process was stopped after the create phase and relaunched against the same data directory before verification. To reproduce in two PowerShell sessions:

```powershell
$env:ELECTRIFORGE_DATA_DIR = Join-Path (Get-Location) ".electriforge-data"
uv sync --locked
uv run electriforge
```

While the server is running, from another terminal:

```powershell
uv run python tests/browser_acceptance.py create http://127.0.0.1:5000
```

Stop the server with `Ctrl+C`, relaunch the same `uv run electriforge` command with the same `ELECTRIFORGE_DATA_DIR`, then run:

```powershell
uv run python tests/browser_acceptance.py verify http://127.0.0.1:5000
```

The browser helper assumes Microsoft Edge is already installed. To reproduce from a clean clone, run the two commands against the same checkout; `.m1-browser-project-url` is temporary test coordination data and is not committed.

## Security and limitations

- The default server binds to IPv4 loopback only, with debug and reloader disabled. Host allowlist, CSRF tokens, request size limit, safe attachment download headers, generated storage names, SQL parameter binding, template escaping, project-scoped attachment queries, and standard security response headers are implemented and selectively tested.
- Project data is stored in the current user's local application data directory by default; `ELECTRIFORGE_DATA_DIR` can select another location. No encryption at rest, authentication between local OS users, malware scanning, backup, deletion UI, multi-user boundary, or production-grade server is implemented.
- Uploaded files are opaque bytes. Their text is neither parsed nor used as instructions. This reduces exposure but does not establish malware safety.
- Templates use semantic form labels/headings, a keyboard skip link, visible focus styling, and responsive local CSS; the 390-pixel viewport check passed. Keyboard-only workflow, screen-reader, contrast, and formal WCAG conformance checks were not performed.
- A disabled assistant port is present. No model, inference runtime, model download, external provider, network call, or assistant proposal workflow is active. A reviewed local model, hardware/RAM budget, licensing assessment, and task-specific evaluation rubric are still needed before enabling one.
- M1 was checked only on this Windows x64 environment. Linux and macOS M1 execution remain unverified.
- The vulnerability advisory scan was not repeated for the M1 dependency graph; dependency review was limited to package/license metadata. This does not establish application security, accessibility conformance, scientific correctness, regulatory compliance, or production readiness. No calculations or PV simulation are included.

## Founder decision

M1 acceptance remains **Pending**. The founder must review this evidence and decide acceptance separately. M2 remains unauthorized.
