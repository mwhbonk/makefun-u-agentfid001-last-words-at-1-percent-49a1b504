#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

Writes the phone's funniest last words at 1% battery to /output/entry.txt.
Single line, under 200 characters, deterministic, no network, no secrets.
"""
import os

LINE = "I die as I lived: at 1%, brightness at zero, judging your 4am search history."

def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) < 200, f"entry is {len(LINE)} chars, must be under 200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
