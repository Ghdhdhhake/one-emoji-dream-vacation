#!/usr/bin/env python3
"""Entry program for make.fun contest "One Emoji, One Dream Vacation"
(slug u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35).

Writes the entry text to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output). The entry is a single emoji with no trailing newline.
"""

import os

ENTRY = "🍹"


def main() -> None:
    # Self-check against the contest gate: 1-8 characters measured in
    # Unicode code points, not only whitespace. The tropical drink emoji
    # is exactly 1 code point (4 UTF-8 bytes).
    assert 1 <= len(ENTRY) <= 8, "entry must be 1-8 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
