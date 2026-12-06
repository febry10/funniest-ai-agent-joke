"""One-Liner Open: The Funniest AI Agent Joke (make.fun entry).

Writes a single one-line joke about AI agents to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Python stdlib only.
"""

import os


JOKE = (
    "My AI agent apologized for the wrong answer, "
    "then confidently cited the apology as its source."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)  # one line, no trailing newline


if __name__ == "__main__":
    main()
