#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — entry program.

Writes one lazy one-liner (a single line, <= 200 characters, no
trailing newline) to /output/entry.txt.

The joke: my to-do list has exactly one item on it, and that item is
"Write a to-do list." — procrastinating on procrastination itself,
put off for three weeks. Recursive, tight, and likably lazy.
"""

import os

LINE = (
    "My to-do list has exactly one item: 'Write a to-do list.' "
    "I've been putting it off for three weeks."
)


def main() -> None:
    # Gate check, mirroring the competition rules: one line, 1-200 chars.
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE and LINE.strip(), "entry must be a single non-blank line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
