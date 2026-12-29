"""Observe abandoned request registration recovery in the normal Tauri window."""

import os
import socket
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
LOCAL = ROOT / ".desktop-eval-local"


def main() -> None:
    profile = Path(tempfile.mkdtemp(prefix="slot-recovery-", dir=LOCAL))
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    endpoint = f"http://127.0.0.1:{port}"
    env = os.environ.copy()
    env["WEBVIEW2_USER_DATA_FOLDER"] = str(profile)
    env["WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS"] = f"--remote-debugging-port={port}"
    process = subprocess.Popen(
        [str(LOCAL / "tauri-target/release/electriforge-workspace-experiment.exe")], env=env
    )
    try:
        for _ in range(120):
            if process.poll() is not None:
                raise RuntimeError("Desktop exited")
            try:
                with urllib.request.urlopen(endpoint + "/json/version", timeout=1):
                    break
            except (urllib.error.URLError, OSError):
                time.sleep(0.25)
        else:
            raise TimeoutError("Desktop unavailable")
        with sync_playwright() as playwright:
            browser = playwright.chromium.connect_over_cdp(endpoint)
            page = browser.contexts[0].pages[0]
            page.wait_for_load_state("load")
            page.evaluate("() => window.__TAURI__.core.invoke('begin_assistant', {id: 100})")
            time.sleep(6)
            page.evaluate("() => window.__TAURI__.core.invoke('begin_assistant', {id: 101})")
            stale = page.evaluate(
                "async () => { try { await window.__TAURI__.core.invoke('synthetic_proposal', {context:'synthetic', id:100, timeoutSeconds:1, projectId:'synthetic', revision:1}); return 'accepted'; } catch (e) { return String(e); } }"
            )
            assert "cancelled" in stale.lower()
            page.evaluate("() => window.__TAURI__.core.invoke('cancel_assistant', {id: 101})")
            page.evaluate("() => window.__TAURI__.core.invoke('begin_assistant', {id: 102})")
            page.evaluate("() => window.__TAURI__.core.invoke('cancel_assistant', {id: 102})")
            browser.close()
        print(
            "PASS: abandoned registration expired; subsequent registrations and cancellation succeeded"
        )
    finally:
        if process.poll() is None:
            process.terminate()
            process.wait(timeout=10)


if __name__ == "__main__":
    main()
