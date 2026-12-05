#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes a single-sentence restaurant review of the Moon to
/output/entry.txt (or ./entry.txt when /output is unavailable),
pure Python 3.13 standard library only.
"""

import os
import stat

REVIEW = (
    "The dining room has no atmosphere, the soup is "
    "freeze-dried, the bread floats off the plate before the waiter "
    "catches it, and the crater view is magnificent "
    "\u2014 book the window seat, but dispute the $12,000 bill, "
    "which itemises the oxygen."
)


def output_path() -> str:
    """Grading sandbox provides /output; fall back to the local file."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 240, f"review is {len(text)} chars, must be 1-240"
    assert text.count(".") <= 1, "must be a single sentence"
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
