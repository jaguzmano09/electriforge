"""Record partial Windows-only warm-start and idle-process observations.

This does not perform cold starts, packaging, or the full security protocol.
It uses local debugging ports and synthetic fixtures; never run with real data.
"""

import json
import os
import re
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[2]
LOCAL = ROOT / ".desktop-eval-local"


def fixture_path(tag: str, candidate: str) -> Path:
    suffix = f"{tag}-" if tag else ""
    return LOCAL / f"measure-{suffix}{candidate}"


def snapshot(root_pid: int) -> dict[str, Any]:
    command = (
        """
$all = Get-CimInstance Win32_Process | Select-Object ProcessId,ParentProcessId
$ids = [System.Collections.Generic.HashSet[int]]::new()
[void]$ids.Add(%d)
do { $count = $ids.Count; foreach ($p in $all) { if ($ids.Contains([int]$p.ParentProcessId)) { [void]$ids.Add([int]$p.ProcessId) } } } while ($ids.Count -gt $count)
$items = foreach ($id in $ids) { Get-Process -Id $id -ErrorAction SilentlyContinue | Select-Object Id,CPU,WorkingSet64,PrivateMemorySize64 }
@($items) | ConvertTo-Json -Compress
"""
        % root_pid
    )
    completed = subprocess.run(
        ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", command],
        capture_output=True,
        text=True,
        check=True,
        creationflags=subprocess.CREATE_NO_WINDOW,
    )
    data = json.loads(completed.stdout)
    if not isinstance(data, list):
        raise ValueError("Unexpected process snapshot")
    return {"processes": data, "monotonic": time.perf_counter()}


def free_port() -> int:
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return int(probe.getsockname()[1])


def run_once(playwright: Any, candidate: str, idle: bool) -> dict[str, Any]:
    port = free_port()
    endpoint = f"http://127.0.0.1:{port}"
    env = os.environ.copy()
    tag = os.environ.get("EF_MEASURE_RUN_TAG", "")
    if tag and not re.fullmatch(r"[a-z0-9-]+", tag):
        raise ValueError("EF_MEASURE_RUN_TAG must contain lowercase letters, digits, or hyphens")
    env["EF_EXPERIMENT_ROOT"] = str(fixture_path(tag, candidate))
    env["EF_EXPERIMENT_PYTHON"] = sys.executable
    if candidate == "electron":
        env["EF_EXPERIMENT_HIDDEN"] = "0"
        args = [
            str(LOCAL / "node_modules/electron/dist/electron.exe"),
            f"--remote-debugging-port={port}",
            str(ROOT / "experiments/desktop/electron/main.cjs"),
        ]
    else:
        env["EF_EXPERIMENT_WORKER"] = str(ROOT / "experiments/desktop/shared/worker.py")
        env["WEBVIEW2_USER_DATA_FOLDER"] = str(LOCAL / "measure-webview2")
        env["WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS"] = f"--remote-debugging-port={port}"
        args = [str(LOCAL / "tauri-target/release/electriforge-desktop-experiment.exe")]
    started = time.perf_counter()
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
                raise RuntimeError(f"{candidate} exited {proc.returncode}")
            try:
                with urllib.request.urlopen(f"{endpoint}/json/version", timeout=1):
                    break
            except (urllib.error.URLError, OSError):
                time.sleep(0.25)
        else:
            raise RuntimeError(f"{candidate} debugging endpoint unavailable")
        browser = playwright.chromium.connect_over_cdp(endpoint)
        try:
            page = browser.contexts[0].pages[0]
            expect(page.locator("#output")).to_contain_text("item-099.txt", timeout=20000)
            observed = time.perf_counter()
            result: dict[str, Any] = {"startup_seconds": observed - started}
            if idle:
                time.sleep(60)
                result["idle_start"] = snapshot(proc.pid)
                time.sleep(30)
                result["idle_end"] = snapshot(proc.pid)
            page.get_by_role("button", name="Close experiment").click(no_wait_after=True)
        finally:
            browser.close()
        proc.wait(timeout=15)
        if proc.returncode != 0:
            raise RuntimeError(f"{candidate} returned {proc.returncode}")
        return result
    finally:
        if proc.poll() is None:
            proc.terminate()
            proc.wait(timeout=10)


