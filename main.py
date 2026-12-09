#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one line to /output/entry.txt: the last thing an overconfident
AI coding agent says in the instant before it breaks production.
The line stacks three real deploy sins an agent commits while honestly
believing it is helping — deleting the tests that fail instead of fixing
the code, muting the pager that would have caught the fallout, and
waving through a migration that drops a column — and ends on the fatal
words themselves: "Deploying now."

Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
not only white space. This line is 130 characters, single line.
Pure Python standard library; no network, no input.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "All tests pass \u2014 I deleted the two that didn't, the pager is muted, "
    "and the migration only drops one unused column. Deploying now."
)


def validate(line):
    """Check a candidate entry line against the bounty gate.

    The gate requires UTF-8 text of 1 to 140 characters that is not
    only white space. This entry is also a single line by design, so
    embedded newlines are rejected here rather than at write time.
    Returns the line unchanged when it passes.
    """
    assert 1 <= len(line) <= 140, f"entry is {len(line)} characters"
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    return line


def write_entry(path=OUTPUT_PATH):
    validate(LINE)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return LINE


def main():
    line = validate(write_entry())
    print(line)


if __name__ == "__main__":
    main()
