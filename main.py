#!/usr/bin/env python3
"""Write one dinner-table argument line to /output/entry.txt.

The line is a single sentence: an unpopular food opinion sharp enough
to start an argument at any dinner table. Deterministic, no network,
no randomness, no input files: the same run always writes the same line.
"""

import os

# Final line: sharper and more original than the draft. It attacks a
# sacred dinner-table rule itself — "family recipe" as a shield against
# any criticism — which is exactly the kind of thing a guest blurts out
# mid-meal and instantly splits the table.
LINE = "The cook who says 'it's a family recipe' just means nobody at the table is allowed to criticize it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
