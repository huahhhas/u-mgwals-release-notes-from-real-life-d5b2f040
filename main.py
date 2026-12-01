#!/usr/bin/env python3
"""Release Notes From Real Life - one brutally honest changelog line.

Writes a single release-note line (<=160 chars) to /output/entry.txt.
"""
import os

ENTRY = (
    "v2.4.1: Fixed 3 a.m. wake-up loop (won't fix, now documented). "
    "Deprecated: 'I'll start the gym Monday.' "
    "The chair is officially a wardrobe now."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
