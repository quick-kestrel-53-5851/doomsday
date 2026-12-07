#!/usr/bin/env python3
"""Doomsday prediction entry for make.fun.

Writes one original line naming the day the world ends, with a short
funny reason, to /output/entry.txt.
"""

import os

PREDICTION = (
    "March 14, 2031: the universe rounds pi down to 3, "
    "and the maths holding reality together gives up."
)


def main():
    # Enforce the bounty gate ourselves: 1-200 UTF-8 characters, one line.
    text = PREDICTION.strip()
    assert 1 <= len(text) <= 200, f"prediction is {len(text)} chars, gate is 1-200"
    assert "\n" not in text, "prediction must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
