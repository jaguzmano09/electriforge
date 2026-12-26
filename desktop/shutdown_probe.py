"""Observe desktop shutdown during a blocked synthetic SQLite read on Windows."""

import ctypes
import json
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
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
kernel32.OpenProcess.restype = wintypes.HANDLE
kernel32.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
kernel32.WaitForSingleObject.restype = wintypes.DWORD
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]


def children(pid: int) -> list[dict[str, object]]:
    script = f"Get-CimInstance Win32_Process -Filter 'ParentProcessId={pid}' | Select-Object ProcessId,Name | ConvertTo-Json -Compress"
    result = subprocess.run(
        ["powershell.exe", "-NoProfile", "-Command", script],
        capture_output=True,
        text=True,
        check=True,
        timeout=10,
    )
    if not result.stdout.strip():
        return []
    data = json.loads(result.stdout)
    return data if isinstance(data, list) else [data]


def process_state(handle: int) -> str:
    result = kernel32.WaitForSingleObject(handle, 0)
    return {0: "exited", 258: "alive"}.get(result, f"unknown:{result}")


def main() -> None:
    base = Path(tempfile.mkdtemp(prefix="desktop-shutdown-", dir=LOCAL))
    results = []
    with sync_playwright() as playwright:
        for mode in ("normal", "forced"):
            folder = base / mode
            folder.mkdir()
            expected = Project(f"Synthetic {mode}", "Preserved", "Scope", "")
            create_in_folder(folder, expected)
            database = sqlite3.connect(folder / "electriforge.sqlite3", timeout=2)
            database.execute("BEGIN EXCLUSIVE")
            with socket.socket() as sock:
                sock.bind(("127.0.0.1", 0))
                port = sock.getsockname()[1]
            endpoint = f"http://127.0.0.1:{port}"
            env = os.environ.copy()
            env["WEBVIEW2_USER_DATA_FOLDER"] = str(base / f"webview-{mode}")
            env["WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS"] = f"--remote-debugging-port={port}"
            proc = subprocess.Popen(
                [str(LOCAL / "tauri-target/release/electriforge-workspace-experiment.exe")], env=env
            )
            handles: list[tuple[str, str, int, int]] = []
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
                browser = playwright.chromium.connect_over_cdp(endpoint)
                page = browser.contexts[0].pages[0]
                expect(page.locator("#choose")).to_be_visible(timeout=20000)
                page.wait_for_load_state("load")
                select_native(page, proc.pid, folder)
                page.locator("#open").click()
                expect(page.locator("#status")).to_have_text("Working...", timeout=5000)
                page.locator("#title").fill("Responsive while blocked")
                expect(page.locator("#title")).to_have_value("Responsive while blocked")
                direct = children(proc.pid)
                if not direct:
                    raise RuntimeError("No direct worker observed while database was locked")
                all_processes = [(child, "direct") for child in direct]
                for child in direct:
                    all_processes.extend(
                        (grandchild, "grandchild")
                        for grandchild in children(int(str(child["ProcessId"])))
                    )
                for child, relation in all_processes:
                    handle = kernel32.OpenProcess(0x00100000, False, int(str(child["ProcessId"])))
                    if handle:
                        handles.append(
                            (str(child["Name"]), relation, int(str(child["ProcessId"])), handle)
                        )
                python_processes = [
                    (relation, pid)
                    for name, relation, pid, _ in handles
                    if name.lower() == "python.exe"
                ]
                assert any(relation == "direct" for relation, _ in python_processes)
                assert any(relation == "grandchild" for relation, _ in python_processes)
                browser.close()
                if mode == "normal":
                    windows: list[int] = []

                    @CALLBACK  # type: ignore[untyped-decorator]
                    def find_window(handle: int, _param: int) -> bool:
                        pid = wintypes.DWORD()
                        user32.GetWindowThreadProcessId(handle, ctypes.byref(pid))
                        title = ctypes.create_unicode_buffer(512)
                        user32.GetWindowTextW(handle, title, 512)
                        if (
                            pid.value == proc.pid
                            and title.value == "ElectriForge Experimental Workspace"
                        ):
                            windows.append(handle)
                        return True

                    user32.EnumWindows(find_window, 0)
                    if len(windows) != 1:
                        raise RuntimeError("Desktop window not uniquely identified")
                    user32.PostMessageW(windows[0], 0x0010, 0, 0)
                else:
                    proc.kill()
                try:
                    proc.wait(timeout=5)
                    desktop_exited = True
                except subprocess.TimeoutExpired:
                    desktop_exited = False
                    proc.kill()
                    proc.wait(timeout=10)
                time.sleep(1)
                shortly = [
                    {"name": name, "relation": relation, "pid": pid, "state": process_state(handle)}
                    for name, relation, pid, handle in handles
                ]
                time.sleep(11)
                later = [
                    {"name": name, "relation": relation, "pid": pid, "state": process_state(handle)}
                    for name, relation, pid, handle in handles
                ]
                database.rollback()
                database.close()
                time.sleep(3)
                after_release = [
                    {"name": name, "relation": relation, "pid": pid, "state": process_state(handle)}
                    for name, relation, pid, handle in handles
                ]
                intact = open_in_folder(folder)[1] == expected
                results.append(
                    {
                        "mode": mode,
                        "desktop_pid": proc.pid,
                        "desktop_exited_within_5s": desktop_exited,
                        "desktop_exit_code": proc.returncode,
                        "ui_responsive_while_blocked": True,
                        "observed_children_after_1s": shortly,
                        "observed_children_after_12s": later,
                        "observed_children_3s_after_lock_release": after_release,
                        "saved_project_intact": intact,
                    }
                )
                assert desktop_exited and intact
                assert all(
                    item["state"] == "exited"
                    for item in shortly
                    if item["name"].lower() == "python.exe"
                )
            finally:
                database.close()
                for _, _, _, handle in handles:
                    kernel32.CloseHandle(handle)
                if proc.poll() is None:
                    proc.kill()
                    proc.wait(timeout=10)
    output = LOCAL / "shutdown-observations.json"
    output.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
