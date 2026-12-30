# Experimental activity dependency evidence 001

Baseline: clean `main` and `origin/main` at `8ce447a82cc1e3648c80b52b9d614055b7e72dbc`. Observed Windows 10 Enterprise 10.0.19045 x64, CPython 3.14.3, uv 0.13.7, Rust/Cargo 1.100.1 and Node 24.19.0. Synthetic projects only; USD 0; no new dependencies, AI model or external service.

## Contract and compatibility

Activity IDs must first be enabled using the existing explicit migration; save a new activity before referring to its ID. Duration lines use `activity ID | estimate | unit`, with units `min`, `h`, or `day`. A blank estimate and blank unit are stored as null, meaning unknown; omission of a duration record also means unknown. An explicit `0` remains a distinct zero estimate. Nonnegative decimal text is stored without float conversion (at most four fractional digits, at most 1,000,000); an estimate and unit must be supplied together. No conversion or calendar interpretation is applied.

Predecessor lines use `predecessor ID | successor ID`. Both IDs must exist, self-links and duplicates are rejected, and a directed cycle prevents saving. The displayed saved order is one deterministic topological order, not a calendar schedule: unrelated activities can be rearranged without violating dependencies. Edits to the graph, estimates, WBS and dictionary share the existing project revision check and SQLite transaction. Omitted new data from an older revision-aware client are preserved; deleting a referenced activity without addressing its duration or links is rejected. Existing projects open with no duration or dependency entries and no automatic inferred data. Historical browser records remain separate; project revisions are not immutable history.

## Observations

* `uv run --locked pytest -q`: 30 passed, including isolated projects, save/reopen, unknown versus zero duration, missing units, negative values, self-links, missing IDs, cycles, stale saves, old-client preservation, rejection of referenced deletion, SQLite-triggered rollback, and synthetic backup/restore of the new records. Existing WBS, dictionary, browser, backup and assistant tests were included.
* With experiment-local `CARGO_HOME`, `RUSTUP_HOME` and `CARGO_TARGET_DIR`, `cargo test --release --locked --offline --features custom-protocol --manifest-path desktop/src-tauri/Cargo.toml` passed six tests and the corresponding normal release `cargo build` passed.
* `uv run --locked python desktop/native_picker_probe.py` exercised the normal Tauri window and native selector on two synthetic projects, retained their WBS and dictionary, migrated activity IDs, saved distinct dependency graphs with unknown and known durations, rejected a cycle visibly, closed normally and reopened after a further restart to verify order and isolation. Existing browser-preview and synthetic write-error observations passed. These are automated agent observations, not founder acceptance.
* `uv run --locked python desktop/assistant_probe.py` and `node tests/assistant_ui_test.cjs` passed synthetic assistant regressions. `uv run --locked ruff check src tests desktop/native_picker_probe.py`, `uv run --locked ruff format --check src tests desktop/native_picker_probe.py`, `uv run --locked mypy` and `git diff --check` passed.

## Before a schedule or critical-path calculation

A separately reviewed specification must define duration provenance and uncertainty, working versus elapsed time, calendars and time zones, availability and exceptions, dependency semantics (including relationship types, lag and lead), milestones and constraints, handling of unknown estimates, resource assumptions, computational method and precision, independently established reference cases and acceptance tolerances. A topological order and a `day` unit alone do not establish any of these. No dates, critical path, resource leveling or approved schedule is calculated here.

I-012 remains open. Process isolation, filesystem races, backup with concurrent writers, power-loss durability, accessibility, other platforms and real-data readiness remain unverified. M1-R2 remains experimental and unaccepted.
