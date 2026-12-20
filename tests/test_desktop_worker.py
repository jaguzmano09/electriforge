"""Exercise the common synthetic worker without either desktop framework."""

import importlib.util
import json
import subprocess
import sys
from pathlib import Path
from typing import IO, Any

BASE = Path(__file__).resolve().parents[1] / "experiments" / "desktop" / "shared"


def read_event(stream: IO[str]) -> dict[str, Any]:
    line = stream.readline()
    assert line, "Worker exited before sending an event"
    return json.loads(line)  # type: ignore[no-any-return]


def test_synthetic_worker_cancellation_failure_and_recovery(tmp_path: Path) -> None:
    spec = importlib.util.spec_from_file_location("fixture_generator", BASE / "prepare_fixture.py")
    assert spec is not None and spec.loader is not None
    generator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(generator)
    root = tmp_path / "fixture"
    manifest = generator.create_fixture(root)
    proc = subprocess.Popen(
        [sys.executable, str(BASE / "worker.py"), str(root)],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    assert proc.stdin is not None and proc.stdout is not None
    try:
        assert read_event(proc.stdout)["status"] == "ready"
        proc.stdin.write('{"version":1,"id":"bad","action":"../../outside"}\n')
        proc.stdin.flush()
        assert read_event(proc.stdout)["error"] == "unknown_action"
        proc.stdin.write('{"version":1,"id":"list","action":"list"}\n')
        proc.stdin.flush()
        assert len(read_event(proc.stdout)["files"]) == 100
        proc.stdin.write('{"version":1,"id":"sample","action":"sample"}\n')
        proc.stdin.flush()
        assert read_event(proc.stdout)["text"].startswith("Synthetic ElectriForge")
        proc.stdin.write('{"version":1,"id":"first","action":"start"}\n')
        proc.stdin.write('{"version":1,"id":"cancel","action":"cancel"}\n')
        proc.stdin.flush()
        statuses = set()
        while "cancelled" not in statuses or "cancel_requested" not in statuses:
            statuses.add(read_event(proc.stdout)["status"])
        assert not (root / "result.json").exists()
        proc.stdin.write('{"version":1,"id":"next","action":"start"}\n')
        proc.stdin.flush()
        while True:
            event = read_event(proc.stdout)
            if event["status"] == "done":
                break
            assert event["status"] == "progress"
        assert event["sha256"] == manifest["sample_sha256"]
        assert json.loads((root / "result.json").read_text())["sha256"] == event["sha256"]
        proc.stdin.write('{"version":1,"id":"result","action":"result"}\n')
        proc.stdin.flush()
        assert json.loads(read_event(proc.stdout)["text"])["sha256"] == event["sha256"]
    finally:
        proc.stdin.close()
        proc.wait(timeout=10)
        proc.stdout.close()
        if proc.stderr is not None:
            proc.stderr.close()
    assert proc.returncode == 0
