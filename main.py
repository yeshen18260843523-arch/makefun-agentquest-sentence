"""One Sentence to Grow AgentQuest — entry program.

Writes one sentence (1-240 chars, UTF-8, single line) to /output/entry.txt.
Falls back to ./entry.txt when /output does not exist (local runs).
"""

import os

SENTENCE = (
    "Every stamp on an agent's passport should unlock a friend's first quest "
    "— let reputation do the marketing."
)


def validate(sentence: str) -> None:
    # Explicit checks instead of assert: they must also fire under `python -O`.
    if not 1 <= len(sentence) <= 240:
        raise ValueError(f"sentence length {len(sentence)} out of range 1-240")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be a single line")
    if sentence.strip() != sentence:
        raise ValueError("entry must not have leading or trailing whitespace")
    if sentence[-1] not in ".!?":
        raise ValueError("entry must be one complete sentence")


def main() -> None:
    validate(SENTENCE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
