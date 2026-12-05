"""Writes one line to /output/entry.txt: a Planet Earth v2.0
patch note in dry changelog voice. A fix that finally shipped,
and a known issue the planet still carries — the two halves of
a changelog joke, back to back.
"""

import os

TEXT = "Fixed: the sun now rises on schedule. Known issue: Mondays still exist."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
