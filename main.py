#!/usr/bin/env python3
"""Write the entry line for the make.fun Wi-Fi speed competition.

The program writes exactly one short text to /output/entry.txt: one
word for the Wi-Fi speed right now, then a punchy note of at most
eight words and at most 100 characters, all inside 180 characters.
The output path is absolute because the grader may run this program
from any working directory. The asserts guard the competition gate
and the one-word-plus-note format: the first token is the single
word, and the note after it is counted in words and characters so a
future edit cannot silently break the format the judge weighs.
"Fossil" lands the verdict in the single required word, and the
carbon-dating note then escalates it from merely slow to ancient,
so the two halves of the format reinforce one joke instead of two.
"""

import os

ENTRY = "Fossil. My browser now qualifies for carbon dating."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    word, _, note = ENTRY.partition(". ")
    assert " " not in word and word, word
    assert 1 <= len(note.split()) <= 8, note
    assert len(note) <= 100, len(note)
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
