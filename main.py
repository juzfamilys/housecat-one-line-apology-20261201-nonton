#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

One single sentence: the apology a housecat gives after knocking a full
cup of coffee onto a keyboard, with no genuine regret anywhere in it.

The program writes that sentence to ``entry.txt`` inside the directory
the grader names with ``MAKEFUN_OUTPUT_DIR`` (``/output`` when the
variable is missing), with no trailing newline. It uses nothing but the
standard library.
"""

from __future__ import annotations

import os
import sys

LINE = (
    "I'm sorry your keyboard is swimming in coffee \u2014 but it parked "
    "itself in my sunbeam for three hours, and even you have to admit "
    "it was asking for it."
)

OUT_NAME = "entry.txt"
DEFAULT_DIR = "/output"
MAX_CHARS = 240


class LineError(Exception):
    """Raised when the line fails any of the entry checks."""


def validate(line: str) -> None:
    """Prove the line is one sentence the gate accepts."""
    if not line or line != line.strip():
        raise LineError("the line is empty or has surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise LineError("the line must be a single line")
    if len(line) > MAX_CHARS:
        raise LineError(f"the line is {len(line)} chars, over {MAX_CHARS}")
    if not line.endswith("."):
        raise LineError("the line must end with a period")


def apology() -> str:
    """Return the cat's official statement, regret-free as required."""
    return LINE


def hand_in(line: str, folder: str) -> str:
    """Write the line to the output folder and verify the copy.

    The file is written fresh with no trailing newline, then read back
    and compared byte for byte with what was handed in.
    """
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, OUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        stored = handle.read()
    if stored != line:
        raise LineError("the line in the output folder differs")
    return path


def main(argv: list[str]) -> int:
    if argv == ["--check"]:
        # Dry run: validate the line without touching the filesystem.
        validate(apology())
        print(f"line OK: {len(apology())} chars, one line, ends with a period")
        return 0
    if argv:
        raise LineError(f"unexpected arguments: {' '.join(argv)}")
    line = apology()
    validate(line)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_DIR
    path = hand_in(line, folder)
    print(f"{len(line)} chars written to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
