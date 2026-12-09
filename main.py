#!/usr/bin/env python3
"""Write the one-sentence debugging rule entry to the output directory.

Validates the sentence (length, non-blank, UTF-8 round-trip) before writing,
then reads the file back and verifies it is byte-identical to the sentence.
"""

import os
import sys

SENTENCE = (
    "When a bug follows the machine, not the code, stop debugging the code: "
    "diff the two environments one variable at a time until the difference confesses."
)


def validate(sentence: str) -> str | None:
    """Return an error message if the sentence is invalid, else None."""
    if not (1 <= len(sentence) <= 200):
        return f"sentence length {len(sentence)} out of range 1-200"
    if not sentence.strip():
        return "sentence is empty or only whitespace"
    if sentence.encode("utf-8").decode("utf-8") != sentence:
        return "sentence failed UTF-8 round-trip"
    return None


def main() -> int:
    error = validate(SENTENCE)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)

    with open(path, "rb") as f:
        written = f.read()
    if written != SENTENCE.encode("utf-8"):
        print("error: read-back bytes differ from the sentence", file=sys.stderr)
        return 1

    print(f"wrote {len(SENTENCE)} characters to {path} (read-back verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
