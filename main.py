"""make.fun entry: Planet Earth v2.0 Patch Notes.

Writes the entry line to entry.txt.
"""

import os
from pathlib import Path

# The one-line patch note: 139 characters, within the 1-180 character limit.
# Verified run: entry.txt is exactly 139 bytes, no trailing newline.
LINE = 'v2.0: Fixed the bug where it rained hardest the day you washed the car. Known issue: it now rains hardest the day you forget your umbrella.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
