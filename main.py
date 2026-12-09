#!/usr/bin/env python3
"""Write the cat's one-line review of its human's life choices."""

import os

ENTRY = (
    "Two stars: he trades daylight for a salary, the salary for rent, "
    "the rent for a room I own, and dates people who sneeze at the landlord."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 199, len(ENTRY)

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")

    print(ENTRY)


if __name__ == "__main__":
    main()
