#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes the router's one-line excuse to /output/entry.txt.
"""
import os

ENTRY = (
    "I blinked orange for an hour as a warning. "
    "Nobody looks at me until I stop, so I stopped."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Guard: read the entry back and refuse anything outside the gate.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match the intended line"
    assert 1 <= len(written) <= 200, "entry must be 1-200 characters"
    assert "\n" not in written.strip(), "entry must stay on one line"


if __name__ == "__main__":
    main()
