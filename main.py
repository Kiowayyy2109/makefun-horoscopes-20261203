#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week.

Writes one wallet horoscope (the entry text) to /output/entry.txt and
prints it. Deterministic: the same text on every run, no network,
no input, no environment reads except MAKEFUN_OUTPUT_DIR.

Gate (competition.yaml / RULES.txt): /output/entry.txt must be UTF-8 text
of 1 to 140 characters, not only white space; the task is one line of at
most 20 words, one sentence.
"""

import os

TEXT = (
    "Next week, your wallet dreams lambos, wakes to dust, and spends "
    "its last dollar on gas to claim three cents."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
MAX_CHARS = 140
MAX_WORDS = 20
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check(text: str) -> None:
    """Enforce the gate before writing anything."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry text must be 1 to 140 characters")
    if text.strip() == "":
        raise SystemExit("entry text must not be only white space")
    if text != text.strip():
        raise SystemExit("entry text must not have leading/trailing space")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must be a single line")
    if len(text.split()) > MAX_WORDS:
        raise SystemExit("entry text must be at most 20 words")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry text must be exactly one sentence")


def main() -> None:
    check(TEXT)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXT)
    # Round-trip check: what is on disk must be byte-identical to TEXT.
    with open(OUTPUT_PATH, "rb") as fh:
        if fh.read() != TEXT.encode("utf-8"):
            raise SystemExit("round-trip check failed: entry.txt differs")
    print(TEXT)


if __name__ == "__main__":
    main()
