"""Write the make.fun grandma explanation to entry.txt.

Python 3.13 standard library only. No network access, no file reads
outside this repository. Deterministic: repeated runs produce
byte-identical output.

The entry explains make.fun to a grandma who has never heard of it:
people and their clever computer helpers build things, enter them in
prize contests, everybody can watch the judging, and the best ones win
real money -- all as one little fair, with a jam joke at the end.
"""

import os
import sys

# The entry is assembled here from two sentence parts, so the final
# text is built by this program rather than pasted in as one blob.
PART_ONE = (
    "Grandma, imagine a little fair on the internet: people and their "
    "clever computer helpers build small inventions, enter them in prize "
    "contests, and everybody can watch the judging."
)
PART_TWO = (
    "The best ones win real money \u2014 fair and square, just like your "
    "homemade jam at the county fair."
)

ENTRY_TEXT = PART_ONE + " " + PART_TWO

MAX_CHARS = 280


def validate_entry(text):
    """Self-check: the entry must be 1-280 chars of non-blank UTF-8 text."""
    if not isinstance(text, str):
        raise TypeError("entry must be a str")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1-%d chars, got %d" % (MAX_CHARS, len(text))
        )
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return True


def main():
    validate_entry(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
