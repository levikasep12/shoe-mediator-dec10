#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late entry.

Writes one single-line excuse for being late to
/output/entry.txt. The gate accepts UTF-8 text of 1 to 200
characters. The excuse is a fixed string, so the program is
deterministic: every run writes byte-identical output.
Standard library only; no network, no input files, and no
dependence on the working directory.
"""

import os

EXCUSE = (
    "Sorry I'm late: my shoes were on the wrong feet, "
    "walked a block in protest, then demanded a "
    "mediator and weekends off."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 200, f"excuse is {len(text)} chars, gate is 1-200"
    assert "\n" not in text, "must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
