#!/usr/bin/env python3
"""Starter learning template: summarise a server-monitoring checklist CSV.

Usage:
    python3 scripts/monitoring-summary.py server-monitoring-checklist.csv
    python3 scripts/monitoring-summary.py server-monitoring-checklist.csv --as-of 2026-12-04

Reads a CSV with columns: check_id, group, check, server, threshold,
level, frequency, status, owner, last_reviewed, note. Level must be one
of: Warning, Critical. Group must be one of: Watch, Alert, Respond,
Review. Status must be one of: Active, Paused, Not started. Prints the
total checks, the counts by group, by level and by status, the checks
not reviewed in the last 30 days, and the critical checks that are not
active yet. Sample data only; it is not a production tool. Always verify
the checklist against the real environment before trusting the list.
"""
import argparse
import csv
import datetime
import sys
from collections import defaultdict

VALID_GROUPS = ("Watch", "Alert", "Respond", "Review")
VALID_LEVELS = ("Warning", "Critical")
VALID_STATUSES = ("Active", "Paused", "Not started")


def parse_date(text, line_no):
    try:
        return datetime.date.fromisoformat(text)
    except ValueError:
        print(f"Line {line_no}: bad date {text!r} (expected YYYY-MM-DD)",
              file=sys.stderr)
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="Path to the monitoring checklist CSV")
    parser.add_argument("--as-of", default=None,
                        help="Reference date YYYY-MM-DD (default: today)")
    args = parser.parse_args()

    if args.as_of:
        try:
            today = datetime.date.fromisoformat(args.as_of)
        except ValueError:
            print(f"Bad --as-of date {args.as_of!r} (expected YYYY-MM-DD)",
                  file=sys.stderr)
            return 2
    else:
        today = datetime.date.today()

    rows = []
    errors = []
    with open(args.csv_file, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        expected = {"check_id", "group", "check", "server", "threshold",
                    "level", "frequency", "status", "owner", "last_reviewed",
                    "note"}
        if set(reader.fieldnames or []) != expected:
            print(f"Unexpected columns: {reader.fieldnames}", file=sys.stderr)
            print(f"Expected: {sorted(expected)}", file=sys.stderr)
            return 2
        for line_no, row in enumerate(reader, start=2):
            if row["group"] not in VALID_GROUPS:
                errors.append(f"Line {line_no}: bad group {row['group']!r}")
            if row["level"] not in VALID_LEVELS:
                errors.append(f"Line {line_no}: bad level {row['level']!r}")
            if row["status"] not in VALID_STATUSES:
                errors.append(f"Line {line_no}: bad status {row['status']!r}")
            row["_reviewed"] = parse_date(row["last_reviewed"], line_no)
            rows.append(row)

    if errors:
        print("Problems found:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    total = len(rows)
    by_group = defaultdict(int)
    by_level = defaultdict(int)
    by_status = defaultdict(int)
    for row in rows:
        by_group[row["group"]] += 1
        by_level[row["level"]] += 1
        by_status[row["status"]] += 1

    stale = [r for r in rows
             if r["_reviewed"] and (today - r["_reviewed"]).days > 30]
    never_reviewed = [r for r in rows if not r["_reviewed"]]
    critical_inactive = [r for r in rows if r["level"] == "Critical"
                         and r["status"] != "Active"]

    print(f"Server monitoring checklist summary (as of {today})")
    print(f"Total checks: {total}")
    print("By group:")
    for group in VALID_GROUPS:
        print(f"  {group}: {by_group[group]}")
    print("By level:")
    for level in VALID_LEVELS:
        print(f"  {level}: {by_level[level]}")
    print("By status:")
    for status in VALID_STATUSES:
        print(f"  {status}: {by_status[status]}")
    print(f"Checks not reviewed in 30+ days: {len(stale)}")
    for r in stale:
        print(f"  {r['check_id']} — {r['check']} ({r['server']}, "
              f"last reviewed {r['last_reviewed']})")
    print(f"Checks never reviewed: {len(never_reviewed)}")
    for r in never_reviewed:
        print(f"  {r['check_id']} — {r['check']} ({r['server']})")
    print(f"Critical checks not active yet: {len(critical_inactive)}")
    for r in critical_inactive:
        print(f"  {r['check_id']} — {r['check']} ({r['server']}, "
              f"{r['status']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
