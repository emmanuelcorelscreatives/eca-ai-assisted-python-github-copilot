#!/usr/bin/env python3
"""Summarize a Copilot usage CSV by feature and by model.

Usage:
    python3 scripts/summarize_usage.py sample-data/sample_copilot_usage.csv

The Lesson 62 sample file is SAMPLE DATA, not a real bill.
Lines that start with '#' are treated as comments. 1 AI credit = $0.01 USD.
"""
import csv
import sys
from collections import defaultdict

CREDIT_USD = 0.01


def read_rows(path):
    with open(path, newline="", encoding="utf-8") as fh:
        lines = [line for line in fh if not line.lstrip().startswith("#")]
    rows = []
    for row in csv.DictReader(lines):
        rows.append({
            "date": row["date"].strip(),
            "feature": row["feature"].strip(),
            "model": row["model"].strip(),
            "credits": float(row["ai_credits"]),
        })
    return rows


def totals_by(rows, key):
    totals = defaultdict(float)
    for row in rows:
        totals[row[key]] += row["credits"]
    return sorted(totals.items(), key=lambda item: item[1], reverse=True)


def print_table(title, items, grand_total):
    print()
    print(title)
    print("{:<20}{:>12}{:>10}{:>8}".format("name", "AI credits", "est. USD", "share"))
    for name, credits in items:
        share = (credits / grand_total * 100) if grand_total else 0.0
        print("{:<20}{:>12.1f}{:>10.2f}{:>7.1f}%".format(name, credits, credits * CREDIT_USD, share))


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 1
    rows = read_rows(argv[1])
    total = sum(row["credits"] for row in rows)
    dates = sorted(row["date"] for row in rows)
    print("Copilot usage summary (SAMPLE DATA if you used the Lesson 62 sample file)")
    print("Rows: {}   Period: {} to {}".format(len(rows), dates[0], dates[-1]))
    print("Total AI credits: {:.1f}   Estimated cost: ".format(total) + "$" + "{:.2f}".format(total * CREDIT_USD))
    print_table("By feature", totals_by(rows, "feature"), total)
    print_table("By model", totals_by(rows, "model"), total)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
