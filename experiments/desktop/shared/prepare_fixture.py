"""Create a deterministic synthetic fixture for both desktop experiments.

This utility creates a new, empty target directory. It never removes or replaces
existing files and does not read project data or contact the network.
"""

import argparse
import hashlib
import json
from pathlib import Path

FILE_COUNT = 100
TEXT_BYTES = 8192


def create_fixture(target: Path) -> dict[str, object]:
    target.mkdir(parents=False, exist_ok=False)
    text = b"Synthetic ElectriForge desktop comparison fixture.\n"
    payload = (text * (TEXT_BYTES // len(text) + 1))[:TEXT_BYTES]
    (target / "sample.txt").write_bytes(payload)
    files = target / "files"
    files.mkdir()
    for index in range(FILE_COUNT):
        (files / f"item-{index:03}.txt").write_text(
            f"Synthetic record {index:03}\n", encoding="utf-8", newline="\n"
        )
    return {
        "schema_version": 1,
        "file_count": FILE_COUNT,
        "sample_bytes": len(payload),
        "sample_sha256": hashlib.sha256(payload).hexdigest(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path, help="A new directory whose parent already exists")
    args = parser.parse_args()
    print(json.dumps(create_fixture(args.target), sort_keys=True))


if __name__ == "__main__":
    main()
