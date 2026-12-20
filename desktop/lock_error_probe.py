"""Observe a real SQLite lock error in the synthetic desktop UI on Windows."""

import ctypes
import os
import socket
import sqlite3
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from ctypes import wintypes
from pathlib import Path

from native_picker_probe import CALLBACK, select_native, user32
from playwright.sync_api import expect, sync_playwright

from electriforge.adapters.project_folder import create_in_folder, open_in_folder
from electriforge.domain.workspace import Project

ROOT = Path(__file__).resolve().parents[1]
LOCAL = ROOT / ".desktop-eval-local"


def main() -> None:
    base = Path(tempfile.mkdtemp(prefix="desktop-lock-error-", dir=LOCAL))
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
            page.locator("#title").fill("Responsive")
            expect(page.locator("#title")).to_have_value("Responsive")
            expect(page.locator("#status")).to_contain_text("locked", timeout=20000)
            print("Observed UI error:", page.locator("#status").inner_text())
            page.locator("#title").fill("Still responsive")
            expect(page.locator("#title")).to_have_value("Still responsive")
            browser.close()
        windows: list[int] = []

        @CALLBACK  # type: ignore[untyped-decorator]
        def find_window(handle: int, _param: int) -> bool:
            pid = wintypes.DWORD()
            user32.GetWindowThreadProcessId(handle, ctypes.byref(pid))
            title = ctypes.create_unicode_buffer(512)
            user32.GetWindowTextW(handle, title, 512)
            if pid.value == proc.pid and title.value == "ElectriForge Experimental Workspace":
                windows.append(handle)
            return True

        user32.EnumWindows(find_window, 0)
        if len(windows) != 1:
            raise RuntimeError("Desktop window not uniquely identified")
        user32.PostMessageW(windows[0], 0x0010, 0, 0)
        proc.wait(timeout=10)
        if proc.returncode != 0:
            raise RuntimeError(f"Desktop exited {proc.returncode}")
        lock.rollback()
        lock.close()
        assert open_in_folder(folder)[1] == expected
        print("PASS: locked database error shown, UI responsive and saved project preserved")
    finally:
        lock.close()
        if proc.poll() is None:
            proc.kill()
            proc.wait(timeout=10)


if __name__ == "__main__":
    main()
