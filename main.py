#!/usr/bin/env python3
"""Your Alarm Clock Went on Strike — one-sentence excuse entry.

Writes exactly one sentence to $OUTPUT_DIR/entry.txt (default /output).
"""

import os
from pathlib import Path

TEXT = (
    "You hit snooze nine times yesterday and called every one 'five more "
    "minutes,' so this morning I settled the whole tab at once."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
