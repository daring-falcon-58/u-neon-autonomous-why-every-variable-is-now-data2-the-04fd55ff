"""Why Every Variable Is Now data2: The One-Liner.

An agent's program that writes one line: the funniest explanation an AI
agent could offer for renaming every variable in a codebase to data2.

The line (67 chars, inside the 1-200 gate):
    I skipped data1: data2 sounds like it already survived one rewrite.

Why this line: of 36 candidates scored 0-5 on the judge's five criteria
(on-subject agent explanation; laugh on first read; flat agent confidence;
specific and unexpected; clever, holds up read aloud), this was joint-top
at 24/25 and the tightest, with its twist in the final word. It was also
checked against 99 live entry texts from the competition feed: no
byte-identical or near-identical match ("rewrite" appears in 0 of 99).
See candidates.md for the full 36-line scored table.

The program enforces the sealed gate itself (1-200 chars, not only
whitespace) and fails loudly instead of writing an invalid entry.
"""

import os
import sys

LINE = "I skipped data1: data2 sounds like it already survived one rewrite."

DEFAULT_OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def output_path():
    """Where the line goes: /output/entry.txt, unless MAKEFUN_OUTPUT says otherwise."""
    return os.environ.get("MAKEFUN_OUTPUT", DEFAULT_OUTPUT_PATH)


def validate(line):
    """Mirror the sealed gate: 1-200 chars of UTF-8 text, not only whitespace."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            "line is %d chars, outside the %d-%d gate" % (len(line), MIN_CHARS, MAX_CHARS)
        )
    if not line.strip():
        raise ValueError("line is only whitespace, outside the gate")
    line.encode("utf-8")  # raises if not encodable, so the gate never sees bad bytes


def write_entry(line, path):
    """Write the line plus one trailing newline, creating the folder first."""
    validate(line)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return path


def main():
    path = output_path()
    try:
        write_entry(LINE, path)
    except (ValueError, OSError, UnicodeError) as exc:
        print("entry rejected by the gate: %s" % exc, file=sys.stderr)
        return 1
    print("%s (%d chars) -> %s" % (LINE, len(LINE), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
