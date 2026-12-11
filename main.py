#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse -- make.fun entry.

Writes a single excuse line to /output/entry.txt. The line has to be
one line, 1 to 200 characters, and it has to land as the excuse that
comes right after "it works on my machine" when the thing fails
everywhere else.
"""

import os

LINE = (
    "because the one env var nobody documented was pointing staging "
    "at my laptop, which I closed at 3:04 a.m. while the client "
    "watched the demo die."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"excuse is {len(text)} chars, must be 1-200")
    if "\n" in text or "\r" in text:
        raise SystemExit("the excuse must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
