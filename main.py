#!/usr/bin/env python3
"""Best Excuse Wins.

Writes one short line, a single sentence: the funniest excuse for
missing a deadline, to /output/entry.txt.
Gate: UTF-8 text, 1 to 140 characters, not only whitespace.
"""
import os

EXCUSE = (
    "My deadline missed me first: I waited all week for it to show up, "
    "and by the time it arrived I had already moved on emotionally."
)
# Reverses the blame: the deadline stood me up, not the other way round.
# Specific, unexpected, and sayable out loud with a straight face.


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 140, f"excuse is {len(text)} chars"
    assert "\n" not in text, "must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
