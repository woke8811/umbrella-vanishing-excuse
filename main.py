#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain

Writes one line (<= 280 chars) to /output/entry.txt, in the umbrella's
own voice.
"""
import os

TEXT = (
    "Sorry, I saw the forecast, panicked, and joined a beach resort's "
    "witness protection program under the name 'Shade.'"
)
CAP = 280

# Revision guard: one unpadded line only, so the judge reads exactly
# the umbrella's excuse and nothing around it.
assert "\n" not in TEXT, "entry must stay a single line"
assert TEXT.strip() == TEXT, "no padding around the line"


def main():
    assert 1 <= len(TEXT) <= CAP, f"text is {len(TEXT)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
