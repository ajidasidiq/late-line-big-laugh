#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry.

Writes one short, original excuse for being late to work to
/output/entry.txt. No input, no network, no arguments.
"""

from pathlib import Path

ENTRY = "The bus was on time, which startled me so much I got off at the wrong stop just to make sense of it."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
