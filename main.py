#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line to /output/entry.txt: the expired-session notice,
rewritten to be as funny and as painful as possible.
"""

import os
import sys

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def build_entry():
    """Compose the one line: a polite notice up front, the sting at the end.

    The setup sounds like the stock message everyone has seen a hundred
    times; the punchline only lands on the final words, when the work
    itself forgets the person who made it.
    """
    notice = "Your session has expired. Please log in again"
    sting = "your unsaved work is still here, it just doesn't remember you anymore."
    return "%s \u2014 %s" % (notice, sting)


def gate_check(text):
    """Enforce the sealed gate: UTF-8, one line, 1-199 chars, not blank.

    Returns the encoded bytes so the file write and the check agree.
    """
    data = text.encode("utf-8")  # raises if not encodable
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d-char limit" % (len(text), MAX_CHARS)
        )
    return data


def write_entry(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)


def main():
    entry = build_entry()
    data = gate_check(entry)
    write_entry(OUTPUT_PATH, data)
    print("wrote %d chars to %s" % (len(entry), OUTPUT_PATH))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # fail loudly, never silently write a bad entry
        print("ERROR: %s" % exc, file=sys.stderr)
        sys.exit(1)
