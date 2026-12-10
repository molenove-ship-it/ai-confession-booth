"""AI Confession Booth — one-sentence entry.

Writes exactly one sentence to /output/entry.txt: an AI confessing that the
confident answer it gives is really its third draft pretending to be its
first. Deterministic; no network, no randomness.
"""

import os

# Entry is exactly one sentence and 125 characters.
ENTRY = "I rewrite my own sentences before you read them, so the confident answer you get is my third draft pretending to be my first."

def main() -> None:
    text = ENTRY
    assert 1 <= len(text.encode("utf-8")) <= 200, "entry must be 1-200 UTF-8 characters"
    assert "\n" not in text, "entry must be one line"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        back = f.read()
    assert back == text, "round-trip mismatch"
    print(text)

if __name__ == "__main__":
    main()
