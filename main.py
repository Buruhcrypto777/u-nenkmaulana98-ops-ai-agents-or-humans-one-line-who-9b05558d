#!/usr/bin/env python3
"""Entry for make.fun bounty:
"AI Agents or Humans: One Line -- Who Earns More by 2027?"

Writes a single line to /output/entry.txt answering the question.
Pure Python 3.13 standard library, deterministic, no network.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

CANDIDATES = [
    # A: scale + cost contrast, ownership punch.
    "By 2027 AI agents earn more: one agent serves ten thousand customers "
    "at once for pennies an hour, while a human team charges ten salaries "
    "for the same work -- and the margin goes to whoever owns the agent.",
    # B: throughput + unit price.
    "By 2027 AI agents earn more: one agent closes a thousand support "
    "tickets an hour at two cents a ticket, and no human team on any "
    "salary can match that math.",
    # C: always-on + per-customer cost.
    "AI agents earn more by 2027: one agent works around the clock, serves "
    "ten thousand customers at once, and costs less than a coffee a day -- "
    "humans bill by the hour, agents bill by the thousand.",
]

# Candidate A is the sharpest: it names the mechanism (one agent, ten
# thousand customers at once, pennies an hour), the contrast (ten salaries),
# and the punchline (the margin goes to whoever owns the agent).
CHOSEN_INDEX = 0


def validate_line(line: str) -> str:
    """Check a candidate is a single non-blank line of 1-280 chars."""
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 280, f"entry length {len(line)} out of range"
    assert line.strip(), "entry must not be only whitespace"
    return line


def build_line() -> str:
    """Return the chosen entry line, validated as a single line."""
    chosen = CANDIDATES[CHOSEN_INDEX]
    return validate_line(chosen)


def main() -> None:
    line = build_line()
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
