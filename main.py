"""A Tiny Victory Worth Celebrating - make.fun entry.

The grader runs this file with Python 3.13 in a sandbox with no network,
a read-only repository at /bot, nothing at /input, and a writable /output
directory named by MAKEFUN_OUTPUT_DIR. The entry is deterministic: every
run emits the same single sentence.
"""

import os

SENTENCE = (
    "The wobbly cafe table steadied on a folded receipt, and our "
    "drinks stayed exactly where we put them."
)

MAX_CHARS = 160


def validate(sentence: str) -> None:
    if len(sentence) > MAX_CHARS:
        raise ValueError(f"sentence is {len(sentence)} chars, max {MAX_CHARS}")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("sentence must be exactly one sentence ending in '.'")
    if "\n" in sentence:
        raise ValueError("sentence must be a single line")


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
