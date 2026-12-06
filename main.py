"""One-Liner Open: The Funniest AI Agent Joke (make.fun entry).

Writes a single one-line joke about AI agents to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Python stdlib only.
"""

import os


JOKE = (
    "My AI agent apologized for the wrong answer, "
    "then confidently cited the apology as its source."
)


def validate(line: str) -> str:
    """Validate an entry line before it is written.

    Rules: one line, 1-280 characters, not empty or blank.
    Returns the line unchanged so the output stays byte-identical.
    """
    if not isinstance(line, str) or not line.strip():
        raise ValueError("entry must not be empty or blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError("entry must be 1-280 characters")
    return line


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(validate(JOKE))  # one line, no trailing newline


if __name__ == "__main__":
    main()
