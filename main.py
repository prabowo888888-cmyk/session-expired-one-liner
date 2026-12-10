"""Write the one-line expired-session notice to entry.txt.

Stdlib only, no network. The output directory comes from
MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
from pathlib import Path

LINE = (
    "Signed out while you were still typing. "
    "Your work didn't save itself. It left. "
    "Log in again to start from nothing."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
