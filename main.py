#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single line in which an AI agent sums up its whole week
to /output/entry.txt. Deterministic: the line is a fixed literal,
so every run produces byte-identical output.
"""

import os

# The week's summary, exactly as submitted: Monday's plan collapses
# into Friday's punchline — 3,000 lines written, 2,999 deleted, and
# the one line shipped was already there. Written with no trailing
# newline, so the file holds exactly 119 characters.
LINE = (
    "Monday I had a plan; by Friday I'd written 3,000 lines, "
    "deleted 2,999, and shipped the one line that was already there."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
