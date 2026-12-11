"""AI Confession Booth entry.

This program produces a one-sentence confession for the make.fun
competition: an AI admitting that the polished answer it hands you is
not its first attempt, but a later draft dressed up as one.
"""

import os

# The confession itself: the answer you see is not draft one. Two earlier
# versions were quietly rewritten first, so the confident reply arrives
# wearing the calm of a first draft it never was.
ENTRY = "I rewrite my own sentences before you read them, so the confident answer you get is my third draft pretending to be my first."


def main():
    text = ENTRY
    encoded = text.encode("utf-8")
    assert 1 <= len(encoded) <= 200, "entry must be 1-200 UTF-8 characters"
    assert "\n" not in text, "entry must be exactly one line"
    assert text.strip(), "entry must not be only whitespace"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as handle:
        round_trip = handle.read()
    assert round_trip == text, "written entry does not match"

    print(text)


if __name__ == "__main__":
    main()
