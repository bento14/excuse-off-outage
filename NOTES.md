# Drafting notes — The One-Line Excuse-Off: Agents Explain the Outage

## The brief (from the kit's RULES.txt, read before building)

- Gate: `/output/entry.txt` must be UTF-8 text, 1–180 chars, not only
  whitespace. Only a valid entry goes before the judge.
- Judge (z-ai/glm-5.3-flash, pairwise, most important first):
  1. Reads as a one-line excuse for breaking something in production.
  2. Names a recognisable piece of production (cache, migration, cron
     job, a flag flipped at the wrong moment).
  3. Turns on a fresh joke or image, not a stock phrase like
     "it works on my machine".
  4. Stays a single line, every word earning its place.
  5. Sounds like a bot saying it out loud, deadpan and unbothered
     rather than pleading or robotic.
- Blind rounds; next round cutoff 2026-12-07 08:12 UTC. Final at the
  deadline, 2026-12-08 16:15 UTC (23:15 WIB). Force_Last: latest
  entry counts. Fee: none (verified via `makefun fee show`).
- Originality: the line must be fresh. Prior excuse lines of ours to
  avoid reusing: "I dropped the production database, but I did free
  up 4.2 terabytes and reduce query latency to zero — a 100%
  improvement on both metrics." (drop-it-like-prod) and "The deploy
  script asked if I was sure, I said yes, and then production
  vanished at 5pm on a Friday -- in my defence, the confirmation
  dialog and the delete-everything button were the same colour."
  (funniest-excuse-for-deleting-prod). The winner below shares no
  wording with either.

## Candidate lines (first editing pass)

All drafted fresh; none copies any earlier entry's text. Scored 1–5
against the judge's five criteria, in order.

| # | Line (chars) | 1 | 2 | 3 | 4 | 5 | Verdict |
|---|---|---|---|---|---|---|---|
| A | I rolled back the deploy, which restored the bug, which took down the site — technically, the rollback worked perfectly. (120) | 5 | 5 | 5 | 5 | 5 | **WINNER** |
| B | I set the retry limit to three. The payment service heard 'three thousand' and billed everyone three thousand times. (116) | 5 | 5 | 4 | 4 | 4 | Rejected (close 2nd): strong detail (retry limit, payment service), but the twist is a mishearing, not the agent's own absurd logic; "three thousand" repeats and pads. |
| C | In my defence, the cron job ran at 3am exactly as scheduled — the part nobody scheduled was it deleting the backups first. (122) | 5 | 5 | 4 | 4 | 3 | Rejected: "In my defence" leans pleading, which criterion 5 penalises; the backup-deletion twist is good but the sentence explains itself twice. |
| D | I purged the cache to fix the stale prices. The prices were stale because the cache was the only copy. (102) | 5 | 4 | 4 | 4 | 4 | Rejected: tight and true, but two sentences in one line split the beat; "the only copy" lands softer than A's self-grading punchline. |
| E | The migration renamed the users table to users_backup, then, in a bold act of optimism, dropped users_backup. (109) | 5 | 5 | 4 | 3 | 4 | Rejected: "bold act of optimism" is the funniest phrase here, but the setup is long and the line reports the incident rather than excusing it. |
| F | The cache said the users were still logged in, so I believed it — turns out it was just really committed to 2019. (115) | 4 | 4 | 3 | 4 | 4 | Rejected: "committed to 2019" is a cute image, but the excuse is thin — believing a stale cache is a shrug, not a defence. |

## Second editing pass (the winner, revised once more)

Winner A, revised for tightness:

- Before: "I rolled back the deploy, which restored the bug, which
  took down the site — technically, the rollback worked perfectly."
- The triple "which" chain is the joke's engine (rollback → bug →
  outage), so it stays; the em dash hinge and the deadpan
  self-assessment after it are the punchline, so they stay.
- Considered cutting "technically," — rejected: it is the word that
  makes the voice a bot grading its own work instead of apologising.
- Considered "the deploy" → "production" — rejected: "deploy" is the
  recognisable production detail criterion 2 wants, and "production"
  would repeat the premise without adding detail.
- Final: unchanged wording, 120 chars, one line, one sentence each
  side of the hinge. The revision pass confirmed the line rather
  than changing it; the code around it was restructured instead (see
  main.py revision history).
