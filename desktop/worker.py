"""Development-only worker entry point with a fixed repository import root."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from electriforge.desktop_worker import main  # noqa: E402

main()
