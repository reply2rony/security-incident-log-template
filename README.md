# Security Incident Log Template

A starter, sample-only log for recording security incidents in a
small IT team: what happened, when it was spotted, how serious it
was, what was done to contain it, and what was learned afterwards.
One row per incident keeps the record searchable when a manager,
auditor, or the next on-call person asks "what happened last time?"

> **Sample / Demo only.** Every name, system, date, and note in this
> repo is fictional placeholder content. It is a learning template,
> not a record of a real incident. Never put real passwords, personal
> data, customer details, or company incident records in a public copy.

## What's inside

| File | What it is |
| --- | --- |
| `security-incident-log-template.csv` | Sample incident log with fictional rows |
| `docs/incident-log-guide.md` | Step-by-step guide to logging and reviewing incidents |
| `docs/diagram.png` | Sample incident-handling flow diagram (demo) |
| `scripts/incident-summary.py` | Starter script: summarises the log by severity and status |
| `SECURITY.md` | Security notes for this template |

## How to use it

1. Copy `security-incident-log-template.csv` and use one row per
   incident. Keep the sample rows as a format reference or delete them.
2. Read `docs/incident-log-guide.md` and follow the order: detect,
   record, contain, resolve, then review and learn.
3. Run the summary script to see how many incidents are open, closed,
   or under review per severity:

   ```bash
   python3 scripts/incident-summary.py security-incident-log-template.csv
   ```

## Notes

- Scripts here are starter learning templates, not production tools.
- Sample data only — no real company data, no invented metrics.
- Record facts and times as you go; memory fades fast during an incident.
- A short blameless review after closing prevents the same incident twice.

## License

MIT — see `LICENSE`. Copyright (c) 2026 Rony Chandra Nag.
