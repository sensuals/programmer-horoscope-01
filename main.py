#!/usr/bin/env python3
"""Write the chosen programmer horoscope to /output/entry.txt.

Stdlib only, no network, deterministic: the line is a literal.
"""

import os

LINE = "Libra: Sunday's 2 a.m. will happen twice, and so will your cron job, your invoice email, and the apology you already sent once."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
