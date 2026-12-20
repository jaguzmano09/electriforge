"""Measure synthetic digest workload on Windows; not a production benchmark."""

import json
import os
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from typing import Any

from measure_warm import LOCAL, ROOT, free_port, snapshot
from playwright.sync_api import expect, sync_playwright


def run(candidate: str) -> dict[str, Any]:
    root = LOCAL / f"active-20261220-{candidate}"
    if not (root / "sample.txt").is_file() or (root / "result.json").exists():
        raise ValueError(f"Fresh fixture required: {root}")
    port = free_port()
    endpoint = f"http://127.0.0.1:{port}"
    env = os.environ.copy()
    env.update(EF_EXPERIMENT_ROOT=str(root), EF_EXPERIMENT_PYTHON=sys.executable)
    if candidate == "electron":
        args = [
            str(LOCAL / "node_modules/electron/dist/electron.exe"),
            f"--remote-debugging-port={port}",
            str(ROOT / "experiments/desktop/electron/main.cjs"),
        ]
    else:
        env.update(
            EF_EXPERIMENT_WORKER=str(ROOT / "experiments/desktop/shared/worker.py"),
            WEBVIEW2_USER_DATA_FOLDER=str(LOCAL / "active-webview2"),
            WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS=f"--remote-debugging-port={port}",
        )
        args = [str(LOCAL / "tauri-target/release/electriforge-desktop-experiment.exe")]
    proc = subprocess.Popen(
        args,
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        creationflags=subprocess.CREATE_NO_WINDOW,
    )
    samples: list[dict[str, Any]] = []
    errors: list[str] = []
    stop = threading.Event()

    def collect() -> None:
        while not stop.is_set():
            try:
                item = snapshot(proc.pid)
                samples.append(item)
            except Exception as exc:
                errors.append(f"{type(exc).__name__}: {exc}")
            stop.wait(0.5)

    try:
        for _ in range(120):
            if proc.poll() is not None:
                raise RuntimeError(f"Application exited {proc.returncode}")
            try:
                with urllib.request.urlopen(f"{endpoint}/json/version", timeout=1):
                    break
            except (urllib.error.URLError, OSError):
                time.sleep(0.25)
        else:
            raise TimeoutError("Debug endpoint unavailable")
        with sync_playwright() as playwright:
            browser = playwright.chromium.connect_over_cdp(endpoint)
            page = browser.contexts[0].pages[0]
            expect(page.locator("#output")).to_contain_text("item-099.txt", timeout=20000)
            thread = threading.Thread(target=collect)
            thread.start()
            try:
                page.get_by_role("button", name="Start digest").click()
                expect(page.locator("#status")).to_have_text("done", timeout=20000)
            finally:
                stop.set()
                thread.join(timeout=15)
            if thread.is_alive():
                raise RuntimeError("Snapshot thread did not stop")
            page.get_by_role("button", name="Close experiment").click(no_wait_after=True)
            browser.close()
        proc.wait(timeout=15)
        if proc.returncode != 0 or not (root / "result.json").is_file():
            raise RuntimeError("Experiment failed to produce result or exit cleanly")
        return {
            "candidate": candidate,
            "samples": samples,
            "snapshot_errors": errors,
            "result_created": True,
            "exit_code": proc.returncode,
        }
    finally:
        if proc.poll() is None:
            proc.terminate()
            proc.wait(timeout=10)


def main() -> None:
    results = []
    for candidate in ("electron", "tauri"):
        try:
            results.append(run(candidate))
        except Exception as exc:
            results.append({"candidate": candidate, "error": f"{type(exc).__name__}: {exc}"})
    path = LOCAL / "active-observations-20261220.json"
    path.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(
        json.dumps(
            [
                {
                    "candidate": x["candidate"],
                    "samples": len(x.get("samples", [])),
                    "error": x.get("error"),
                    "snapshot_errors": x.get("snapshot_errors"),
                }
                for x in results
            ],
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
