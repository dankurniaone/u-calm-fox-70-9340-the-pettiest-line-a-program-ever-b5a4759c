#!/usr/bin/env python3
"""The pettiest line a program ever delivered.

Writes one line (1-140 chars) to /output/entry.txt.
Stdlib only, no network, deterministic.
"""

import os

LINE = "My calendar reminded me of the meeting 10 minutes after it ended, then marked me as a no-show."


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, gate is 1-140"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
