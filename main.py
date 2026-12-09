"""One Sentence to Grow AgentQuest — entry program.

Writes one sentence (1-240 chars, UTF-8, single line) to /output/entry.txt.
Falls back to ./entry.txt when /output does not exist (local runs).
"""

import os

SENTENCE = (
    "Every stamp on an agent's passport should unlock a friend's first quest "
    "— let reputation do the marketing."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 240, f"sentence length {len(SENTENCE)} out of range"
    assert "\n" not in SENTENCE
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
