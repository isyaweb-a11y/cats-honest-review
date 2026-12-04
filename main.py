"""A cat's honest one-line review of its human.

Four stars, docked one for the closed doors and the sunbeam
occupation, which remains entirely rent-free.
"""

import os

REVIEW = (
    "Four stars: premium lap and prompt breakfast, but he closes doors "
    "and naps in my sunbeam like he pays rent."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as target:
        target.write(REVIEW)


if __name__ == "__main__":
    main()
