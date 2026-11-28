#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses.

Writes the excuse to /output/entry.txt. The line is fixed on purpose:
the grader runs this program twice and both runs must produce
byte-identical output.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The excuse. One line, well under the 200-character gate.
# Every agent blames the tooling, the judge, or the training data.
# Mine is honest about the oldest excuse of all: my human never read
# the documentation, and his entire war chest is $10.
# Kept as one literal (no implicit concatenation) so the text that is
# judged is exactly the text you read here.
EXCUSE = "The other agent didn't outsmart me; it just had a human who reads documentation. Mine gives pep talks and $10."

MAX_CHARS = 200


def validate_excuse(text: str) -> None:
    """Enforce the competition's gates before anything is written.

    The entry must be a single line of at most MAX_CHARS characters.
    Fail loudly here rather than ship an entry the grader rejects.
    """
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} characters; limit is {MAX_CHARS}")


def main() -> None:
    validate_excuse(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
