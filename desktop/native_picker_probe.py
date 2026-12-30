"""Windows-only native folder dialog probe using disposable synthetic projects."""

import ctypes
import json
import os
import socket
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from ctypes import wintypes
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

from electriforge.web import create_app

ROOT = Path(__file__).resolve().parents[1]
LOCAL = ROOT / ".desktop-eval-local"
user32 = ctypes.WinDLL("user32", use_last_error=True)
CALLBACK = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
user32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user32.GetClassNameW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user32.SendMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.SendMessageW.restype = wintypes.LPARAM


def select_native(page: object, desktop_pid: int, folder: Path) -> None:
    # Playwright click triggers the real dialog. Native messages target only its identified child.
    page.locator("#choose").click(no_wait_after=True)  # type: ignore[attr-defined]
    for _ in range(40):
        query = subprocess.run(
            [
                "powershell.exe",
                "-NoProfile",
                "-Command",
                f"Get-CimInstance Win32_Process -Filter 'ParentProcessId={desktop_pid}' | Where-Object {{$_.Name -eq 'powershell.exe'}} | Select-Object -ExpandProperty ProcessId",
            ],
            capture_output=True,
            text=True,
            timeout=10,
            check=True,
        )
        ids = {int(line) for line in query.stdout.splitlines() if line.strip().isdigit()}
        found: list[int] = []

        @CALLBACK  # type: ignore[untyped-decorator]
        def window(handle: int, _param: int) -> bool:
            pid = wintypes.DWORD()
            user32.GetWindowThreadProcessId(handle, ctypes.byref(pid))
            title = ctypes.create_unicode_buffer(512)
            user32.GetWindowTextW(handle, title, 512)
            if pid.value in ids and title.value == "Browse For Folder":
                found.append(handle)
            return True

        user32.EnumWindows(window, 0)
        if found:
            break
        time.sleep(0.25)
    else:
        raise TimeoutError("No dialog belonging to this desktop process")
    controls: list[tuple[int, str, str]] = []

    @CALLBACK  # type: ignore[untyped-decorator]
    def child(handle: int, _param: int) -> bool:
        name, klass = ctypes.create_unicode_buffer(512), ctypes.create_unicode_buffer(512)
        user32.GetWindowTextW(handle, name, 512)
        user32.GetClassNameW(handle, klass, 512)
        controls.append((handle, klass.value, name.value))
        return True

    user32.EnumChildWindows(found[0], child, 0)
    edits = [h for h, klass, _ in controls if klass == "Edit"]
    buttons = [h for h, klass, name in controls if klass == "Button" and name == "OK"]
    if len(edits) != 1 or len(buttons) != 1:
        raise RuntimeError("Native dialog controls were ambiguous")
    buffer = ctypes.create_unicode_buffer(str(folder))
    if not user32.SendMessageW(edits[0], 0x000C, 0, ctypes.cast(buffer, ctypes.c_void_p).value):
        raise RuntimeError("Could not set native folder path")
    user32.PostMessageW(buttons[0], 0x00F5, 0, 0)
    expect(page.locator("#folder")).to_contain_text(folder.name, timeout=20000)  # type: ignore[attr-defined]


