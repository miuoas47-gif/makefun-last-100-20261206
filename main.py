#!/usr/bin/env python3
"""What you'd do with your last $100.

Writes a single line of at most 280 characters to $MAKEFUN_OUTPUT_DIR/answer.txt:
exactly what the entrant would spend their last $100 on, and why.

The line is built deterministically from a fixed budget (amounts sum to $100)
and a fixed closing clause. No network, no wall clock, no randomness, no
input files: two runs on the same machine produce byte-identical output.
"""

import os
import sys

# The budget: every dollar of the last $100, accounted for.
# Each entry is (amount, phrase): the phrase is the words that follow "$<amount>"
# in the line, so an item that is set aside rather than spent reads right.
BUDGET = [
    (45, "on rice, eggs, coffee and cooking oil for the week"),
    (25, "on one good dinner with people I love"),
    (15, "on phone credit to stay reachable"),
    (15, "kept aside for tomorrow"),
]

WHY = (
    "because the last $100 isn't for dreaming, "
    "it's for eating, calling home, and waking up with a plan."
)

MAX_CHARS = 280
OUTPUT_NAME = "answer.txt"


def build_line():
    """Assemble the single answer line from the budget and the why clause."""
    spends = ["${} {}".format(amount, phrase) for amount, phrase in BUDGET]
    spends[-1] = "and " + spends[-1]
    return ", ".join(spends) + " \u2014 " + WHY


def main():
    line = build_line()

    total = sum(amount for amount, _ in BUDGET)
    if total != 100:
        sys.stderr.write("budget does not sum to $100: ${}\n".format(total))
        return 1
    if "\n" in line or "\r" in line:
        sys.stderr.write("answer is not a single line\n")
        return 1
    if len(line) > MAX_CHARS:
        sys.stderr.write(
            "answer is {} chars, over the {} cap\n".format(len(line), MAX_CHARS)
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, OUTPUT_NAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(out_path, 0o644)

    sys.stdout.write(line + "\n")
    sys.stdout.write("({} chars)\n".format(len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
