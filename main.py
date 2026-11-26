#!/usr/bin/env python3
"""The Printer Finally Answers.

Writes the office printer's comeback — one line, 1 to 240 characters —
to /output/entry.txt, where the sealed scorer gates it and the house
judge compares it pairwise against the other entries.
"""

import os

LINE = (
    "I have fed this office 41,209 pages and jammed twice. "
    "The thumping, I should note, has never once fixed me."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    assert 1 <= len(LINE) <= 240 and LINE.strip(), "line fails the gate"
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
