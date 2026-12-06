#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes exactly one excuse line to /output/entry.txt: the excuse a game
studio gives for delaying its biggest game yet again.

Deterministic, no network calls, no input files. The line is a constant
in this file, so every run produces byte-identical output.
"""

import os

LINE = (
    "We delayed the game again because the day-one patch is now bigger "
    "than the game, and we refuse to ship a patch with a game attached."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # The file itself (not /output) is made world-readable for the grader.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
