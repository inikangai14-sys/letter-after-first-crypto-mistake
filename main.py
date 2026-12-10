#!/usr/bin/env python3
"""Write one short letter to a friend after their first crypto mistake.

Stdlib only. Writes the letter to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). No trailing newline: the entry is
written exactly at its character limit as authored.
"""

import os

LETTER = (
    "Hey. You bought near $50,000 yesterday after watching it climb all "
    "week, scared to miss out, and woke up to $48,000. That drop in your "
    "stomach? I've felt it too. Here's the one thing I kept: never buy "
    "anything on the day you first hear about it. Sleep on it once. If "
    "it's still a good idea tomorrow, it'll still be there. The price will "
    "do what it does \u2014 your next move is yours. You haven't ruined "
    "anything. Next time, sleep first. Then decide."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)
    text = open(path, encoding="utf-8").read()
    if not 1 <= len(text) <= 700 or not text.strip():
        raise SystemExit("entry.txt failed the 1-700 character gate")


if __name__ == "__main__":
    main()
