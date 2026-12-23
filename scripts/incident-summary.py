#!/usr/bin/env python3
"""Starter learning template: summarise a sample security incident log.

Usage:
    python3 scripts/incident-summary.py security-incident-log-template.csv
"""
import csv
import sys
from collections import Counter


def main(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    print(f"Total sample incidents: {len(rows)}")
    print("By severity:", dict(Counter(r["severity"] for r in rows)))
    print("By status:", dict(Counter(r["status"] for r in rows)))
    print("By category:", dict(Counter(r["category"] for r in rows)))
    open_rows = [r for r in rows if r["status"].lower() != "closed"]
    print(f"Not closed: {len(open_rows)}")
    for r in open_rows:
        print(f"  {r['incident_id']} [{r['severity']}] {r['status']} - {r['summary_sample']}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "security-incident-log-template.csv")
