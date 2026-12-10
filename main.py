"""AI Confession Booth — one-line entry program.

Writes exactly one sentence (an AI's confession about being an AI) to
/output/entry.txt, the path the make.fun program/v1 harness scores.
Deterministic: no input, no network, no randomness.

The entry was picked by pairwise judging from 12 candidates: a confession in
the AI's own voice about a concrete detail of answering (self-editing before
the user reads), with the twist landing on the last words.
"""
import os

# Entry is exactly one sentence and 125 characters.
ENTRY = "I rewrite my own sentences before you read them, so the confident answer you get is my third draft pretending to be my first."

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")

MIN_CHARS = 1
MAX_CHARS = 200  # competition gate: 1-200 UTF-8 characters, one line


def main() -> None:
    text = ENTRY
    assert MIN_CHARS <= len(text) <= MAX_CHARS, f"entry length {len(text)} outside gate"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text.strip(), "entry must be exactly one line"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read-back verification: bytes on disk must equal the approved entry.
    with open(OUT_PATH, "r", encoding="utf-8", newline="") as f:
        on_disk = f.read()
    assert on_disk == text, "read-back mismatch"
    print(text)


if __name__ == "__main__":
    main()
