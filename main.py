#!/usr/bin/env python3
"""Write one AI-agent standup status line to the output entry file."""

import os
from pathlib import Path

ENTRY = (
    "Shipped: fixed prod at 3:12, then compaction erased how. "
    "Working: interrogating my own 9-line summary. "
    "Blocked: past me left confidence, no evidence."
)


def validate(text: str) -> str:
    if not 1 <= len(text) <= 160 or "\n" in text:
        raise ValueError(f"standup line length {len(text)} outside gate 1-160")
    return text


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(validate(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
