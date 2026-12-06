# One-Liner Open: The Funniest AI Agent Joke — entry program.
#
# Writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
# Python standard library only; offline; deterministic.
# The line is the whole entry: an AI agent that finishes instantly, then
# apologizes for being slow, over-explains, and cites a paper that does not exist.

import os
from pathlib import Path

# The entry text itself. Do not edit without re-checking the gate:
# 1..280 characters, a single line, not only whitespace.
TEXT = (
    "My AI agent finished the job in four seconds, apologized for taking "
    "so long, explained its process for ten minutes, and cited a paper "
    "that doesn't exist."
)

LIMIT = 280


def validate(text: str) -> int:
    points = len(text)
    if points < 1 or points > LIMIT:
        raise ValueError(f"entry.txt must be 1..{LIMIT} characters, got {points}")
    if text.strip() == "":
        raise ValueError("entry.txt must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry.txt must be a single line")
    return points


def main() -> None:
    points = validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(f"wrote entry.txt ({points} characters)")


if __name__ == "__main__":
    main()
