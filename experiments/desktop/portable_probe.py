"""Exercise extracted synthetic ZIPs; network isolation is not provided."""

import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
import zipfile

from measure_warm import LOCAL, free_port
from playwright.sync_api import expect, sync_playwright


def probe(candidate: str) -> dict[str, object]:
    package = LOCAL / "portable-packages-retry" / f"{candidate}.zip"
    destination = LOCAL / f"portable-extracted-retry-{candidate}"
    destination.mkdir(exist_ok=False)
    with zipfile.ZipFile(package) as archive:
        for item in archive.infolist():
            target = (destination / item.filename).resolve()
            if not target.is_relative_to(destination.resolve()):
                raise ValueError("Archive path escapes extraction directory")
        archive.extractall(destination)
    root = LOCAL / f"portable-fixture-{candidate}"
    if not (root / "sample.txt").is_file() or (root / "result.json").exists():
        raise ValueError("Fresh synthetic fixture required")
    port = free_port()
    endpoint = f"http://127.0.0.1:{port}"
    env = os.environ.copy()
    env.update(EF_EXPERIMENT_ROOT=str(root), EF_EXPERIMENT_PYTHON=sys.executable)
    if candidate == "electron":
        args = [
            str(destination / "runtime/electron.exe"),
            f"--remote-debugging-port={port}",
            str(destination / "app/electron/main.cjs"),
        ]
    else:
        args = [str(destination / "runtime/electriforge-desktop-experiment.exe")]
        env.update(
            EF_EXPERIMENT_WORKER=str(destination / "app/shared/worker.py"),
            WEBVIEW2_USER_DATA_FOLDER=str(LOCAL / "portable-webview2"),
            WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS=f"--remote-debugging-port={port}",
        )
    observations = []
    for run in (1, 2):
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
                page.get_by_role("button", name="Read synthetic sample").click()
                expect(page.locator("#output")).to_contain_text("Synthetic ElectriForge")
                if run == 1:
                    page.get_by_role("button", name="Start digest").click()
                    page.get_by_role("button", name="Cancel digest").click()
                    expect(page.locator("#status")).to_have_text("cancelled", timeout=10000)
                    if (root / "result.json").exists():
                        raise RuntimeError("Cancellation created result")
                    page.get_by_role("button", name="Start digest").click()
                    expect(page.locator("#status")).to_have_text("done", timeout=20000)
                else:
                    page.get_by_role("button", name="Read saved result").click()
                    expect(page.locator("#output")).to_contain_text("sha256")
                page.get_by_role("button", name="Close experiment").click(no_wait_after=True)
                browser.close()
            proc.wait(timeout=15)
            observations.append({"run": run, "exit_code": proc.returncode})
            if proc.returncode != 0:
                raise RuntimeError(f"Application exited {proc.returncode}")
        finally:
            if proc.poll() is None:
                proc.terminate()
                proc.wait(timeout=10)
    return {
        "candidate": candidate,
        "observations": observations,
        "result_exists": (root / "result.json").is_file(),
    }


def main() -> None:
    results = []
    for candidate in ("electron", "tauri"):
        try:
            results.append(probe(candidate))
        except Exception as exc:
            results.append({"candidate": candidate, "error": f"{type(exc).__name__}: {exc}"})
    (LOCAL / "portable-probe.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
