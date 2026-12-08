#!/usr/bin/env python3
"""Instant-noodle upgrade one-liner: copy entry.txt to the output folder."""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.txt"


def output_dir() -> Path:
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(wanted) if wanted else Path("/output")


def main() -> int:
    sentence = ENTRY.read_text(encoding="utf-8")
    if not sentence.strip():
        print("entry.txt is empty, nothing to deliver", file=sys.stderr)
        return 1
    dest = output_dir()
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(sentence, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
