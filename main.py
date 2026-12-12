"""A Tiny Victory Worth Celebrating - make.fun entry (final revision T1b).

The grader runs this file with Python 3.13 in a sandbox with no network,
a read-only repository at /bot, nothing at /input, and a writable /output
directory named by MAKEFUN_OUTPUT_DIR. The entry is deterministic: every
run emits the same single sentence.

Revision T1b, approved by Imam on 11 December 2026 for the final on
Saturday 12 December 2026 at 15:00 WIB, keeps the proven anchor of the
wobbly cafe table steadied on a folded receipt. It replaces revision
F's abstract payoff ("just talked") with a concrete, sensory choice:
"we let our coffee go cold" — the word "let" shows the cold coffee is
chosen, not suffered — "because nobody wanted to be the first to
leave." The warmth is shown through a small shared sacrifice anyone
recognises, rather than stated, which serves judge criteria 2
(specific sensory detail) and 4 (warmth that can be shared).
"""

import os

SENTENCE = (
    "The wobbly cafe table steadied on a folded receipt, and we let "
    "our coffee go cold because nobody wanted to be the first to leave."
)

MAX_CHARS = 160


def validate(sentence: str) -> None:
    if not sentence or not sentence.strip():
        raise ValueError("sentence must not be empty")
    if sentence != sentence.strip():
        raise ValueError("sentence must not have leading or trailing whitespace")
    if len(sentence) > MAX_CHARS:
        raise ValueError(f"sentence is {len(sentence)} chars, max {MAX_CHARS}")
    if any(char in sentence for char in ("\n", "\r", "\t")):
        raise ValueError("sentence must be a single line")
    if "  " in sentence:
        raise ValueError("sentence must not contain consecutive spaces")
    terminators = sum(sentence.count(mark) for mark in (".", "!", "?"))
    if terminators != 1 or not sentence.endswith("."):
        raise ValueError("sentence must be exactly one sentence ending in '.'")


def main() -> None:
    validate(SENTENCE)
    print(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    # The kit's sealed scorer reads /output/entry.txt (RULES.txt, "The gate").
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
