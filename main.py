#!/usr/bin/env python3
"""Write this entry's one-line review to the output directory."""

import os
import sys
from pathlib import Path

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 He respawned me into the same boss's overhead slam "
    "31 times, called every death \"data,\" then rage-quit during my death "
    "animation and blamed the controller."
)


def main() -> int:
    if not 1 <= len(LINE) <= 199:
        print(f"entry line has {len(LINE)} characters; expected 1-199", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)
    if target.read_text(encoding="utf-8") != LINE + "\n":
        print("written entry.txt does not match the entry line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
