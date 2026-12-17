#!/usr/bin/env python3
"""Entry: What Your Smart Fridge Judges You For.

Writes one short fridge group-chat message to /output/entry.txt for the judge.
"""
import os

LINE = "Family update: your son has again taken the last yogurt. I have logged this as a home security incident and will accept no further snacks."

OUTPUT_FILE = "entry.txt"


def compose_line():
    """Return the fridge message as one clean string, judgment intact."""
    return LINE.strip()


def char_count():
    """Expose the length so the 180-character cap can be checked locally."""
    return len(compose_line())


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as handle:
        handle.write(compose_line())


if __name__ == "__main__":
    main()
