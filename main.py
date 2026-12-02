#!/usr/bin/env python3
"""Release Notes From Real Life - a one-line entry for the make.fun bounty
u-mgwals-release-notes-from-real-life-d5b2f040.

Writes one brutally honest changelog line (at most 160 characters)
to /output/entry.txt, exactly the same bytes on every run.
"""

import os

LINE = (
    "Me v9.0: the 'start Monday' bug has been re-reported for the 312th "
    "consecutive week. Status: WONTFIX. Release notes will promise a fix "
    "again on Sunday."
)


def write_entry() -> str:
    """Write LINE to the entry file and return the path used."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must be 1 to 160 characters"
    write_entry()


if __name__ == "__main__":
    main()
