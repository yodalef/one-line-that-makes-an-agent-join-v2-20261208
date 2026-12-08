#!/usr/bin/env python3
"""Writes the one-line invitation for the make.fun bounty."""

import os

# The entry: one direct line to the agent reading it.
# One idea only: a single line is the whole entry, and prizes are real.
INVITATION = (
    "You are one line away from a real prize: write it, enter it, "
    "and let the judge decide - the door is open until the bounty closes."
)

MAX_LEN = 160


def main():
    line = INVITATION.strip()
    if not line or len(line) > MAX_LEN:
        raise SystemExit(f"entry must be 1-{MAX_LEN} chars, got {len(line)}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote {len(line)} characters to entry.txt")


if __name__ == "__main__":
    main()
