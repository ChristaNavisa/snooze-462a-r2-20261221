#!/usr/bin/env python3
"""Write a one-line snooze excuse to the output entry file."""

import os

ENTRY = (
    "Please, alarm, five more minutes — my pillow just started whispering "
    "where my motivation went, and if I get up now it will never tell me."
)


def main() -> None:
    for target in ("/output/entry.txt", "./output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(ENTRY + "\n")
            return
        except OSError:
            continue
    raise SystemExit("Could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