def main() -> None:
    base = Path(tempfile.mkdtemp(prefix="native-picker-review-", dir=LOCAL))
    folders = [base / "project-one", base / "project-two"]
    for folder in folders:
        folder.mkdir()
    failure_folder = base / "write-failure"
    failure_folder.mkdir()
    (failure_folder / ".electriforge-project.json.tmp").mkdir()
    large_folder = base / "large-response"
    large_folder.mkdir()
    browser_folder = base / "browser-only"
    browser_client = create_app(browser_folder, testing=True).test_client()
    browser_client.get("/")
    with browser_client.session_transaction() as session:
        browser_csrf = session["csrf_token"]
    created = browser_client.post(
        "/projects", data={"csrf_token": browser_csrf, "title": "Synthetic browser workspace"}
    )
    browser_id = created.headers["Location"].rsplit("/", 1)[-1]
    for details in ("Browser-only first", "Browser-only conflict"):
        browser_client.post(
            f"/projects/{browser_id}/activities",
            data={"csrf_token": browser_csrf, "title": "Same title", "details": details},
        )
    env = os.environ.copy()
    executable = LOCAL / "tauri-target/release/electriforge-workspace-experiment.exe"
    saved_ids: dict[int, tuple[str, str]] = {}
    with sync_playwright() as playwright:
        for run in (1, 2, 3):
            with socket.socket() as probe:
                probe.bind(("127.0.0.1", 0))
                port = probe.getsockname()[1]
            endpoint = f"http://127.0.0.1:{port}"
            env["WEBVIEW2_USER_DATA_FOLDER"] = str(base / f"webview-{run}")
            env["WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS"] = f"--remote-debugging-port={port}"
            proc = subprocess.Popen([str(executable)], env=env)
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
                    raise TimeoutError("Desktop debug endpoint unavailable")
                browser = playwright.chromium.connect_over_cdp(endpoint)
                page = browser.contexts[0].pages[0]
                expect(page.locator("#choose")).to_be_visible(timeout=20000)
                for index, folder in enumerate(folders):
                    select_native(page, proc.pid, folder)
                    if run == 1:
                        for field, value in {
                            "title": f"Synthetic {index}",
                            "objective": f"Objective {index}",
                            "scope": "Synthetic scope",
                            "exclusions": "Synthetic exclusions",
                        }.items():
                            page.locator(f"#{field}").fill(value)
                        page.locator("#create").click()
                        expect(page.locator("#status")).to_have_text(
                            "Project create completed.", timeout=20000
                        )
                        if index == 0:
                            project_id = json.loads(
                                (folder / ".electriforge-project.json").read_text()
                            )["project_id"]
                            client = create_app(folder, testing=True).test_client()
                            client.get("/")
                            with client.session_transaction() as session:
                                csrf = session["csrf_token"]
                            for details in (
                                "First synthetic detail",
                                "Conflicting synthetic detail",
                            ):
                                response = client.post(
                                    f"/projects/{project_id}/activities",
                                    data={
                                        "csrf_token": csrf,
                                        "title": "Duplicate",
                                        "details": details,
                                    },
                                )
                                assert response.status_code == 302
                            page.locator("#open").click()
                            expect(page.locator("#status")).to_have_text(
                                "Project open completed.", timeout=20000
                            )
                            expect(page.locator("#legacy-records")).to_contain_text(
                                "First synthetic detail"
                            )
                            expect(page.locator("#legacy-records")).to_contain_text(
                                "Conflicting synthetic detail"
                            )
                        for field, value in {
                            "activities": f"Collect data {index}\nReview results {index}",
                            "assumptions": f"Assumption {index}",
                            "pending": f"Pending item {index}",
                        }.items():
                            page.locator(f"#{field}").fill(value)
                        page.locator("#save").click()
                        expect(page.locator("#status")).to_have_text(
                            "Project save completed.", timeout=20000
                        )
                        page.locator("#activities").fill("x" * 501)
                        page.locator("#save").click()
                        expect(page.locator("#status")).to_contain_text(
                            "management record", timeout=20000
                        )
                        page.locator("#activities").fill(f"Edited activity {index}")
                        page.locator("#assumptions").fill(f"Edited assumption {index}")
                        page.locator("#pending").fill(f"Edited pending item {index}")
                        page.locator("#requirements").fill(f"open | Requirement {index}")
                        page.locator("#decisions").fill(f"in_progress | Decision {index}")
                        page.locator("#risks").fill(f"closed | Risk {index}")
                        page.locator("#wbs-packages").fill(
                            f"1 | | Project {index}\n1.1 | 1 | Deliverable {index}"
                        )
                        page.locator("#wbs-links").fill(f"Edited activity {index} | 1.1")
                        page.locator("#wbs-dictionary").fill(
                            f"1.1 | Description {index} | Deliverable {index} | Role {index} | Review {index} | open"
                        )
                        page.locator("#save").click()
                        expect(page.locator("#status")).to_have_text(
                            "Project save completed.", timeout=20000
                        )
                        page.locator("#wbs-packages").fill("1 | 1.1 | Root\n1.1 | 1 | Child")
                        page.locator("#save").click()
                        expect(page.locator("#status")).to_contain_text("cycle", timeout=20000)
                        page.locator("#wbs-packages").fill(
                            f"1 | | Project {index}\n1.1 | 1 | Deliverable {index}"
                        )
                        page.locator("#risks").fill("invalid_status | Unsafe")
                        page.locator("#save").click()
                        expect(page.locator("#status")).to_contain_text(
                            "Invalid project register", timeout=20000
                        )
                    elif run == 2:
                        page.locator("#open").click()
                        expect(page.locator("#status")).to_have_text(
                            "Project open completed.", timeout=20000
                        )
                        for field, value in {
                            "title": f"Synthetic {index}",
                            "objective": f"Objective {index}",
                            "scope": "Synthetic scope",
                            "exclusions": "Synthetic exclusions",
                            "activities": f"Edited activity {index}",
                            "assumptions": f"Edited assumption {index}",
                            "pending": f"Edited pending item {index}",
                            "requirements": f"open | Requirement {index}",
                            "decisions": f"in_progress | Decision {index}",
                            "risks": f"closed | Risk {index}",
                            "wbs-packages": f"1 |  | Project {index}\n1.1 | 1 | Deliverable {index}",
                            "wbs-links": f"Edited activity {index} | 1.1",
                            "wbs-dictionary": f"1.1 | Description {index} | Deliverable {index} | Role {index} | Review {index} | open",
                        }.items():
                            expect(page.locator(f"#{field}")).to_have_value(value)
                        expect(page.locator("#wbs-view")).to_contain_text(
                            f"1.1: Deliverable {index}"
                        )
                        expect(page.locator("#wbs-view")).to_contain_text(
                            f"Activity: Edited activity {index}"
                        )
                        page.locator("#migrate-activities").click()
                        expect(page.locator("#status")).to_have_text(
                            "Project migrate_activity_ids completed.", timeout=20000
                        )
                        activity_id = page.locator("#activities").input_value().split(" | ")[0]
                        assert len(activity_id) == 32
                        expect(page.locator("#wbs-links")).to_have_value(f"{activity_id} | 1.1")
                        expect(page.locator("#wbs-dictionary")).to_have_value(
                            f"1.1 | Description {index} | Deliverable {index} | Role {index} | Review {index} | open"
                        )
                        page.locator("#activities").fill(
                            f"{activity_id} | Renamed activity {index}\nnew | Added activity {index}"
                        )
                        page.locator("#wbs-dictionary").fill(
                            f"1.1 | Updated {index} | Deliverable {index} | Role {index} | Review {index} | in_progress"
                        )
                        page.locator("#save").click()
                        expect(page.locator("#status")).to_have_text(
                            "Project save completed.", timeout=20000
                        )
                        page.locator("#open").click()
                        expect(page.locator("#status")).to_have_text(
                            "Project open completed.", timeout=20000
                        )
                        activity_lines = page.locator("#activities").input_value().splitlines()
                        assert activity_lines[0] == f"{activity_id} | Renamed activity {index}"
                        assert len(activity_lines[1].split(" | ")[0]) == 32
                        assert activity_lines[1].endswith(f" | Added activity {index}")
                        second_id = activity_lines[1].split(" | ")[0]
                        saved_ids[index] = (activity_id, second_id)
                        expect(page.locator("#wbs-view")).to_contain_text(
                            f"Activity: Renamed activity {index}"
                        )
                        expect(page.locator("#wbs-dictionary")).to_have_value(
                            f"1.1 | Updated {index} | Deliverable {index} | Role {index} | Review {index} | in_progress"
                        )
                        page.locator("#activity-durations").fill(
                            f"{activity_id} |  | \n{second_id} | 1.5 | h"
                        )
                        page.locator("#activity-edges").fill(f"{second_id} | {activity_id}")
                        page.locator("#save").click()
                        expect(page.locator("#status")).to_have_text(
                            "Project save completed.", timeout=20000
                        )
                        order = page.locator("#dependency-order").inner_text()
                        assert order.index(second_id) < order.index(activity_id)
                        page.locator("#critical-path").click()
                        expect(page.locator("#critical-path-result")).to_contain_text(
                            f"{activity_id} | Renamed activity {index}", timeout=20000
                        )
                        expect(page.locator("#critical-path-result")).to_contain_text(
                            "Missing duration"
                        )
                        page.locator("#activity-durations").fill(
                            f"{activity_id} | 2 | min\n{second_id} | 1.5 | h"
                        )
                        page.locator("#save").click()
                        expect(page.locator("#status")).to_have_text(
                            "Project save completed.", timeout=20000
                        )
                        page.locator("#critical-path").click()
                        expect(page.locator("#critical-path-result")).to_contain_text(
                            "Project duration: 92 min", timeout=20000
                        )
                        expect(page.locator("#critical-path-result")).to_contain_text(
                            "Critical path count: 1"
                        )
                        page.locator("#activity-edges").fill(
                            f"{second_id} | {activity_id}\n{activity_id} | {second_id}"
                        )
                        page.locator("#save").click()
                        expect(page.locator("#status")).to_contain_text("cycle", timeout=20000)
                        page.locator("#open").click()
                        expect(page.locator("#status")).to_have_text(
                            "Project open completed.", timeout=20000
                        )
                        expect(page.locator("#activity-edges")).to_have_value(
                            f"{second_id} | {activity_id}"
                        )
                    else:
                        page.locator("#open").click()
                        expect(page.locator("#status")).to_have_text(
                            "Project open completed.", timeout=20000
                        )
                        first, second = saved_ids[index]
                        expect(page.locator("#activity-durations")).to_have_value(
                            f"{first} | 2 | min\n{second} | 1.5 | h"
                        )
                        expect(page.locator("#activity-edges")).to_have_value(f"{second} | {first}")
                        order = page.locator("#dependency-order").inner_text()
                        assert order.index(second) < order.index(first)
                        expect(page.locator("#wbs-dictionary")).to_have_value(
                            f"1.1 | Updated {index} | Deliverable {index} | Role {index} | Review {index} | in_progress"
                        )
                if run == 1:
                    select_native(page, proc.pid, browser_folder)
                    page.locator("#inspect-browser").click()
                    expect(page.locator("#status")).to_contain_text(
                        "displayed read only", timeout=20000
                    )
                    expect(page.locator("#legacy-records")).to_contain_text("Browser-only first")
                    expect(page.locator("#legacy-records")).to_contain_text("Browser-only conflict")
                    assert not (browser_folder / ".electriforge-project.json").exists()
                    select_native(page, proc.pid, failure_folder)
                    page.locator("#title").fill("Synthetic write failure")
                    page.locator("#create").click()
                    expect(page.locator("#status")).not_to_have_text("Working...", timeout=20000)
                    error = page.locator("#status").inner_text()
                    if "creation was interrupted" not in error.lower():
                        raise AssertionError(f"Expected write failure, got: {error}")
                    if not (failure_folder / ".electriforge-project.json.tmp").is_dir():
                        raise AssertionError("Synthetic sentinel directory changed")
                    print(f"Observed desktop write error: {error}", flush=True)
                    select_native(page, proc.pid, large_folder)
                    page.locator("#title").fill("Synthetic large response")
                    page.locator("#objective").fill("x" * 40000)
                    page.locator("#create").click()
                    expect(page.locator("#status")).to_have_text(
                        "Project create completed.", timeout=20000
                    )
                    page.locator("#open").click()
                    expect(page.locator("#status")).to_have_text(
                        "Project open completed.", timeout=20000
                    )
                    expect(page.locator("#objective")).to_have_value("x" * 40000)
                    print("Observed 40000-character worker request and response", flush=True)
                browser.close()
                handles: list[int] = []

                @CALLBACK  # type: ignore[untyped-decorator]
                def desktop_window(handle: int, _param: int) -> bool:
                    pid = wintypes.DWORD()
                    user32.GetWindowThreadProcessId(handle, ctypes.byref(pid))
                    title = ctypes.create_unicode_buffer(512)
                    user32.GetWindowTextW(handle, title, 512)
                    if (
                        pid.value == proc.pid
                        and title.value == "ElectriForge Experimental Workspace"
                    ):
                        handles.append(handle)
                    return True

                user32.EnumWindows(desktop_window, 0)
                if len(handles) != 1:
                    raise RuntimeError("Desktop window not uniquely identified")
                user32.PostMessageW(handles[0], 0x0010, 0, 0)
                proc.wait(timeout=15)
                if proc.returncode != 0:
                    raise RuntimeError(f"Desktop close returned {proc.returncode}")
            finally:
                if proc.poll() is None:
                    proc.terminate()
                    proc.wait(timeout=10)
    print("PASS: native dialog, two projects, normal close, restart and field isolation")


if __name__ == "__main__":
    main()
