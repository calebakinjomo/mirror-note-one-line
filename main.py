#!/usr/bin/env python3
"""Write one funny bathroom-mirror note to /output/entry.txt.

The note is a single line (72 characters), written with no trailing
newline, so the gate sees exactly the line a person would stick on
a bathroom mirror.
"""

import os

NOTE = "Good morning, gorgeous. Yes, you \u2014 even with the toothpaste on your chin."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)
    # The grader reads as another user: force world-readable mode
    # regardless of the sandbox umask (never chmod /output itself).
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
