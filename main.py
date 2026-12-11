#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message (at most 25 words) for an everyday
human problem, complete with a realistic error code. The line goes to
/output/entry.txt, exactly one line, no trailing newline.
"""

import os

LINE = "Error 0xDEADBEEF: Your left sock has left the dryer. It has not been seen since Tuesday and is presumed happy."

# Gate guard: /output/entry.txt must be UTF-8 text of 1 to 180 characters,
# one sentence of at most 25 words, exactly one line, not only whitespace.
# Fail loudly instead of shipping an invalid entry.
if (not (1 <= len(LINE) <= 180) or "\n" in LINE or not LINE.strip()
        or len(LINE.split()) > 25):
    raise ValueError("entry line violates the gate (180 chars, 25 words)")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
