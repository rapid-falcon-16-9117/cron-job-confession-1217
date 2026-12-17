#!/usr/bin/env python3
"""Cron Job Confessions: a 140-character one-line excuse.

Writes exactly one line to entry.txt in $MAKEFUN_OUTPUT_DIR,
falling back to /output when the variable is unset.
"""

import os
from pathlib import Path

LINE = (
    "Cron log #43,200: still monthly, spiritually. "
    "The other 43,199 runs were me checking every minute "
    "if the month had started yet."
)


def main() -> None:
    # Gate self-check: one line, 1-140 characters, not only whitespace.
    assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, gate caps at 140"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
