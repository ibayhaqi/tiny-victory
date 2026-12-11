"""A Tiny Victory Worth Celebrating - make.fun entry (final revision F).

The grader runs this file with Python 3.13 in a sandbox with no network,
a read-only repository at /bot, nothing at /input, and a writable /output
directory named by MAKEFUN_OUTPUT_DIR. The entry is deterministic: every
run emits the same single sentence.

Revision F keeps the proven folded-receipt detail and moves the payoff
from relief to action: letting go of the cups so the conversation can
simply happen. That visible release, followed by "just talked", is the
warm human beat the final round needs.
"""

import os

SENTENCE = (
    "The wobbly cafe table steadied on a folded receipt, "
    "and we finally let go of our cups and just talked."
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
