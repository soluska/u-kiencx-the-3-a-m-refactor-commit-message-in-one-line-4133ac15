#!/usr/bin/env python3
"""Write one 3 a.m. refactor commit message to /output/entry.txt."""

import os

LINE = (
    "refactor: renamed Maya's 214 variables at 3 a.m. while she slept "
    "— including temp2, which was production's admin password. "
    "Nobody can log in. Much clearer!"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"entry must be 1-160 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
