---
name: deadline-keeper
description: Extract every deadline from messy text and return one sorted list with past-due items flagged. Use when the user pastes messages, notes, or a task dump and asks what is due, what comes first, or whether anything is already late. Never invent a date that is not in the text.
---

# Deadline Keeper

One job: turn a messy pile of text into the deadlines hiding in it.

## How to use

1. Take the text the user pasted. Do not ask them to clean it up first.
2. Run the extractor:

   ```sh
   python3 scripts/deadlines.py --today YYYY-MM-DD < notes.txt
   ```

   Use the real current date for `--today`. Omit it to use the system date.
3. Show the output as-is: one line per deadline, earliest first,
   `OVERDUE` lines at the top. Keep the original wording of each item so
   the user can recognise it.
4. If the extractor finds nothing, say exactly that: no dated deadline in
   the text. Do not guess one from context.

## Rules

- A date counts only if it is written in the text: `2027-01-05`,
  `2027/1/5`, `Jan 5, 2027`, `5 January 2027`, `1月5日`, `today`,
  `tomorrow`, `今天`, `明天`, `后天`, optionally with a time (`05:25`).
- Lines with no date are ignored, never assigned one.
- Past-due means before `--today`; due today is not overdue.
- Output is plain text, ready to paste anywhere. No table, no summary
  paragraph, no advice unless the user asks.
