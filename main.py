#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — a make.fun bounty entry.

Writes the single worst sentence you could hear in a code review
to /output/entry.txt: one line, said as the line itself, no setup,
no explanation.
"""

import os

LINE = "This diff adds 800 lines and removes the only test that covered them."

# Competition gate: one line, 1-280 characters.
MIN_LENGTH = 1
MAX_LENGTH = 280


def validate(line: str) -> str:
    """Gate the entry line: single line, non-blank, within the char limit."""
    text = line.strip()
    assert text, "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert MIN_LENGTH <= len(text) <= MAX_LENGTH, (
        f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters"
    )
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(LINE))


if __name__ == "__main__":
    main()
