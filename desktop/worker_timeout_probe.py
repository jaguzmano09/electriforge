"""Pause a synthetic worker's threads and observe the normal desktop timeout."""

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

from native_picker_probe import select_native
from playwright.sync_api import expect, sync_playwright
from shutdown_probe import children

from electriforge.adapters.project_folder import create_in_folder, open_in_folder
from electriforge.domain.workspace import Project

ROOT = Path(__file__).resolve().parents[1]
LOCAL = ROOT / ".desktop-eval-local"
kernel = ctypes.WinDLL("kernel32", use_last_error=True)


class ThreadEntry(ctypes.Structure):
    _fields_ = [
        ("size", wintypes.DWORD),
        ("usage", wintypes.DWORD),
        ("thread_id", wintypes.DWORD),
        ("owner_pid", wintypes.DWORD),
        ("base_priority", wintypes.LONG),
        ("delta_priority", wintypes.LONG),
        ("flags", wintypes.DWORD),
    ]


kernel.CreateToolhelp32Snapshot.argtypes = [wintypes.DWORD, wintypes.DWORD]
kernel.CreateToolhelp32Snapshot.restype = wintypes.HANDLE
kernel.Thread32First.argtypes = [wintypes.HANDLE, ctypes.POINTER(ThreadEntry)]
kernel.Thread32Next.argtypes = [wintypes.HANDLE, ctypes.POINTER(ThreadEntry)]
kernel.OpenThread.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
kernel.OpenThread.restype = wintypes.HANDLE
kernel.SuspendThread.argtypes = [wintypes.HANDLE]
kernel.SuspendThread.restype = wintypes.DWORD
kernel.ResumeThread.argtypes = [wintypes.HANDLE]
kernel.CloseHandle.argtypes = [wintypes.HANDLE]


def suspend_threads(pid: int) -> list[int]:
    snapshot = kernel.CreateToolhelp32Snapshot(4, 0)
    if snapshot == ctypes.c_void_p(-1).value:
        raise ctypes.WinError(ctypes.get_last_error())
    handles: list[int] = []
    try:
        entry = ThreadEntry()
        entry.size = ctypes.sizeof(entry)
        found = kernel.Thread32First(snapshot, ctypes.byref(entry))
        while found:
            if entry.owner_pid == pid:
                handle = kernel.OpenThread(2, False, entry.thread_id)
                if not handle:
                    raise ctypes.WinError(ctypes.get_last_error())
                if kernel.SuspendThread(handle) == 0xFFFFFFFF:
                    kernel.CloseHandle(handle)
                    raise ctypes.WinError(ctypes.get_last_error())
                handles.append(handle)
            found = kernel.Thread32Next(snapshot, ctypes.byref(entry))
        if not handles:
            raise RuntimeError("No worker threads were suspended")
        return handles
    except Exception:
        for handle in handles:
            kernel.ResumeThread(handle)
            kernel.CloseHandle(handle)
        raise
    finally:
        kernel.CloseHandle(snapshot)


def main() -> None:
    base = Path(tempfile.mkdtemp(prefix="desktop-timeout-", dir=LOCAL))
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
    handles: list[int] = []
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
            select_native(page, proc.pid, folder)
            page.locator("#open").click()
            expect(page.locator("#status")).to_have_text("Working...", timeout=5000)
            workers = [x for x in children(proc.pid) if str(x["Name"]).lower() == "python.exe"]
            if len(workers) != 1:
                raise RuntimeError(f"Expected one worker, observed {workers}")
            worker_pid = int(str(workers[0]["ProcessId"]))
            descendants = [
                x for x in children(worker_pid) if str(x["Name"]).lower() == "python.exe"
            ]
            if len(descendants) != 1:
                raise RuntimeError(f"Expected one descendant, observed {descendants}")
            descendant_pid = int(str(descendants[0]["ProcessId"]))
            handles = suspend_threads(descendant_pid)
            page.locator("#title").fill("Responsive during timeout")
            expect(page.locator("#status")).to_contain_text(
                "Project worker timed out", timeout=20000
            )
            page.locator("#title").fill("Responsive after timeout")
            print(
                f"Desktop PID {proc.pid}; direct worker {worker_pid}; paused descendant {descendant_pid}"
            )
            print("Observed UI error:", page.locator("#status").inner_text())
            browser.close()
        lock.rollback()
        lock.close()
        assert open_in_folder(folder)[1] == expected
        print("PASS: timeout displayed, UI responsive, saved synthetic project preserved")
    finally:
        for handle in handles:
            kernel.ResumeThread(handle)
            kernel.CloseHandle(handle)
        lock.close()
        if proc.poll() is None:
            proc.kill()
            proc.wait(timeout=10)


if __name__ == "__main__":
    main()
