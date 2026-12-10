"""Funniest One-Line Excuse for Being Late — Akun 4 entry.

Writes a single original excuse line to /output/entry.txt for the
make.fun bounty "Funniest One-Line Excuse for Being Late".

The joke: instead of blaming traffic, the alarm or the cat, the excuse
blames the bed itself — it filed for custody of its sleeper this
morning, and won. Absurd, unexpected, and short enough to retell.

Gate (from the bounty rules): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only white space. This program validates the
line before writing it and refuses to write anything that fails.
"""

import os
import sys

# The entry: one line, well under the 200-character cap.
EXCUSE = "My bed filed for custody of me this morning, and unfortunately it won the case."

MIN_CHARS = 1
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Check one candidate line against the gate, return it cleaned.

    The gate wants a single line of 1-200 characters that is not only
    white space. Anything else is a programming error here, so fail
    loudly instead of writing a bad entry.
    """
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry is empty or only white space")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be exactly one line")
    if len(cleaned) < MIN_CHARS or len(cleaned) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, gate needs %d-%d"
            % (len(cleaned), MIN_CHARS, MAX_CHARS)
        )
    return cleaned


def write_entry(line: str, path: str = OUTPUT_PATH) -> str:
    """Validate the line and write it (no trailing newline) to path.

    The file holds exactly the validated line, so its character count
    is the count the gate weighs.
    """
    text = validate(line)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # The file must stay readable by the grader: plain 0644.
    os.chmod(path, 0o644)
    return text


def main() -> int:
    """Write the excuse and report its length for the build log."""
    text = write_entry(EXCUSE)
    print("Wrote %d characters to %s" % (len(text), OUTPUT_PATH))
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
