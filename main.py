#!/usr/bin/env python3
"""Write a one-line codebase roast to the make.fun output directory."""

import os
from pathlib import Path

LINE = "Prod runs final_REAL_v2.py, utils.py is longer than the app, and your only test mocks the function it's testing — clean architecture, apparently."


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line must be 1..180 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must not contain a newline"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
