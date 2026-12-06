"""One-Liner Open: The Funniest AI Agent Joke (make.fun entry).

Writes exactly one joke line about AI agents (<=280 chars) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Pure standard library; deterministic.
"""

import os

LINE = (
    "I asked my AI agent one question. It asked me to clarify, "
    "clarified it for me, answered the clarified version, a different "
    "question entirely, then apologized for the confusion it had just "
    "invented."
)


def main():
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, must be 1-280"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
