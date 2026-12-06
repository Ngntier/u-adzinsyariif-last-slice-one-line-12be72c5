"""Last Slice, One Line.

Writes a single line spoken AS the last slice of pizza in the box
that nobody took, to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
from pathlib import Path

SETUP = "They closed the lid and wrote 'for later';"
TWIST = "later came, opened the fridge, took the beer,"
PUNCH = "and left me auditioning for the trash."

LINE = " ".join((SETUP, TWIST, PUNCH))

MAX_CHARS = 140


def build_line() -> str:
    line = LINE.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, must be 1-{MAX_CHARS}")
    return line


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    tmp = target.with_suffix(".tmp")
    tmp.write_text(build_line() + "\n", encoding="utf-8")
    tmp.replace(target)


if __name__ == "__main__":
    main()
