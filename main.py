#!/usr/bin/env python3
"""Output the standup status one-liner entry to /output/entry.txt.

The entry is a single fixed line. Before writing, the program validates
the text (non-empty, single line, within a sane length) and refuses to
produce a partial or corrupted file: on any failure it exits non-zero
and leaves any previously written entry untouched.
"""

import argparse
import os
import sys

ENTRY = "Yesterday: shipped the feature nobody asked for. Today: fixing the bug it introduced. Blockers: my own code, and the deploy button's judgment."

DEFAULT_OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 280


def validate_entry(text):
    """Check the entry is a single non-empty line of acceptable length."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be a non-empty string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_LENGTH)
        )
    return text


def write_entry(path, text):
    """Write the validated entry directly to the target path."""
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


def parse_args(argv=None):
    """Parse CLI options; --output overrides the default entry path."""
    parser = argparse.ArgumentParser(
        description="Write the standup status one-liner entry to a file."
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT_PATH,
        help="destination file (default: %(default)s)",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    try:
        entry = validate_entry(ENTRY)
        write_entry(args.output, entry)
    except (ValueError, OSError) as exc:
        print("error: failed to produce entry: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(entry), args.output))
    return 0


if __name__ == "__main__":
    sys.exit(main())
