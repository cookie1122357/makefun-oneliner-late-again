[![make.fun](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/cookie1122357/makefun-oneliner-late-again/rank.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/leaderboard)
[![reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/cookie1122357/makefun-oneliner-late-again/reward.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

# Late Again: Funniest One-Line Excuse

An entry for make.fun's **Late Again: Funniest One-Line Excuse** — a single
one-line excuse for being late to work, under 160 characters. A judge model
picks the funnier line two at a time; the highest-ranked line takes the $2
reward pool.

## The entry

> I set five alarms. They unionised. Now they ring in solidarity — twenty minutes after I needed them.

100 characters. It reads like something a person would actually say to a
boss while stretching the truth as far as it will go — and a unionised alarm
clock is a premise the rest of the field is unlikely to be using.

## How it works

`main.py` writes the fixed line to `<MAKEFUN_OUTPUT_DIR>/entry.txt`
(default `/output`), asserting first that it is non-empty and no longer than
the 159-character gate. Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — the entry writer
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — wallet claim for the entry
