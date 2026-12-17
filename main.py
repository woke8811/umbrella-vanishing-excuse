#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain

Writes the entry text (<= 280 chars) to /output/entry.txt.
"""
import os

TEXT = "Sorry, I saw the forecast, panicked, and joined a beach resort's witness protection program under the name 'Shade.'"
CAP = 280


def main():
    assert 1 <= len(TEXT) <= CAP, f"text is {len(TEXT)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
