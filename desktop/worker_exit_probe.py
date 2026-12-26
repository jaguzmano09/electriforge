"""Terminate only the observed synthetic worker and inspect the desktop error."""

import os
import socket
import sqlite3
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

from native_picker_probe import select_native
from playwright.sync_api import expect, sync_playwright
from shutdown_probe import children

from electriforge.adapters.project_folder import create_in_folder, open_in_folder
from electriforge.domain.workspace import Project

ROOT = Path(__file__).resolve().parents[1]
LOCAL = ROOT / ".desktop-eval-local"


def main() -> None:
    base = Path(tempfile.mkdtemp(prefix="desktop-worker-exit-", dir=LOCAL))
    folder = base / "project"
    folder.mkdir()
    expected = Project("Synthetic", "Preserved", "Scope", "")
    create_in_folder(folder, expected)
    lock = sqlite3.connect(folder / "electriforge.sqlite3", timeout=2)
    lock.execute("BEGIN EXCLUSIVE")
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    endpoint = f"http://127.0.0.1:{port}"
    env = os.environ.copy()
    env["WEBVIEW2_USER_DATA_FOLDER"] = str(base / "webview")
    env["WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS"] = f"--remote-debugging-port={port}"
    proc = subprocess.Popen(
        [str(LOCAL / "tauri-target/release/electriforge-workspace-experiment.exe")], env=env
    )
    try:
        for _ in range(120):
            if proc.poll() is not None:
                raise RuntimeError(f"Desktop exited {proc.returncode}")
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
            expect(page.locator("#choose")).to_be_visible(timeout=20000)
            page.wait_for_load_state("load")
            select_native(page, proc.pid, folder)
            page.locator("#open").click()
            expect(page.locator("#status")).to_have_text("Working...", timeout=5000)
            workers = [
                item for item in children(proc.pid) if str(item["Name"]).lower() == "python.exe"
            ]
            if len(workers) != 1:
                raise RuntimeError(f"Expected one direct Python worker, observed {workers}")
            worker_pid = int(str(workers[0]["ProcessId"]))
            os.kill(worker_pid, 9)
            expect(page.locator("#status")).to_contain_text("Project worker failed", timeout=10000)
            page.locator("#title").fill("Still responsive")
            expect(page.locator("#title")).to_have_value("Still responsive")
            print(f"Desktop PID {proc.pid}; terminated direct worker PID {worker_pid}")
            print("Observed UI error:", page.locator("#status").inner_text())
            browser.close()
        lock.rollback()
        lock.close()
        assert open_in_folder(folder)[1] == expected
        print("PASS: UI remained responsive and saved synthetic project was preserved")
    finally:
        lock.close()
        if proc.poll() is None:
            proc.kill()
            proc.wait(timeout=10)


if __name__ == "__main__":
    main()
