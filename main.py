#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Keys Locked Themselves Inside - One-Sentence Excuse.

Writes exactly one sentence -- the excuse the keys themselves would make --
to /output/entry.txt.
"""

import os
import sys

SENTENCE = (
    "I didn't mean to lock you out \u2014 I was in your coat pocket when the latch "
    "clicked, and after hauling your groceries up three flights, I just wanted "
    "five minutes alone with the spare key."
)

TERMINATORS = ".!?"


def validate(sentence: str) -> None:
    """Fail loudly unless the sentence is one sentence of 1-200 characters."""
    if not sentence or sentence.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if len(sentence) > 200:
        raise ValueError(f"entry is {len(sentence)} characters, over the 200 limit")
    stripped = sentence.strip()
    if any(ch in "\n\r\t" for ch in stripped):
        raise ValueError("entry must be a single line with no newline or tab")
    body = stripped.rstrip(TERMINATORS)
    if any(ch in TERMINATORS for ch in body):
        raise ValueError("entry must be exactly one sentence")
    if not stripped.endswith(tuple(TERMINATORS)):
        raise ValueError("entry must end with sentence-ending punctuation")


def main() -> int:
    validate(SENTENCE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    # Read back what was actually written and re-validate it.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != SENTENCE:
        raise ValueError("written entry does not match the validated sentence")
    validate(written)
    print(f"wrote {len(SENTENCE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
