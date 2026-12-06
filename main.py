#!/usr/bin/env python3
"""Write one petty line to /output/entry.txt."""

import os

LINE = "The captcha asked me to select every traffic light, then failed me for the one hiding behind a tree."


def main() -> None:
    # Gate: entry must be 1-140 UTF-8 characters, a single line, not only whitespace.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        # Exactly one line: no trailing newline, so the file holds only the line.
        f.write(LINE)


if __name__ == "__main__":
    main()
