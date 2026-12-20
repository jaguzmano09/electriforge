"""Inspect keyboard focus and 200 percent zoom in both synthetic desktop shells."""

import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from typing import Any

from measure_warm import LOCAL, ROOT, free_port
from playwright.sync_api import expect, sync_playwright


def probe(candidate: str) -> dict[str, Any]:
    root = LOCAL / f"accessibility-{candidate}"
    if not (root / "sample.txt").is_file():
        raise ValueError("Prepare a fresh synthetic fixture first")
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
            WEBVIEW2_USER_DATA_FOLDER=str(LOCAL / "accessibility-webview2"),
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
            focus = []
            for _ in range(6):
                page.keyboard.press("Tab")
                focus.append(
                    page.locator(":focus").evaluate(
                        "e => ({id:e.id, text:e.textContent, outline:getComputedStyle(e).outlineStyle, width:getComputedStyle(e).outlineWidth})"
                    )
                )
            page.keyboard.press("Shift+Tab")
            page.keyboard.press("Shift+Tab")
            page.keyboard.press("Shift+Tab")
            page.keyboard.press("Shift+Tab")
            page.keyboard.press("Enter")
            expect(page.locator("#output")).to_contain_text("Synthetic ElectriForge", timeout=10000)
            session = page.context.new_cdp_session(page)
            session.send("Emulation.setPageScaleFactor", {"pageScaleFactor": 2})
            scale = session.send("Page.getLayoutMetrics")
            session.send("Emulation.setPageScaleFactor", {"pageScaleFactor": 1})
            page.get_by_role("button", name="Close experiment").click(no_wait_after=True)
            browser.close()
        proc.wait(timeout=15)
        return {
            "candidate": candidate,
            "focus": focus,
            "scale_metrics": scale,
            "exit_code": proc.returncode,
            "note": "CDP page scale; not OS scaling or WCAG conformance",
        }
    finally:
        if proc.poll() is None:
            proc.terminate()
            proc.wait(timeout=10)


def main() -> None:
    results = []
    for candidate in ("electron", "tauri"):
        try:
            results.append(probe(candidate))
        except Exception as exc:
            results.append({"candidate": candidate, "error": f"{type(exc).__name__}: {exc}"})
    (LOCAL / "accessibility-observations.json").write_text(
        json.dumps(results, indent=2), encoding="utf-8"
    )
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
