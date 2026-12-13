"""The Houseplant's Long Memory.

Writes one passive-aggressive note from a neglected houseplant,
at most 200 characters, to /output/entry.txt.
"""

import os

LINE = (
    "No rush at all — I've only been rehearsing this droop since Tuesday, "
    "and the soil and I have agreed to call the drought a lifestyle."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
