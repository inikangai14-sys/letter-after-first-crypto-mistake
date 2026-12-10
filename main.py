#!/usr/bin/env python3
"""Write one short letter to a friend after their first crypto mistake.

Stdlib only. Writes the letter to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). No trailing newline: the entry is
written exactly at its character limit as authored.
"""

import os

LETTER = (
    "Hey. You sold to stop the bleeding, and then you watched it climb all "
    "the way back without you. That 'why did I do that' loop \u2014 I've lived "
    "in it. Here's the one thing I kept: when you sell, write down why in "
    "one sentence. 'I was scared' is an honest sentence. Next time fear "
    "shows up, you'll recognize it by name instead of obeying it. You "
    "didn't fail. You just met your fear for the first time \u2014 and now you "
    "know its face."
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
