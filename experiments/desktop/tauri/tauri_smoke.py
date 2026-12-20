"""Run a Tauri-only functional probe against a fresh synthetic fixture.

This is not the comparative benchmark. It uses a local debugging port and must
never be used with confidential project data or deployed in a product.
"""

import os
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python tauri_smoke.py FRESH_SYNTHETIC_FIXTURE")
    checkout = Path(__file__).resolve().parents[3]
    root = Path(sys.argv[1]).resolve(strict=True)
    if (root / "result.json").exists():
        raise SystemExit("Fixture already contains a result; use a fresh fixture")
    environment = os.environ.copy()
    environment.update(
        EF_EXPERIMENT_ROOT=str(root),
        EF_EXPERIMENT_PYTHON=sys.executable,
        EF_EXPERIMENT_WORKER=str(checkout / "experiments/desktop/shared/worker.py"),
        WEBVIEW2_USER_DATA_FOLDER=str(checkout / ".desktop-eval-local/tauri-webview2-smoke"),
    )
    executable = (
        checkout / ".desktop-eval-local/tauri-target/release/electriforge-desktop-experiment.exe"
    )
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        port = probe.getsockname()[1]
    environment["WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS"] = f"--remote-debugging-port={port}"
    endpoint = f"http://127.0.0.1:{port}"
    for run in (1, 2):
        proc = subprocess.Popen(
            [str(executable)],
            env=environment,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=subprocess.CREATE_NO_WINDOW,
        )
        try:
            for _ in range(60):
                if proc.poll() is not None:
                    raise RuntimeError(f"Tauri exited with {proc.returncode}")
                try:
                    with urllib.request.urlopen(f"{endpoint}/json/version", timeout=1):
                        break
                except (urllib.error.URLError, OSError):
                    time.sleep(0.5)
            else:
                raise RuntimeError("WebView2 debugging endpoint unavailable")
            with sync_playwright() as playwright:
                browser = playwright.chromium.connect_over_cdp(endpoint)
                page = browser.contexts[0].pages[0]
                expect(page.locator("#output")).to_contain_text("item-099.txt", timeout=15000)
                page.get_by_role("button", name="Read synthetic sample").click()
                expect(page.locator("#output")).to_contain_text("Synthetic ElectriForge")
                if run == 1:
                    page.get_by_role("button", name="Start digest").click()
                    page.get_by_role("button", name="Cancel digest").click()
                    expect(page.locator("#status")).to_have_text("cancelled", timeout=10000)
                    assert not (root / "result.json").exists()
                    page.get_by_role("button", name="Start digest").click()
                    expect(page.locator("#status")).to_have_text("done", timeout=20000)
                    assert (root / "result.json").exists()
                else:
                    page.get_by_role("button", name="Read saved result").click()
                    expect(page.locator("#output")).to_contain_text("sha256")
                page.get_by_role("button", name="Close experiment").click(no_wait_after=True)
                browser.close()
            proc.wait(timeout=10)
            if proc.returncode != 0:
                raise RuntimeError(f"Tauri exited with {proc.returncode}")
        finally:
            if proc.poll() is None:
                proc.terminate()
                proc.wait(timeout=10)
    print("PASS: Tauri synthetic UI, cancellation, saved result and restart")


if __name__ == "__main__":
    main()
