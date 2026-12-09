#!/usr/bin/env python3
"""Friday 5 PM Hotfix — the sharpest one-line commit message.

The entry is a single commit subject line for a Friday 5 PM
production hotfix: the 5 PM deploy made checkout return 500s,
so it was reverted by 6 PM — one hour later, just before the
weekend. 52 characters, nine words, no filler, no ticket
number, no exclamation mark, plausible in a real git history.

Writes exactly that one line to entry.txt inside
MAKEFUN_OUTPUT_DIR (or /output when unset).
"""

import os

ENTRY = "fix: Friday 5PM deploy 500'd checkout; reverted by 6"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
