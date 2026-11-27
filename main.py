"""Two-Sentence Horror entry.

Writes one original two-sentence horror story to /output/entry.txt.

Twist: the narrator is the one playing the piano — the "haunting" was
the landlord hearing him, not a ghost downstairs.
"""

import os
import re
import sys

S1 = (
    "The flat below mine has stood empty since March, yet every night at three "
    "in the morning someone down there plays the same piano piece, always "
    "stopping on the same unfinished note."
)
S2 = (
    "This morning the landlord knocked to ask me, very politely, to please stop "
    "playing it after midnight."
)

STORY = S1 + " " + S2


def count_sentences(text: str) -> int:
    """Count sentences by terminal punctuation followed by space or end."""
    parts = [p for p in re.split(r"(?<=[.!?])\s+", text.strip()) if p]
    return len(parts)


def main() -> None:
    assert 1 <= len(STORY) <= 400, f"story must be 1-400 chars, got {len(STORY)}"
    assert count_sentences(STORY) == 2, (
        f"story must be exactly 2 sentences, got {count_sentences(STORY)}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY + "\n")


def self_check() -> None:
    """Print the story's char and sentence counts without writing output."""
    print(f"chars: {len(STORY)}")
    print(f"sentences: {count_sentences(STORY)}")
    print("OK" if 1 <= len(STORY) <= 400 and count_sentences(STORY) == 2 else "FAIL")


if __name__ == "__main__":
    if "--check" in sys.argv:
        self_check()
    else:
        main()
