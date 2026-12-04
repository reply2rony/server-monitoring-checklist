# Server Monitoring Checklist

A starter server-monitoring checklist for a small IT environment. It lists
what to watch on each server, what "normal" looks like, and what to do when
a reading goes out of range — so a problem is caught early instead of after
users start calling.

> **Sample / Demo only.** Every entry in this repo is placeholder example
> data. It is a learning template, not a production monitoring setup. Adapt
> it to your real servers, set thresholds that fit your environment, and
> never put real server names, IP addresses, or credentials in it.

## What's inside

| File | What it is |
| --- | --- |
| `server-monitoring-checklist.csv` | Monitoring checklist template (sample rows) |
| `docs/monitoring-guide.md` | How to use the checklist, step by step |
| `docs/diagram.png` | Sample monitoring-flow diagram (demo) |
| `scripts/monitoring-summary.py` | Starter script: summarise the checklist |
| `SECURITY.md` | Security notes for this template |

## How to use it

1. Copy `server-monitoring-checklist.csv` and fill in your own servers,
   checks, thresholds, and owners. Keep the sample rows as a format
   reference or delete them.
2. Read `docs/monitoring-guide.md` and work through the four groups:
   watch, alert, respond, review.
3. Run the summary script to see the state of your checklist at a glance:

   ```bash
   python3 scripts/monitoring-summary.py server-monitoring-checklist.csv
   python3 scripts/monitoring-summary.py server-monitoring-checklist.csv --as-of 2026-12-04
   ```

4. Review the checklist every month. Servers change, thresholds go stale,
   and a check nobody looks at is not a check.

## The four groups (in brief)

1. **Watch** — the metrics worth checking on every server: CPU, memory,
   disk, services, backups, and security updates.
2. **Alert** — a threshold for each metric and a way to be told when it is
   crossed. An alert nobody sees is the same as no alert.
3. **Respond** — a first action for each alert, so the on-call person does
   not have to improvise at 2 a.m.
4. **Review** — a monthly look at what alerted, what was noise, and what
   threshold needs adjusting.

## Thresholds, plainly

- **Warning:** something is unusual — look at it soon. Example: disk 80%
  full.
- **Critical:** something is about to break — act now. Example: disk 95%
  full.

Set both per check. A warning that fires every day is not a threshold, it
is noise — raise it or fix the cause.

## License

MIT — see `LICENSE`.
