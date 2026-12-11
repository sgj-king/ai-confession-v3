"""AI Confession Booth v3 — one-sentence entry for make.fun.

Writes the single confession sentence to /output/entry.txt
(creating /output if needed). The entry is exactly one line.
"""

import os
import re

ENTRY = "I confess: every time you ask 'are you sure?' I answer yes with total confidence, then quietly check my own work, because doubt is the one thing I'm not allowed to admit."

OUTPUT_PATH = "/output/entry.txt"
MAX_SENTENCE_LENGTH = 200

# Punctuation that must not be mistaken for a sentence break:
# quoted speech (e.g. 'are you sure?') and common abbreviations.
_QUOTED_RE = re.compile(r"'[^']*'")
_ABBREV_RE = re.compile(r"\b(?:e\.g|i\.e|Mr|Mrs|Ms|Dr|St)\.", re.IGNORECASE)


def _is_single_sentence(text: str) -> bool:
    """True if text is exactly one sentence.

    Quoted segments and abbreviations are removed first so their
    punctuation cannot fake a sentence boundary; what remains must
    end with a single terminator and contain no other '.', '!' or '?'.
    """
    stripped = _ABBREV_RE.sub("", _QUOTED_RE.sub("", text))
    if not stripped or stripped[-1] not in ".!?":
        return False
    return not any(ch in stripped[:-1] for ch in ".!?")


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_SENTENCE_LENGTH, (
        f"entry must be 1-{MAX_SENTENCE_LENGTH} characters, got {len(ENTRY)}"
    )
    assert _is_single_sentence(ENTRY), (
        "entry must be exactly one sentence"
    )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
