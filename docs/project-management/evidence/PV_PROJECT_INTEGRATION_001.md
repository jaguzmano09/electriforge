# Experimental synthetic PV project integration — evidence 001

Baseline: `de442f80e8b693c2cd3b462752a413436ea24ab2`. The founder authorized continuing the bounded synthetic AC balance into a project workflow. Scope is experimental; no real project data, model, external service, installation, or expenditure.

## Implementation

The existing version-1 desktop request boundary offers synthetic balance creation and latest-record review for an explicitly selected folder project. Save requires a matching project ID and revision. A SQLite transaction records a generated record ID, project ID, input revision, recorded revision, UTC creation time, user-declared synthetic source and AC meter boundary, fixed model assumptions, original UTC interval inputs in kWh, method version, per-interval results, totals, and an experimental validation status. It increments the project revision atomically; stale saves fail. Up to 50 intervals per run and 100 records per project are allowed. Latest review returns the newest stored record; other records are retained in the database but the current UI does not browse them. The interface warns if the project changed after recording and displays record details as text, not HTML. It refuses calculation while project form changes are unsaved.

Inputs are supplied generation and demand energy, never generated PV output. The computation assumes a single AC meter boundary, no battery, curtailment or export cap, and contiguous timezone-aware UTC intervals. Source and boundary are user declarations, not independently authenticated measurements. The source-project revision and recorded-project revision are concurrency/provenance labels, not an immutable snapshot or a durable approval. Any subsequent cooperating project revision flags a prior record for review. Inputs, results and metadata are not a validated engineering design.

## Actual checks in the current executor

Environment: Linux 6.18.64 x86_64, CPython 3.12.16, Node v24.24.0. A temporary working copy of the relevant original repository files, not a full checkout, was used.

- `PYTHONPATH=src python -m unittest discover -s tests -p 'test_pv*.py' -v`: **7 tests passed**, including four prior analytical tests, project isolation, persisted inputs/results, subsequent revision, stale requests, invalid data, failure-triggered rollback, and separate Python worker process/restart recovery.
- `node tests/pv_ui_test.cjs`: passed using transport/DOM doubles; exercises input parsing, project revision, stale results, input edit during a request and project switching.
- `node tests/assistant_ui_test.cjs`: passed the existing UI-double assistant regression.
- `node --check desktop/ui/app.js` and `python -m compileall -q src tests`: passed.

These checks do not establish native Tauri behavior or real-data safety. Rust/Cargo, the Windows host and the full locked repository environment were unavailable. No Rust compilation, Windows/native UI probe, full pytest suite, Ruff, mypy, offline or security verification was executed here. Before accepting the change, reproduce the locked checks and synthetic desktop scenario on the Windows development host, including project switching, stale reads, worker failure and backup/restore of a project containing a saved result. I-012, process/filesystem races, backup concurrency, power-loss durability, real-data restrictions, and M1-R2 acceptance remain open.

The record is stored in SQLite and follows existing project backup scope, but no backup/restore test of this new record was performed in this executor. No automatic update, approval, or invalidation of a prior output occurs; the UI flags an outdated record on explicit review. No claim of legal, scientific, professional or regulatory compliance is made.
