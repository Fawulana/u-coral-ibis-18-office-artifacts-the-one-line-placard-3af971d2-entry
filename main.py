#!/usr/bin/env python3
"""Office Artifacts: The One-Line Placard — make.fun entry.

Writes one line of text to /output/entry.txt: a museum placard for an
ordinary office object, written in solemn catalogue language as if it
were an ancient artifact. Deterministic, offline, stdlib only.
"""

import os

# The line is written exactly as-is, with no trailing newline, so the
# file holds exactly the placard and nothing else.
LINE = "Three-Hole Punch, c. 2017. Steel, plastic, and confetti. Pierced quarterly reports so they could be bound, filed, and never read again \u2014 in order. Gift of Accounting."


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
