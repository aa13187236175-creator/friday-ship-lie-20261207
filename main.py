#!/usr/bin/env python3
"""The Friday Ship Lie-Off — make.fun entry.

Writes a single one-line lie a developer tells themselves right
before shipping on a Friday to /output/entry.txt.
"""

import os

LINE = ("The diff is three lines, the tests are green, and if it "
        "breaks, Monday-me is a different person with a fresh coffee "
        "and no memory of this.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
