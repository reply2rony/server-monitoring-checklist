# Server Monitoring Checklist — Guide

A starter guide for setting up basic server monitoring in a small IT
environment. All examples are sample data only.

## 1. Watch

- List every server you are responsible for (file server, email, ERP,
  domain controller, backup server) — sample names only in this template.
- For each server, pick the checks that matter: CPU load, memory use, disk
  free space, key services running, backup success, and security updates.
- Decide how often each check runs. Disk space can be checked daily; a
  backup job only needs checking after it runs.
- Write down what "normal" looks like for each metric. Without a baseline,
  every reading looks like a problem — or none of them do.

## 2. Alert

- Set a warning threshold and a critical threshold for each check.
  Warning means "look soon"; critical means "act now".
- Pick one channel for alerts that someone actually watches — email, a
  messaging group, or the monitoring tool's dashboard. An alert sent to an
  inbox nobody reads is the same as no alert.
- Test the alerting path. Send a test alert and confirm it arrives. Do
  this after every change to the alert settings.
- Keep the alert list short. Ten alerts a day that all mean "fine, ignore
  it" will train people to ignore the eleventh one too.

## 3. Respond

- For each alert, write the first action: what to check, what to restart,
  and who to call if the first action does not fix it.
- Keep an escalation order: first the on-call person, then the IT manager,
  then the vendor. Write it down; do not rely on memory during an outage.
- Log every alert and what was done. The log is what turns repeated alerts
  into a fix instead of a recurring surprise.

## 4. Review

- Once a month, look at the alert log: which alerts fired, which were real
  problems, and which were noise.
- Adjust thresholds that cried wolf, and fix the root cause of alerts that
  keep coming back.
- Update the checklist when a server is added, retired, or changes role.
  A checklist that describes last year's servers is worse than none — it
  gives false confidence.

## Threshold levels

| Level | Meaning |
| --- | --- |
| Warning | Unusual — look at it soon |
| Critical | About to break — act now |

## Sample checks (from the CSV)

- CPU load above 80% for 15 minutes (warning) / 95% (critical).
- Memory use above 85% (warning) / 95% (critical).
- Disk free space below 20% (warning) / 5% (critical).
- A key service stopped (critical, no warning level).
- Backup job failed or not run in 24 hours (critical).

## Sample / Demo

All rows, servers, and thresholds in this repo are invented examples for
learning. Nothing here describes a real organisation.
