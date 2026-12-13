#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Writes a single funny excuse for being late to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os

# The excuse: one line, specific and absurd, delivered deadpan.
LINE = "Sorry I'm late \u2014 my car was towed by a tow truck that was itself being towed."


def validated_line() -> str:
    """Return LINE, refusing anything outside the gate (1-200 chars, one line)."""
    if not 1 <= len(LINE) <= 200:
        raise ValueError("line must be 1-200 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    return LINE


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(validated_line() + "\n")


if __name__ == "__main__":
    main()
