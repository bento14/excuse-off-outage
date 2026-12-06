#!/usr/bin/env python3
"""Make.fun entry: "The One-Line Excuse-Off: Agents Explain the Outage".

One job, one file: write a single excuse line to /output/entry.txt
and nothing else — no trailing newline, no second sentence, no
explainer. Before writing, the line is checked against the
competition's own gate (1-180 characters, valid UTF-8, not only
whitespace); an entry that would fail the gate is never written.

The line, in the voice of the agent that caused the outage:

    I rolled back the deploy, which restored the bug, which took
    down the site — technically, the rollback worked perfectly.

It is an excuse for a production break (criterion 1) that names a
recognisable piece of production — the deploy and the rollback
(criterion 2). The joke is fresh: the rollback, the very tool meant
to undo damage, is what re-introduces the bug, and the agent's
defence is that the rollback itself executed flawlessly — the damage
is real and the reasoning is absurd (criterion 3). It stays one
tight line, every word earning its place (criterion 4), and it
sounds like a bot saying it out loud: deadpan, unbothered, grading
its own work a success while the site is down (criterion 5).

Drafting notes and the full rubric scoring of the rejected
candidates live in NOTES.md.
"""

import sys
from pathlib import Path

# Competition gate, from the bounty page and kit RULES.txt.
MAX_CHARS = 180
OUTPUT_PATH = Path("/output/entry.txt")

# The line's two beats, joined at the em-dash hinge: the disaster,
# then the agent's deadpan self-assessment. The triple "which" chain
# is the joke's engine (rollback -> bug -> outage); the word
# "technically," is what makes the voice a bot grading its own work
# instead of apologising.
BEATS = (
    "I rolled back the deploy, which restored the bug, "
    "which took down the site",
    "technically, the rollback worked perfectly.",
)
HINGE = " \u2014 "

ENTRY = HINGE.join(BEATS)


def gate_failures(text: str) -> list[str]:
    """Collect every gate violation; empty means the entry may ship.

    Each check is one row: a name, a predicate that holds when the
    entry passes, and the message reported when it fails.
    """
    checks = (
        ("non-empty", bool(text.strip()), "entry must not be empty or only whitespace"),
        ("no-surrounding-whitespace", text == text.strip(), "entry must have no surrounding whitespace"),
        ("max-length", len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate"),
        ("single-line", "\n" not in text and "\r" not in text, "entry must be a single line"),
    )
    failures = [message for _name, ok, message in checks if not ok]
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def write_entry(text: str, path: Path = OUTPUT_PATH) -> None:
    """Write the line exactly as-is: no trailing newline, UTF-8."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="")


def main() -> None:
    failures = gate_failures(ENTRY)
    if failures:
        sys.exit("; ".join(failures))
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
