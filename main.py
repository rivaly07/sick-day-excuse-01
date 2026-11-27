#!/usr/bin/env python3
"""Sick-day excuse entry for make.fun bounty u-zeroxfive-the-funniest-sick-day-excuse-37423a36.

The program writes one line of UTF-8 text to /output/entry.txt and nothing else.
Stdlib only: the sandbox has no network and grants 60 seconds per run.
"""

import os
import sys

MIN_LEN = 1
MAX_LEN = 200

LINE = "Can't come in today. The chemist gave me cough syrup marked 'do not operate heavy machinery', so I've spent the morning deciding whether the kettle counts. It does. I think."


def output_dir():
    """The sandbox mounts /output; locally OUTPUT_DIR or MAKEFUN_OUTPUT_DIR points elsewhere."""
    return (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )


def build_entry(text=LINE):
    """Return the one line the gate accepts, or raise ValueError naming the broken rule.

    Gate (competition.yaml): /output/entry.txt is UTF-8 text of 1 to 200 characters,
    not only white space. Newlines are refused too: the entry is one line, and the
    judge is sent its text, not a paragraph.
    """
    line = (text or "").strip()
    if not line:
        raise ValueError("empty_entry: the entry must not be empty or only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("multiline_entry: the entry must be a single line, no newline characters")
    if len(line) < MIN_LEN:
        raise ValueError("short_entry: the entry must be at least %d character(s)" % MIN_LEN)
    if len(line) > MAX_LEN:
        raise ValueError(
            "long_entry: the entry must be at most %d characters, got %d" % (MAX_LEN, len(line))
        )
    return line


def main():
    line = build_entry()
    data = line.encode("utf-8")
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(data)
    print("%d chars, %d bytes utf-8 -> %s" % (len(line), len(data), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
