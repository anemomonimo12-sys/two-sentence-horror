"""Two-Sentence Horror entry.

Writes one original two-sentence horror story to /output/entry.txt.
"""

import os

STORY = (
    "The flat below mine has stood empty since March, yet every night at three "
    "in the morning someone down there plays the same piano piece, always "
    "stopping on the same unfinished note. "
    "This morning the landlord knocked to ask me, very politely, to please stop "
    "playing it after midnight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY + "\n")


if __name__ == "__main__":
    main()
