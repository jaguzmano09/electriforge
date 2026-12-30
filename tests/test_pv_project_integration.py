"""Exercise synthetic PV persistence through the real desktop request boundary."""

import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any, cast

from electriforge.adapters.desktop_protocol import handle_request


class TestSyntheticPvProject(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.first = Path(self.temporary.name) / "first"
        self.second = Path(self.temporary.name) / "second"
        self.first.mkdir()
        self.second.mkdir()
        self.project = {"title": "Synthetic", "objective": "", "scope": "", "exclusions": ""}
        self.created: dict[Path, dict[str, object]] = {}
        for folder in (self.first, self.second):
            self.created[folder] = handle_request(
                {"version": 1, "operation": "create", "folder": str(folder), "project": self.project}
            )
        self.data = {
            "source": "Fictional test set",
            "boundary": "Synthetic building AC boundary",
            "intervals": [
                {
                    "start": "2026-01-01T00:00:00+00:00",
                    "end": "2026-01-01T01:00:00+00:00",
                    "demand_kwh": "2",
                    "generation_kwh": "3",
                }
            ],
        }

    def request(self, folder: Path, operation: str, revision: int) -> dict[str, object]:
        return {
            "version": 1,
            "operation": operation,
            "folder": str(folder),
            "expected_project_id": self.created[folder]["project_id"],
            "expected_revision": revision,
            "pv_data": self.data,
        }

    def test_save_reopen_isolation_and_revision(self) -> None:
        saved = handle_request(self.request(self.first, "synthetic_pv_run", 1))
        self.assertEqual(saved["revision"], 2)
        record = cast(dict[str, Any], saved["record"])
        self.assertEqual(record["source_project_revision"], 1)
        self.assertEqual(record["recorded_project_revision"], 2)
        self.assertEqual(record["result"]["totals"]["self_consumption_kwh"], "2")
        self.assertEqual(record["result"]["totals"]["export_kwh"], "1")
        self.assertEqual(record["input_intervals"], self.data["intervals"])
        reopened = handle_request(self.request(self.first, "synthetic_pv_latest", 2))
        self.assertEqual(reopened["record"], record)
        self.assertIsNone(
            handle_request(self.request(self.second, "synthetic_pv_latest", 1))["record"]
        )
        with self.assertRaisesRegex(ValueError, "changed"):
            handle_request(self.request(self.first, "synthetic_pv_run", 1))
        self.assertEqual(
            handle_request(self.request(self.first, "synthetic_pv_latest", 2))["record"], record
        )
        handle_request(
            {
                "version": 1,
                "operation": "save",
                "folder": str(self.first),
                "project": {**self.project, "title": "Edited"},
                "expected_project_id": self.created[self.first]["project_id"],
                "expected_revision": 2,
            }
        )
        latest = handle_request(self.request(self.first, "synthetic_pv_latest", 3))
        self.assertEqual(latest["revision"], 3)
        self.assertEqual(cast(dict[str, Any], latest["record"])["recorded_project_revision"], 2)

    def test_wrong_identity_invalid_and_transaction_rollback(self) -> None:
        wrong = self.request(self.first, "synthetic_pv_run", 1)
        wrong["expected_project_id"] = self.created[self.second]["project_id"]
        with self.assertRaisesRegex(ValueError, "identity"):
            handle_request(wrong)
        invalid = self.request(self.first, "synthetic_pv_run", 1)
        invalid["pv_data"] = {**self.data, "source": ""}
        with self.assertRaisesRegex(ValueError, "Source"):
            handle_request(invalid)
        handle_request(self.request(self.first, "synthetic_pv_run", 1))
        database = self.first / "electriforge.sqlite3"
        with sqlite3.connect(database) as db:
            db.execute(
                "CREATE TRIGGER reject_pv BEFORE INSERT ON synthetic_pv_balance "
                "BEGIN SELECT RAISE(ABORT, 'synthetic failure'); END"
            )
        with self.assertRaises(sqlite3.IntegrityError):
            handle_request(self.request(self.first, "synthetic_pv_run", 2))
        opened = handle_request({"version": 1, "operation": "open", "folder": str(self.first)})
        self.assertEqual(opened["revision"], 2)
        with sqlite3.connect(database) as db:
            self.assertEqual(
                db.execute("SELECT COUNT(*) FROM synthetic_pv_balance").fetchone()[0], 1
            )

    def test_worker_protocol_and_restart_recovery(self) -> None:
        request = self.request(self.first, "synthetic_pv_run", 1)
        worker = subprocess.run(
            [sys.executable, "-m", "electriforge.desktop_worker"],
            input=json.dumps(request) + "\n",
            capture_output=True,
            text=True,
            check=True,
        )
        response = json.loads(worker.stdout)
        self.assertTrue(response["ok"])
        record_id = response["result"]["record"]["record_id"]
        restarted = subprocess.run(
            [sys.executable, "-m", "electriforge.desktop_worker"],
            input=json.dumps(self.request(self.first, "synthetic_pv_latest", 2)) + "\n",
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertEqual(json.loads(restarted.stdout)["result"]["record"]["record_id"], record_id)


if __name__ == "__main__":
    unittest.main()
