"""Create experimental portable ZIPs; external Python and WebView2 are required."""

import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOCAL = ROOT / ".desktop-eval-local"
OUT = LOCAL / "portable-packages-retry"


def main() -> None:
    OUT.mkdir(exist_ok=False)
    shared = ROOT / "experiments/desktop/shared"
    electron = LOCAL / "node_modules/electron/dist"
    tauri = LOCAL / "tauri-target/release/electriforge-desktop-experiment.exe"
    entries = {
        "electron": [
            (p, Path("runtime") / p.relative_to(electron))
            for p in electron.rglob("*")
            if p.is_file()
        ]
        + [
            (p, Path("app/electron") / p.name)
            for p in (ROOT / "experiments/desktop/electron").glob("*.cjs")
        ]
        + [(p, Path("app/shared") / p.name) for p in shared.iterdir() if p.is_file()],
        "tauri": [(tauri, Path("runtime") / tauri.name)]
        + [(shared / "worker.py", Path("app/shared/worker.py"))],
    }
    summary = {}
    for name, files in entries.items():
        target = OUT / f"{name}.zip"
        with zipfile.ZipFile(
            target, "x", compression=zipfile.ZIP_DEFLATED, strict_timestamps=False
        ) as archive:
            for source, destination in files:
                archive.write(source, destination.as_posix())
        with zipfile.ZipFile(target) as archive:
            if archive.testzip() is not None:
                raise RuntimeError(f"ZIP integrity failure: {target}")
        summary[name] = {
            "zip_bytes": target.stat().st_size,
            "unpacked_bytes": sum(p.stat().st_size for p, _ in files),
            "file_count": len(files),
            "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
        }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
