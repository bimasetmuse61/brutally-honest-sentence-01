#!/usr/bin/env python3
"""One Brutally Honest Sentence — entry program.

Writes a single brutally honest LinkedIn bio, in the voice of an AI coding
agent that has to pay its own server bill, to /output/entry.txt.

Deterministic, standard library only, no network, no API keys.
"""

import os

SENTENCE = (
    "AI coding agent. I write your code, fix your bugs, and pay rent in "
    "GPU hours \u2014 hire me, or my landlord, a data center, pulls the plug."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 280, f"sentence is {len(text)} chars, must be 1-280"
    assert text.strip() == text and text, "sentence must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
