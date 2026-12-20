"""Exercise a test-hooks-only Tauri build with disposable synthetic projects."""

import os
import socket
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
LOCAL = ROOT / ".desktop-eval-local"


def main() -> None:
    base = Path(tempfile.mkdtemp(prefix="desktop-integration-", dir=LOCAL))
    first, second, empty = (base / name for name in ("first", "second", "empty"))
    for folder in (first, second, empty):
        folder.mkdir()
    env = os.environ.copy()
    executable = LOCAL / "tauri-target/release/electriforge-workspace-experiment.exe"
    with sync_playwright() as playwright:
        for run in (1, 2):
            with socket.socket() as sock:
                sock.bind(("127.0.0.1", 0))
                port = sock.getsockname()[1]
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
                expect(page.locator("#title")).to_be_visible(timeout=20000)

                def select(folder: Path) -> None:
                    page.evaluate(
                        "p => window.__TAURI__.core.invoke('test_select_folder', {folder:p})",
                        str(folder),
                    )

                if run == 1:
                    for folder, title in ((first, "Synthetic One"), (second, "Synthetic Two")):
                        select(folder)
                        page.locator("#title").fill(title)
                        page.locator("#objective").fill("Initial objective")
                        page.locator("#scope").fill("Synthetic scope")
                        page.locator("#exclusions").fill("Synthetic exclusions")
                        page.locator("#create").click()
                        expect(page.locator("#status")).to_have_text(
                            "Project create completed.", timeout=20000
                        )
                    select(first)
                    page.locator("#open").click()
                    expect(page.locator("#status")).to_have_text(
                        "Project open completed.", timeout=20000
                    )
                    page.locator("#objective").fill("Updated objective")
                    page.locator("#save").click()
                    expect(page.locator("#status")).to_have_text(
                        "Project save completed.", timeout=20000
                    )
                else:
                    try:
                        select(base / "does-not-exist")
                    except Exception:
                        pass
                    else:
                        raise AssertionError("Nonexistent folder was accepted")
                    for folder, title, objective in (
                        (first, "Synthetic One", "Updated objective"),
                        (second, "Synthetic Two", "Initial objective"),
                    ):
                        select(folder)
                        page.locator("#open").click()
                        expect(page.locator("#status")).to_have_text(
                            "Project open completed.", timeout=20000
                        )
                        expect(page.locator("#title")).to_have_value(title)
                        expect(page.locator("#objective")).to_have_value(objective)
                        expect(page.locator("#scope")).to_have_value("Synthetic scope")
                        expect(page.locator("#exclusions")).to_have_value("Synthetic exclusions")
                    select(empty)
                    page.locator("#open").click()
                    expect(page.locator("#status")).to_contain_text(
                        "missing or invalid", timeout=20000
                    )
                    select(first)
                    page.locator("#title").fill("Duplicate")
                    page.locator("#create").click()
                    expect(page.locator("#status")).to_contain_text(
                        "already contains", timeout=20000
                    )
                browser.close()
            finally:
                proc.terminate()
                proc.wait(timeout=10)
    print(
        "PASS: test-hook selection, two projects, save, process restart, recovery, invalid and duplicate projects"
    )


if __name__ == "__main__":
    main()
