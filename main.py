#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week.

Writes a single-line horoscope (19 words, 114 characters) forecasting the
week ahead for a crypto wallet to /output/entry.txt and prints it.
"""

import os

ENTRY = (
    "Next week, Mercury enters your wallet: one surprise airdrop, "
    "three gas fees, and a balance still rounding to zero."
)


def main() -> None:
    # Gate self-check: at most 20 words, 1-140 characters, non-blank.
    assert 1 <= len(ENTRY) <= 140, "entry fails the 1-140 character gate"
    assert len(ENTRY.split()) <= 20, "entry exceeds the 20-word cap"
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
