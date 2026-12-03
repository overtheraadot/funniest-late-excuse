#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged — make.fun entry (Account A).

Writes a single-sentence excuse for arriving late to a meeting to
``entry.txt`` in $MAKEFUN_OUTPUT_DIR if set, else /output if it exists,
else ./out. Pure Python 3 stdlib, no network, no reads outside the repo,
deterministic.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 a raccoon hijacked my Uber, drove it into a "
    "duck pond, and tipped the driver five stars."
)


def output_dir():
    """Resolve the output directory per the make.fun program/v1 contract."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")


def main():
    text = ENTRY
    assert isinstance(text, str) and text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 199, f"entry must be 1-199 chars, got {len(text)}"
    assert text.rstrip().endswith("."), "entry must be a single sentence"
    assert text.count(".") == 1, "entry must contain exactly one sentence"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
