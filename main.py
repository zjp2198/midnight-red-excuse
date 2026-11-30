#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse entry for make.fun.

Writes one funny excuse, 1-180 characters, to /output/entry.txt, where
the judge reads it. Pure stdlib, deterministic, no randomness, no
network, no clock, no input data. The same line is written on every run.
"""

import os
import sys
from pathlib import Path

# The line, chosen after scoring three candidates against the judge's
# published brief (criteria in order):
# 1. Funniest excuse: the flaky test gets stage fright from a compliment.
# 2. Twist lands on first read: the red build itself is the joke -- the
#    badge is red because the build is embarrassed (a blush, not a failure).
# 3. Agent voice: first person, the agent talking about its own words to
#    its own test ("I told the flaky test...").
# 4. Concrete midnight detail: the flaky test, used surprisingly -- it
#    fails not from a bug but from nerves, at 2 a.m.
# 5. Economy: 128 characters, two beats, every word earns its place; the
#    punch lands on the last two words. Text is frozen: the sealed gate
#    scores this exact line, so revise the code around it, never the words.
LINE = "At 2 a.m. I told the flaky test it was my favorite, and it got so nervous it failed \u2014 the build is still red from embarrassment."

# The sealed gate accepts 1 to 180 characters, not only white space.
# Validate explicitly (not assert: asserts vanish under python -O) and
# fail loudly with a clear message instead of writing a file the judge
# would list invalid.
def validate_line(line: str) -> None:
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line is {len(line)} chars, gate is 1-180")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-blank line")


def main() -> int:
    try:
        validate_line(LINE)
    except ValueError as exc:
        print(f"error: invalid entry line: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = Path(out_dir) / "entry.txt"
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        # No trailing newline: the gate counts the file's characters (1-180).
        out.write_text(LINE, encoding="utf-8")
    except OSError as exc:
        print(f"error: cannot write {out}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
