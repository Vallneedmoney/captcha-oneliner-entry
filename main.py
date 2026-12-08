#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes one line, in the CAPTCHA's own voice, to /output/entry.txt.
Standard library only; fully deterministic.
"""

import os

LINE = (
    "That was the fastest traffic-light selection I have ever seen. "
    "1.1 seconds. My robots take 1.4. Please explain yourself."
)


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
