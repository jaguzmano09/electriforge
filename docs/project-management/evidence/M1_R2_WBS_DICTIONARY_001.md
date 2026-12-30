# Experimental WBS dictionary evidence 001

Baseline: clean `main` and `origin/main` at `a7a1e5a86f480095a06d0619d968e03f23552887`. Windows 10 Enterprise 10.0.19045 x64, CPython 3.14.3, uv 0.13.7, Rust/Cargo 1.100.1, Node 24.19.0; synthetic projects and USD 0. No new dependencies, external provider or AI model.

## Contract and compatibility

A dictionary entry refers to an existing package code; the code and title remain authoritative in the existing WBS hierarchy. The optional description, expected deliverable, responsible person or role, acceptance criteria and status are user-entered. Status may be blank, `open`, `in_progress` or `closed`; the application does not infer assignments or completion. The line editor uses `code | description | deliverable | responsible | acceptance criteria | status`. Fields are single-line, at most 500 characters, without `|`; the package validation and 100-entry limit apply. An entry can be omitted for a package. Remove or edit an entry explicitly in the same save when deleting or changing its package code.

The additive SQLite table starts empty for existing synthetic projects; no activities, links or package documents are rewritten by this addition. Dictionary and WBS changes share the project revision check and transaction. Existing revision-aware clients that omit the dictionary preserve it; an orphaning change is rejected. The stable activity identity migration remains separate and leaves dictionary entries unchanged. The project revision is not immutable history. A synthetic backup before changes is recommended under the existing backup procedure and its documented limits.

## Verification observed

* `uv run --locked pytest -q`: 28 passed, including empty legacy dictionary compatibility, two-project isolation, reopening, optional blank fields, invalid or duplicate codes/status/text, stale saves, old-client preservation and orphan rejection, explicit removal, and SQLite trigger-injected failed-write rollback. Existing browser, assistant, backup, activity identity and WBS tests are included.
* With experiment-local `CARGO_HOME`, `RUSTUP_HOME`, and `CARGO_TARGET_DIR`, `cargo test --release --locked --offline --features custom-protocol --manifest-path desktop/src-tauri/Cargo.toml` passed six Rust tests; the corresponding normal release `cargo build` passed. A first command ran all six tests successfully but ended nonzero because a subsequent optional version command had a misspelled path; the test command was repeated successfully.
* `uv run --locked python desktop/native_picker_probe.py` exercised the normal Windows Tauri window and native selector: two synthetic projects received distinct dictionaries, closed and restarted, recovered them, migrated activity links, edited dictionary records, saved and reopened. Existing native-selector, browser-preview and synthetic write-error checks passed. This is automated observation, not founder acceptance.
* `uv run --locked python desktop/assistant_probe.py` and `node tests/assistant_ui_test.cjs` passed synthetic assistant regressions. `uv run --locked ruff check src tests desktop/native_picker_probe.py`, `uv run --locked ruff format --check src tests desktop/native_picker_probe.py`, `uv run --locked mypy`, and `git diff --check` passed. An initial mypy run identified two type errors; they were corrected and the check rerun successfully.

## Limits

Dictionary records refer to editable package codes rather than immutable package identifiers; code changes require an explicit dictionary update. There is no schedule, resource allocation, budget, Logical Framework or reporting implementation. I-012 remains open, as do filesystem races, process isolation, backup/concurrent-writer and power-loss durability limits. No security certification, real-data readiness, cross-platform support or M1-R2 founder acceptance is claimed.
