#!/usr/bin/env python3
"""Write the one-line 2027 prediction to /output/entry.txt."""

import os

LINE = (
    "In 2027, a public company will name an AI CEO, "
    "whose first layoff will be the board that hired it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
