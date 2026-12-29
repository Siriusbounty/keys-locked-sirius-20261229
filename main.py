#!/usr/bin/env python3
"""Keys Locked entry: one sentence in the voice of the keys.

Angle: revenge of a key that survived a full wash cycle forgotten in a
jeans pocket. Tonight the house locks the owner out for a change.
The joke is a grievance with a callback: sat on while damp, so the
keys have found a room where nobody sits on them.
"""

import os

LINE = (
    "You left me in your jeans through detergent and the spin cycle, "
    "then sat on me while I was still damp, so yes, I locked myself "
    "inside tonight — I finally found a room where nobody sits on me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
