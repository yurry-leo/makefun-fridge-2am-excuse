#!/usr/bin/env python3
"""The 2 AM Fridge Excuse.

Writes the excuse to /output/entry.txt (single line, under 15 words).
"""

import os
import sys

# Revised: the fridge plays innocent accomplice — it only held the
# door and dimmed its light for the cheesecake's escape.
MESSAGE = (
    "The cheesecake left voluntarily; I merely held the door "
    "and dimmed my light."
)


def output_path() -> str:
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = MESSAGE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line.split()) <= 14, f"entry is {len(line.split())} words, limit is under 15"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
