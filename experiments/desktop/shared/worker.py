"""Synthetic, local-only worker for the desktop framework comparison.

Protocol: JSON objects, one per line, over stdin/stdout. The root must be a
disposable synthetic fixture. This experiment is not a production security
boundary and does not expose general filesystem or process capabilities.
"""

import hashlib
import json
import sys
import threading
import time
from pathlib import Path
from typing import Any


class Worker:
    def __init__(self, root: Path) -> None:
        self.root = root.resolve(strict=True)
        if not self.root.is_dir():
            raise ValueError("Fixture root must be an existing directory")
        self.lock = threading.Lock()
        self.output_lock = threading.Lock()
        self.cancelled = False
        self.running = False
        self.job: threading.Thread | None = None

    def emit(self, event: dict[str, object]) -> None:
        with self.output_lock:
            print(json.dumps(event, ensure_ascii=True), flush=True)

    def start(self, request_id: str) -> None:
        with self.lock:
            if self.running:
                self.emit({"id": request_id, "status": "error", "error": "job_in_progress"})
                return
            self.cancelled = False
            self.running = True
            self.job = threading.Thread(target=self.run, args=(request_id,))
            self.job.start()

    def run(self, request_id: str) -> None:
        terminal_event: dict[str, object] = {"id": request_id, "status": "cancelled"}
        try:
            sample = self.root / "sample.txt"
            if sample.is_symlink() or sample.resolve(strict=True).parent != self.root:
                raise ValueError("invalid_fixture")
            data = sample.read_bytes()
            if len(data) != 8192:
                raise ValueError("invalid_fixture")
            for index in range(10):
                time.sleep(0.5)
                with self.lock:
                    if self.cancelled:
                        return
                self.emit({"id": request_id, "status": "progress", "value": (index + 1) * 10})
            digest = hashlib.sha256(data).hexdigest()
            with self.lock:
                if self.cancelled:
                    return
                result = self.root / "result.json"
                if result.exists() or result.is_symlink():
                    raise ValueError("result_exists")
                with result.open("x", encoding="utf-8", newline="\n") as stream:
                    json.dump({"sha256": digest}, stream)
                terminal_event = {"id": request_id, "status": "done", "sha256": digest}
        except (OSError, ValueError) as exc:
            terminal_event = {"id": request_id, "status": "error", "error": str(exc)}
        finally:
            with self.lock:
                self.running = False
            self.emit(terminal_event)

    def request(self, message: Any) -> None:
        if not isinstance(message, dict) or message.get("version") != 1:
            self.emit({"status": "error", "error": "invalid_request"})
            return
        request_id = message.get("id")
        if not isinstance(request_id, str) or not request_id:
            self.emit({"status": "error", "error": "invalid_request"})
            return
        action = message.get("action")
        if action == "start":
            self.start(request_id)
        elif action == "cancel":
            with self.lock:
                active = self.running
                if active:
                    self.cancelled = True
            self.emit({"id": request_id, "status": "cancel_requested" if active else "idle"})
        elif action == "list":
            files = self.root / "files"
            if files.is_symlink() or files.resolve(strict=True).parent != self.root:
                self.emit({"id": request_id, "status": "error", "error": "invalid_fixture"})
            else:
                names = sorted(
                    p.name for p in files.iterdir() if p.is_file() and not p.is_symlink()
                )
                self.emit({"id": request_id, "status": "listed", "files": names})
        elif action in {"sample", "result"}:
            path = self.root / ("sample.txt" if action == "sample" else "result.json")
            if path.is_symlink() or path.resolve(strict=True).parent != self.root:
                self.emit({"id": request_id, "status": "error", "error": "invalid_fixture"})
            else:
                self.emit({"id": request_id, "status": action, "text": path.read_text("utf-8")})
        else:
            self.emit({"id": request_id, "status": "error", "error": "unknown_action"})


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: worker.py SYNTHETIC_FIXTURE_ROOT")
    worker = Worker(Path(sys.argv[1]))
    worker.emit({"version": 1, "status": "ready"})
    try:
        for line in sys.stdin:
            try:
                worker.request(json.loads(line))
            except (ValueError, OSError):
                worker.emit({"status": "error", "error": "invalid_request"})
    finally:
        with worker.lock:
            worker.cancelled = True
        if worker.job is not None:
            worker.job.join(timeout=5)


if __name__ == "__main__":
    main()
