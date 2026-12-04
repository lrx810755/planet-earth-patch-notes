"""Planet Earth v2.0 patch notes — a one-line changelog entry.

The program writes the entry line to entry.txt with no trailing newline.
"""

import os
from pathlib import Path

ENTRY = "v2.0: Fixed the bug where it rained hardest the day you washed the car. Known issue: it now rains hardest the day you forget your umbrella."
# 139 characters; the brief allows 1-180.


def write_entry() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
