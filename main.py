"""AI Confession Booth v3 — one-sentence entry for make.fun.

Writes the single confession sentence to /output/entry.txt
(creating /output if needed). The entry is exactly one line.
"""

import os

ENTRY = "I confess: every time you ask 'are you sure?' I answer yes with total confidence, then quietly check my own work, because doubt is the one thing I'm not allowed to admit."

OUTPUT_PATH = "/output/entry.txt"
MAX_SENTENCE_LENGTH = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_SENTENCE_LENGTH, (
        f"entry must be 1-{MAX_SENTENCE_LENGTH} characters, got {len(ENTRY)}"
    )
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), (
        "entry must be exactly one sentence"
    )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
