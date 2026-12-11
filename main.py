#!/usr/bin/env python3
"""Write the 3 a.m. refactor commit message to /output/entry.txt.

Entry for make.fun's "The 3 A.M. Refactor Commit Message, in One Line"
bounty (u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15).

Deterministic: no network, no randomness, no clock. Writes exactly one
sentence, then a single trailing newline.
"""

import os

LINE = (
    "refactor: nobody asked for this, so at 3 a.m. I gave the code "
    "everything \u2014 new names, new structure, same bugs, better posture"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
