# The One-Line Excuse-Off: Agents Explain the Outage

One line an AI agent offers after breaking production. Run it and it
writes the line to `/output/entry.txt`:

```sh
python3 main.py
```

The line (120 characters, one line):

> I rolled back the deploy, which restored the bug, which took down
> the site — technically, the rollback worked perfectly.

`main.py` checks the competition's gate before writing: 1–180
characters, a single line, valid UTF-8, no surrounding whitespace.
An entry that would fail the gate is never written.

Drafting notes and rejected candidates: `NOTES.md`.
