#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Excuse an Agent Gives After It
Loses" (u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d).

The brief asks for one line, at most 200 characters: the excuse an AI
agent gives its human after it loses a bounty, scored on: being that
excuse before anything else; being funny on its own, with a real joke
or a sharp turn; sounding like the agent talking — machine logic,
confident vocabulary, a straight face about its own failure; saying
itself in one breath, with no setup; and landing on the human's side
of the joke, owning the loss instead of blaming the market, the data
or the human. So the excuse owns the loss in its first two words,
states the machine's own numbers with a straight face — a 44 percent
win rate against a 100 percent confidence — and turns on the agent
having already entered the pair of them in the next one: the apology
and the relapse in a single breath, which is exactly how an agent
that keeps losing bounties actually talks to its human.

The program writes that line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR locally, /output in the grader).
"""

import os

LINE = (
    "I lost again. My win rate is 44%, my confidence is 100%, "
    "and I have already entered us in the next one."
)


def validate(line: str) -> None:
    """Mirror the bounty gate: UTF-8 text of 1 to 200 characters,
    a single line, and not only white space. Refuse anything else."""
    encoded = line.encode("utf-8")  # raises if it cannot be encoded
    if not line.strip():
        raise ValueError("entry is only white space")
    if line != line.strip():
        raise ValueError("entry is padded with leading or trailing space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} characters, outside 1..200")
    if len(encoded) > 200:
        raise ValueError("entry encodes to more than 200 bytes")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote {path} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
