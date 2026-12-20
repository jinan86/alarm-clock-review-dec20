#!/usr/bin/env python3
"""Write a one-line alarm clock review to entry.txt.

Python 3 standard library only, no network, deterministic output.
"""

import os
from pathlib import Path

ENTRY = (
    "★★★★☆ It glows beside my bed like it loves me, "
    "shrieks at 6:30 like it doesn't, and snooze is our "
    "nine-minute couples therapy."
)


def validate(text: str) -> None:
    """Enforce the competition gate before writing anything."""
    assert 1 <= len(text) <= 140, f"entry must be 1-140 characters, got {len(text)}"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")  # must be valid UTF-8 text


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
