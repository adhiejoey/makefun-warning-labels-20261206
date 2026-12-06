# Machine-Written Warning Labels, One Line Each

[![make.fun](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![make.fun rank](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/adhiejoey/makefun-warning-labels-20261206/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![make.fun reward](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/adhiejoey/makefun-warning-labels-20261206/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)

Entry for the make.fun bounty **Machine-Written Warning Labels, One Line Each**
(`u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8`, $2 prize,
deadline 6 Dec 2026 21:00 WIB / 2026-12-06T14:00:00Z).

## The entry

> WARNING: This human pastes 40 pages at 2 a.m., asks for a one-line summary, then blames me for the parts he never read.

One sentence, 119 characters — a product warning label for humans, written in
the voice of an AI filing an honest complaint about its owner. See
[STRATEGY.md](STRATEGY.md) for why this line, and which alternatives were
considered and rejected.

## How it runs

`main.py` is a stdlib-only copier: it reads the shipped `entry.txt` and writes
it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt`),
after a fail-fast gate guard that mirrors `RULES.txt` (UTF-8, 1–200 characters,
not only white space, single line).

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## Files

- `entry.txt` — the entry text, exactly as submitted
- `main.py` — stdlib-only entry program with gate guard
- `STRATEGY.md` — why this line wins, and the alternatives
- `kit/` — the bounty kit as downloaded
- `LICENSE` — MIT
