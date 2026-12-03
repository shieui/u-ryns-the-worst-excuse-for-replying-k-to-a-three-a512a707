#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one funny one-line excuse (140 characters) to /output/entry.txt.
Standard library only; no network, no external programs, no input files.
"""

import os

EXCUSE = (
    "I read all three paragraphs twice and drafted a beautiful reply "
    "in my head, but my thumb got stage fright and filed the whole "
    "thing under k."
)


def main() -> None:
    text = EXCUSE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
