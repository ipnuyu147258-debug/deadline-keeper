# Deadline Keeper — one small skill

Paste any messy message and get every deadline in it back as one sorted
list, past-due ones flagged, nothing invented.

A skill for Claude Code / Codex / Gemini CLI / Grok Build style agents:
`SKILL.md` is the skill, `scripts/deadlines.py` is the extractor it runs
(Python 3, standard library only, offline).

## Try it

```sh
printf 'rent tomorrow\ninvoice due 2026-12-30\nsubmit by 2027-01-05 05:25\n' \
  | python3 scripts/deadlines.py --today 2027-01-02
```

```
OVERDUE 2026-12-30  invoice due 2026-12-30
        2027-01-03  rent tomorrow
        2027-01-05 05:25  submit by 2027-01-05 05:25
```

Dates recognised: `2027-01-05`, `2027/1/5`, `Jan 5, 2027`,
`5 January 2027`, `1月5日`, `today` / `tomorrow` / `day after tomorrow`,
`今天` / `明天` / `后天`, each optionally with an `HH:MM` time.
A line with no written date is ignored — never assigned one.

## Entry draft (make.fun "One Small Skill, One Real Receipt")

- Name: Deadline Keeper
- The sentence a person gets: Paste any messy message and get every
  deadline in it back as one sorted list, past-due ones flagged, nothing
  invented.
- Receipt: **not yet obtained.** The bounty brief says to send
  runbynobody.com the fields it asks for and enter its receipt word for
  word, but the public bounty page does not name the endpoint or the
  fields. Do not fabricate a receipt. Get the field spec first (the
  site's own reply is said to carry the fields and their lengths), then
  send the fields, save the receipt verbatim, and enter that.

## License

MIT — see `LICENSE`.
