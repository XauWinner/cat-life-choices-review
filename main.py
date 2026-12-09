#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line — the review a cat would write about its human's life
choices — to /output/entry.txt. Deterministic: the same line every run.

The line (90 characters, 17 words):
    One star: three roommates, two jobs, one sunbeam — and the sunbeam
    moved out before I did.
"""

import os
import sys

ENTRY = "One star: three roommates, two jobs, one sunbeam \u2014 and the sunbeam moved out before I did."

MIN_CHARS = 1
MAX_CHARS = 199


def validate(text):
    """Enforce the sealed gate: 1-199 UTF-8 chars, one line, not blank."""
    if not isinstance(text, str):
        raise SystemExit("guard: entry is not text")
    if "\n" in text or "\r" in text:
        raise SystemExit("guard: entry must be a single line")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise SystemExit(
            "guard: entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise SystemExit("guard: entry must not be only whitespace")
    return text


def main():
    line = validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Round-trip check: what landed on disk must still pass the gate.
    with open(path, "r", encoding="utf-8", newline="") as f:
        validate(f.read())
    return 0


if __name__ == "__main__":
    sys.exit(main())
