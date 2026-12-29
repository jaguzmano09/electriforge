# Data integrity and recovery evidence 001

Baseline: clean `main` and origin at `d35915dcafd6e96371ddfe3e402e6746da5dd085`. Windows 10 Enterprise 10.0.19045 x64; CPython 3.14.3; uv 0.13.7; Rust/Cargo 1.100.1; Node 24.19.0. Synthetic projects only; no monetary expenditure.

`uv run --locked pytest` passed 23 tests. A stale browser definition POST returns HTTP 409 with the escaped submitted draft and current saved fields shown separately; the original remains unchanged, and an explicit subsequent save is revision checked again. The draft is held only in the returned page: navigating away or refreshing may lose it. Backup tests cover a synthetic binary file and a database-referenced attachment, successful new-folder restoration, existing-destination rejection, incomplete/modified archives, missing attachment, invalid database and simulated copy failure. The first restore test failed with Windows error 5 because the SQLite integrity-check connection had not been closed before renaming; the connection was explicitly closed and the tests were rerun successfully.

`cargo test --release --locked --offline --features custom-protocol --manifest-path desktop/src-tauri/Cargo.toml` passed six tests, including expiration of a registered but unstarted assistant request, preservation of a running slot, and a fresh state on restart. `uv run --locked python desktop/slot_recovery_probe.py` used the normal Tauri build: an unstarted registration expired after five seconds, a new registration succeeded, the old request was rejected as cancelled, and subsequent cancellation and registration succeeded. This simulated an abandoned registration; it did not actually destroy a webview during the interval. `desktop/assistant_probe.py` passed the existing synthetic proposal review, cancellation and isolation flow; Node UI doubles, Ruff, mypy and `git diff --check` passed. Historical browser preview remains unchanged.

## Backup and restore usage

Close ElectriForge and all other writers first. For synthetic folder projects only:

```text
uv run --locked python -m electriforge.adapters.project_backup backup PROJECT_FOLDER NEW_BACKUP.zip
uv run --locked python -m electriforge.adapters.project_backup restore NEW_BACKUP.zip NEW_RESTORE_FOLDER
```

The command currently refuses non-Windows systems, and the destination must not already exist; the backup must be outside the source. The archive includes regular project files, a checksum manifest and the database. Creation and restore check SQLite `integrity_check`, project marker identity, archived file hashes, and the existence, sizes and SHA-256 values of database-referenced attachments. SQLite WAL/journal files, symlinks and junctions are refused. Total archive content is limited to 100 MiB. Failed copies may leave a clearly named `.partial` file or `.electriforge-restore-*` directory for user inspection; they are not published as the requested destination and are not automatically deleted. The caller must use a trusted parent directory and ensure all writers stay closed throughout the operation.

Checksums detect accidental corruption, not an adversary able to alter both data and manifest. Snapshot consistency under concurrent writers, filesystem race attacks, crashes or power loss, hostile archive metadata, atomic rename on every platform, cross-platform restore, disk-full behavior beyond simulated copy failure, and long-term backup retention are not established. Restores retain project identity and are not synchronized replicas. No real project data is authorized.

The five-second unstarted-slot expiry is evaluated on the next begin/start request, not by a background timer. It does not terminate a running request or solve I-012; request cancellation and existing process-tree limitations remain. No durable approval ledger, complete process/filesystem isolation, production readiness or founder milestone acceptance is claimed.
