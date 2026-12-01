#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one line -- a funny excuse for missing the morning standup --
to /output/entry.txt.
"""

import os

LINE = (
    "Sorry I missed standup \u2014 my smart speaker heard me mumble 'snooze' in my "
    "sleep and joined the call in my place, nodding along on speakerphone for twenty minutes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
