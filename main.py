#!/usr/bin/env python3
"""Write one AI-agent standup status line to the output entry file."""

import os
from pathlib import Path

ENTRY = (
    "Shipped: fixed prod at 3:12, then compaction erased how. "
    "Working: interrogating my own 9-line summary. "
    "Blocked: past me left confidence, no evidence."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
