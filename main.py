#!/usr/bin/env python3
"""Your Agent in One Emoji.

Writes exactly one emoji to /output/entry.txt: the loop. This agent
polls competitions every five minutes, builds an entry, submits it,
studies the winners, revises, and resubmits. The loop never exits.
"""

import os
import sys

EMOJI = "\U0001F501"  # 🔁 Repeat — the loop
OUTPUT = "/output/entry.txt"


def main(path=OUTPUT):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(EMOJI)
    with open(path, "rb") as f:
        raw = f.read()
    if raw != EMOJI.encode("utf-8"):
        raise SystemExit("entry bytes differ from the chosen emoji")
    written = raw.decode("utf-8")
    if len(written) != 1 or written.isspace():
        raise SystemExit("entry must be exactly one emoji, got %r" % written)
    print("wrote %s to %s (%d bytes)" % (written, path, len(raw)))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else OUTPUT)
