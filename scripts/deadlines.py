#!/usr/bin/env python3
"""Extract deadlines from messy text: one sorted list, overdue flagged.

Reads stdin, writes stdout. Dates recognised: 2027-01-05, 2027/1/5,
Jan 5 2027, 5 January 2027, 1月5日 (current year), today/tomorrow/
day after tomorrow, 今天/明天/后天, each optionally followed by HH:MM.
Nothing is invented: a line with no written date is ignored.
"""
import argparse, re, sys
from datetime import date, timedelta

MONTHS = {m: i + 1 for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july",
     "august", "september", "october", "november", "december"])}
for full, num in list(MONTHS.items()):
    MONTHS[full[:3]] = num

ISO = re.compile(r"(\d{4})[-/](\d{1,2})[-/](\d{1,2})")
EN1 = re.compile(r"\b([A-Za-z]{3,9})\.?\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(\d{4})\b")
EN2 = re.compile(r"\b(\d{1,2})(?:st|nd|rd|th)?\s+([A-Za-z]{3,9})\.?\s+(\d{4})\b")
CN = re.compile(r"(?:(\d{4})年)?(\d{1,2})月(\d{1,2})日")
TIME = re.compile(r"\b([01]?\d|2[0-3]):([0-5]\d)\b")
REL = [("day after tomorrow", 2), ("tomorrow", 1), ("today", 0),
       ("后天", 2), ("明天", 1), ("今天", 0)]


def find_date(line, today):
    m = ISO.search(line)
    if m:
        return date(int(m[1]), int(m[2]), int(m[3]))
    m = EN1.search(line)
    if m and m[1].lower() in MONTHS:
        return date(int(m[3]), MONTHS[m[1].lower()], int(m[2]))
    m = EN2.search(line)
    if m and m[2].lower() in MONTHS:
        return date(int(m[3]), MONTHS[m[2].lower()], int(m[1]))
    m = CN.search(line)
    if m:
        return date(int(m[1]) if m[1] else today.year, int(m[2]), int(m[3]))
    low = line.lower()
    for word, delta in REL:
        if word in low:
            return today + timedelta(days=delta)
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--today", help="YYYY-MM-DD, defaults to system date")
    args = ap.parse_args()
    today = date.fromisoformat(args.today) if args.today else date.today()
    rows = []
    for raw in sys.stdin:
        line = raw.strip().strip("-•* ")
        if not line:
            continue
        try:
            due = find_date(line, today)
        except ValueError:
            due = None
        if due is None:
            continue
        t = TIME.search(line)
        rows.append((due, t.group(0) if t else "", line))
    if not rows:
        print("No dated deadline found in the text.")
        return
    rows.sort(key=lambda r: (r[0], r[1]))
    for due, time, line in rows:
        flag = "OVERDUE " if due < today else ("TODAY   " if due == today else "        ")
        when = due.isoformat() + (f" {time}" if time else "")
        print(f"{flag}{when}  {line}")


if __name__ == "__main__":
    main()
