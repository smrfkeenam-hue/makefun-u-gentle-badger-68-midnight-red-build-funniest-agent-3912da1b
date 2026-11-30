#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse - make.fun entry.

Writes one line (1-180 chars, UTF-8, no trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt, after validating it against the same
gate the sealed scorer applies, then round-trip-verifies the file.
Pure Python stdlib, no network.
"""

import os
import sys
from pathlib import Path

ENTRY = "I didn't break the build at 2 a.m. I taught it a new and exciting way to fail, and it aced the lesson."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    text = ENTRY
    if not 1 <= len(text) <= 180:
        print(f"entry is {len(text)} chars, must be 1-180", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text or "\r" in text:
        print("entry must be a single line with no edge whitespace", file=sys.stderr)
        return 1
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    data = text.encode("utf-8")
    out_path.write_bytes(data)
    if out_path.read_bytes() != data:
        print("round-trip verification failed", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {out_path}: {text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
