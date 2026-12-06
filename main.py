#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — a make.fun bounty entry.

Writes the single worst sentence you could hear in a code review
to /output/entry.txt: one line, said as the line itself, no setup,
no explanation.
"""

import os

LINE = "This diff adds 800 lines and removes the only test that covered them."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
