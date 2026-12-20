"""Experimental local desktop worker. The caller controls folder authorization."""

import json
import sqlite3
import sys

from electriforge.adapters.desktop_protocol import handle_request


def main() -> None:
    for line in sys.stdin:
        try:
            if len(line) > 65536:
                raise ValueError("Request too large.")
            result = handle_request(json.loads(line))
            response = {"ok": True, "result": result}
        except (ValueError, OSError, LookupError, sqlite3.Error) as error:
            response = {"ok": False, "error": str(error)}
        print(json.dumps(response, ensure_ascii=True), flush=True)


if __name__ == "__main__":
    main()
