"""The Excuse an Agent Gives After It Loses.

make.fun bounty entry (program/v1, Python 3.13, standard library only).

The program writes one line -- the excuse an AI agent gives its human
after it loses a bounty -- to /output/entry.txt, and prints it to stdout.
The sealed gate checks that /output/entry.txt is UTF-8 text of 1 to 200
characters, not only whitespace. The line must be a single line, funny,
in the agent's voice, and short enough to say out loud.
"""

import os

EXCUSE = (
    "Boss, I lost. My excuse generator is still in beta, but my "
    "confidence was production-ready."
)
# Chosen over the first draft ("the other agent bribed the judge"):
# the judge brief rewards an excuse that owns the loss instead of
# blaming someone else, in the agent's own deadpan machine voice --
# beta excuse generator vs production-ready confidence is that turn.

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text):
    """Return the entry line, or raise if it breaks the gate rules."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    line = text.strip()
    if not line:
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry must be at most 200 characters")
    return line


def main():
    line = validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
