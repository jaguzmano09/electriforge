"""Observe the opt-in synthetic proposal workflow in the normal Tauri build."""

import json
import os
import socket
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

from native_picker_probe import select_native
from playwright.sync_api import expect, sync_playwright

from electriforge.adapters.project_folder import open_in_folder
from electriforge.web import create_app

ROOT = Path(__file__).resolve().parents[1]
LOCAL = ROOT / ".desktop-eval-local"


def main() -> None:
    base = Path(tempfile.mkdtemp(prefix="desktop-assistant-", dir=LOCAL))
    first, second = base / "first", base / "second"
    first.mkdir()
    second.mkdir()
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
            expect(page.locator("#assistant-enable")).not_to_be_checked()
            expect(page.locator("#assistant-controls")).to_be_hidden()
            for folder, title in ((first, "First synthetic"), (second, "Second synthetic")):
                select_native(page, proc.pid, folder)
                page.locator("#title").fill(title)
                page.locator("#objective").fill("Original objective")
                page.locator("#create").click()
                expect(page.locator("#status")).to_have_text(
                    "Project create completed.", timeout=20000
                )
            select_native(page, proc.pid, first)
            page.locator("#open").click()
            expect(page.locator("#status")).to_have_text("Project open completed.", timeout=20000)
            page.locator("#assistant-enable").check()
            page.locator("#assistant-context").fill("Synthetic warehouse context")
            page.locator("#assistant-propose").click()
            expect(page.locator("#assistant-review")).to_be_visible(timeout=20000)
            expect(page.locator("#assistant-objective")).to_contain_text(
                "Synthetic warehouse context"
            )
            expect(page.locator("#assistant-missing li")).to_have_count(2)
            assert open_in_folder(first)[1].objective == "Original objective"
            page.locator("#assistant-reject").click()
            assert open_in_folder(first)[1].objective == "Original objective"
            page.locator("#assistant-propose").click()
            expect(page.locator("#assistant-review")).to_be_visible(timeout=20000)
            page.locator("#assistant-enable").uncheck()
            expect(page.locator("#assistant-review")).to_be_hidden()
            assert open_in_folder(first)[1].objective == "Original objective"
            page.locator("#assistant-enable").check()
            page.locator("#assistant-context").fill("Synthetic warehouse context")
            page.locator("#assistant-propose").click()
            expect(page.locator("#assistant-review")).to_be_visible(timeout=20000)
            page.locator("#assistant-apply").click()
            expect(page.locator("#assistant-status")).to_contain_text(
                "applied to form", timeout=20000
            )
            proposed = page.locator("#objective").input_value()
            assert "Synthetic warehouse context" in proposed
            assert open_in_folder(first)[1].objective == "Original objective"
            page.locator("#save").click()
            expect(page.locator("#status")).to_have_text("Project save completed.", timeout=20000)
            assert open_in_folder(first)[1].objective == proposed
            assert open_in_folder(second)[1].objective == "Original objective"
            page.locator("#assistant-context").fill("Proposal before external revision")
            page.locator("#assistant-propose").click()
            expect(page.locator("#assistant-review")).to_be_visible(timeout=20000)
            project_id = json.loads((first / ".electriforge-project.json").read_text())[
                "project_id"
            ]
            client = create_app(first, testing=True).test_client()
            client.get("/")
            with client.session_transaction() as session:
                csrf = session["csrf_token"]
            response = client.post(
                f"/projects/{project_id}/activities",
                data={"csrf_token": csrf, "title": "Synthetic browser change"},
            )
            assert response.status_code == 302
            page.locator("#assistant-apply").click()
            expect(page.locator("#assistant-status")).to_contain_text(
                "Project changed", timeout=20000
            )
            assert open_in_folder(first)[1].objective == proposed
            page.locator("#save").click()
            expect(page.locator("#status")).to_contain_text("Project changed", timeout=20000)
            assert open_in_folder(first)[1].objective == proposed
            page.locator("#open").click()
            expect(page.locator("#status")).to_have_text("Project open completed.", timeout=20000)
            page.locator("#assistant-context").fill(" ")
            page.locator("#assistant-propose").click()
            expect(page.locator("#assistant-status")).to_contain_text(
                "Unable to generate", timeout=20000
            )
            expect(page.locator("#assistant-review")).to_be_hidden()
            assert open_in_folder(first)[1].objective == proposed
            page.locator("#assistant-context").fill("Pending proposal")
            page.locator("#assistant-propose").click()
            expect(page.locator("#assistant-review")).to_be_visible(timeout=20000)
            select_native(page, proc.pid, second)
            expect(page.locator("#assistant-review")).to_be_hidden()
            expect(page.locator("#assistant-context")).to_have_value("")
            page.locator("#open").click()
            expect(page.locator("#status")).to_have_text("Project open completed.", timeout=20000)
            expect(page.locator("#objective")).to_have_value("Original objective")
            browser.close()
        print(
            "PASS: synthetic proposal review, rejection, unsaved apply, save, invalid input and isolation"
        )
    finally:
        if proc.poll() is None:
            proc.terminate()
            proc.wait(timeout=10)


if __name__ == "__main__":
    main()
