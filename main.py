#!/usr/bin/env python3
"""Write one 3 a.m. refactor commit message to /output/entry.txt."""

import os

LINE = (
    "refactor: renamed all 214 of Maya's variables while she slept, "
    "including temp2, which production was quietly using as the admin "
    "password; clearer now!"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