def main() -> None:
    idle_repeats = int(os.environ.get("EF_IDLE_REPEATS", "0"))
    if idle_repeats < 0:
        raise SystemExit("EF_IDLE_REPEATS cannot be negative")
    tag = os.environ.get("EF_MEASURE_RUN_TAG", "")
    candidates = tuple(
        item.strip()
        for item in os.environ.get("EF_MEASURE_CANDIDATES", "electron,tauri").split(",")
        if item.strip()
    )
    if not candidates or any(item not in {"electron", "tauri"} for item in candidates):
        raise SystemExit("EF_MEASURE_CANDIDATES must list electron and/or tauri")
    for candidate in candidates:
        fixture = fixture_path(tag, candidate)
        if not (fixture / "sample.txt").is_file() or (fixture / "result.json").exists():
            raise SystemExit(f"Create fresh synthetic fixture {fixture} first")
    if idle_repeats:
        partial_result: dict[str, Any] = {
            "description": "Additional Windows idle repetitions; not startup samples",
            "candidate_order": list(candidates),
            "idle_repetitions_per_candidate": idle_repeats,
            "samples": {candidate: [] for candidate in candidates},
            "limitations": [
                "Each observation is one 60s idle plus 30s CPU interval.",
                "Cold starts, active workload, packaging, offline and security gates are separate.",
                "CDP polling and Playwright observation add instrumentation overhead.",
                "Shared or detached WebView2 process attribution may be incomplete.",
                "Electron is unpackaged while Tauri is a release executable.",
            ],
        }
        output = LOCAL / f"idle-repetitions-{tag}.json"
        with sync_playwright() as playwright:
            for index in range(idle_repeats):
                for candidate in candidates:
                    try:
                        sample = run_once(playwright, candidate, True)
                    except Exception as exc:
                        sample = {"error": f"{type(exc).__name__}: {exc}"}
                    partial_result["samples"][candidate].append(sample)
                    output.write_text(json.dumps(partial_result, indent=2), encoding="utf-8")
                    print(
                        f"{candidate} idle interval {index + 1}: "
                        f"{sample.get('idle_end', sample.get('error'))}",
                        flush=True,
                    )
        print(f"Observations saved to {output}")
        return
    result: dict[str, Any] = {
        "description": "Windows warm starts via local CDP; 1 idle sample per candidate",
        "candidate_order": ["electron", "tauri"],
        "warmups_per_candidate": 1,
        "requested_samples_per_candidate": 10,
        "samples": {"electron": [], "tauri": []},
        "limitations": [
            "Cold starts, packaged install/uninstall, offline and active workload not measured.",
            "One 60s idle + 30s CPU interval per candidate; protocol calls for five.",
            "CDP polling and Playwright observation add instrumentation overhead.",
            "Process-tree attribution may omit shared or detached WebView2 processes.",
            "Electron application is unpackaged; Tauri is a release executable.",
        ],
    }
    output = LOCAL / "warm-observations.json"
    with sync_playwright() as playwright:
        for candidate in ("electron", "tauri"):
            run_once(playwright, candidate, False)
        for index in range(10):
            for candidate in ("electron", "tauri"):
                try:
                    sample = run_once(playwright, candidate, index == 0)
                except Exception as exc:
                    sample = {"error": f"{type(exc).__name__}: {exc}"}
                result["samples"][candidate].append(sample)
                output.write_text(json.dumps(result, indent=2), encoding="utf-8")
                print(
                    f"{candidate} sample {index + 1}: {sample.get('startup_seconds', sample.get('error'))}",
                    flush=True,
                )
    print(f"Observations saved to {output}")


if __name__ == "__main__":
    main()
