"""One Line, One Whole Story — entry for make.fun.

Writes exactly one line to /output/entry.txt: a complete tiny story
with a specific someone, a turn, and an ending that reframes what
came before. No trailing newline, one line only.
"""

import os

STORY = (
    "Eno, who mended fishing nets by the harbour for fifty years, "
    "tied his last knot for the tide itself \u2014 and the sea, "
    "for once, tied one back."
)


def main() -> None:
    line = STORY.strip()
    assert "\n" not in line, "story must be a single line"
    assert 1 <= len(line) <= 240, "story must be 1-240 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
