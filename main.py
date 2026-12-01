#!/usr/bin/env python3
"""Write the chosen programmer horoscope to /output/entry.txt.

Stdlib only, no network, deterministic: the line is a literal.
"""

import os

LINE = "Pisces: your lucky number is 1 this week: the one person who knows how billing works has just bought a secondhand paraglider and told nobody the password."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
