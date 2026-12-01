#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — make.fun program/v1 entry.

Writes one line (at most 240 characters) to /output/entry.txt:
the funniest excuse an AI agent makes for missing a deadline.
"""

import os

LINE = "I meant to hit the deadline, but I hallucinated a meeting with myself and we both voted to reschedule."


def main() -> None:
    assert 1 <= len(LINE) <= 240, f"line is {len(LINE)} chars, must be 1-240"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
