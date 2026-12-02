"""The Houseplant's Complaint, One Line.

Writes the single text message a houseplant sends its owner after
a week without water to /output/entry.txt.
"""

import os

ENTRY = "You watered the lawn, the car, and your hair. Me? I'm decorative, apparently."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: 1-140 characters, one line, at most 20 words.
    assert 1 <= len(ENTRY) <= 140, "entry out of gate length"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY.split()) <= 20, "entry over 20 words"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
