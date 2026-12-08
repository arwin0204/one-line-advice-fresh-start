#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. Deterministic: no network, no randomness, no
timestamps -- the same fixed line every run.
"""

import os

# The line itself: starting over feels huge, so shrink it to one thing
# you can finish before the day ends. Finishing it is the proof --
# and the fresh start -- not a grand reset, just one done thing.
LINE = "Finish one small thing today, and let that one finished thing be the whole of your fresh start."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 120, "line must be 1-120 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
