#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes a single original sales pitch — at most 199 characters — to
/output/entry.txt. The pitch sells ice to a penguin by turning the one
thing a penguin already stands on into the one thing it does not have:
a luxury object. Single-origin glacier water, hand-chipped, couriered
in a velvet box, monogrammed by scarcity — the only cube on the berg
worth pretending you discovered first. No snow, cold or fish jokes:
the humour is status envy, and the sale is exclusivity.
"""

from pathlib import Path

LINE = (
    "Single-origin glacier water, hand-chipped this morning, "
    "delivered by courier in a velvet box \u2014 the only cube on "
    "this berg your neighbours will pretend they discovered first."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not (1 <= len(LINE) <= 199):
        raise ValueError(f"line is {len(LINE)} characters, must be 1-199")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    # Create the output directory if needed, but never delete it:
    # the grader may run with a root-owned /output inside a sticky parent.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
