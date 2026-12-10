#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes a single one-sentence developer horror story (134 characters)
to /output/entry.txt.
"""

import os

STORY = (
    "I typed rm -rf / in the wrong terminal, hit Enter, and watched "
    "our only copy of ten years of company backups vanish in eleven seconds."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
