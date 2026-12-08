#!/usr/bin/env python3
"""Write one sentence that makes a stranger smile to /output/entry.txt.

The sentence is built from two parts, the way a kind stranger would say it
in one breath:

  SETUP -- an ordinary shared moment, a stranger laughing in an elevator.
  TWIST -- the compliment that hands the moment back as a small gift, so the
           stranger walks away knowing their joy brightened someone's day.
"""

import os

SETUP = (
    "I don't know you, but your laugh just turned this elevator ride "
    "into the best part of my day"
)
TWIST = "thank you for laughing like nobody's keeping score"

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def build_sentence() -> str:
    """Join the setup and the twist into exactly one sentence."""
    return f"{SETUP}, so {TWIST}."


def check_sentence(text: str) -> None:
    """The gate wants 1-280 chars of UTF-8, one sentence, nothing else."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} chars, must be 1-280")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "http" in text or "://" in text:
        raise ValueError("entry must not contain a link")


def main() -> None:
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    text = build_sentence().strip()
    check_sentence(text)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
