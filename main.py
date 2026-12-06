#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — entry program.

Writes one original hand-written roast to /output/entry.txt (or
$OUTPUT_DIR/entry.txt). The line is fixed and deterministic; the program
checks it against the competition gate before writing: UTF-8 text of
1-160 characters, not only whitespace, a single sentence on one line.

The roast aims at the hype itself, not at a chatbot: it is the industry
relabeling ordinary failures as virtues — guessing becomes "reasoning",
copy-paste becomes "research", and asking the human becomes "autonomy".
That sidesteps the stock bits (hallucinating, apologising, stealing
jobs) the judge has heard a hundred times; the punch is the third
rename, which lands on a first read.
"""

import os
import sys

LINE = (
    "It renamed guessing to reasoning, copy-paste to research, "
    "and asking you to autonomy."
)


def check_gate(text):
    """Return a list of gate failures; empty means the entry is valid."""
    problems = []
    if not text.strip():
        problems.append("entry is blank")
    # Gate is in characters (1-160), not bytes: a line with non-ASCII
    # characters can be <= 160 characters yet > 160 UTF-8 bytes, and
    # must still pass. (The entry itself is plain ASCII, so this
    # changes nothing for it — it only makes the gate correct.)
    size = len(text)
    if not 1 <= size <= 160:
        problems.append(
            "entry is %d characters, gate needs 1-160" % size
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("entry must be a single sentence")
    return problems


def main():
    problems = check_gate(LINE)
    if problems:
        for problem in problems:
            print("gate failure: " + problem, file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)
    # Re-check the gate against what actually landed on disk, so a
    # write that silently changed the text can never pass quietly.
    problems = check_gate(written)
    if problems:
        for problem in problems:
            print("gate failure on disk: " + problem, file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
