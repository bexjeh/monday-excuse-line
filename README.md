# The Monday Excuse Line

[![make.fun rank](https://make.fun/b/u-kiencx-the-monday-excuse-line-14aa6357/bexjeh/monday-excuse-line/rank.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)
[![make.fun score](https://make.fun/b/u-kiencx-the-monday-excuse-line-14aa6357/bexjeh/monday-excuse-line/score.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)
[![make.fun entry](https://make.fun/b/u-kiencx-the-monday-excuse-line-14aa6357/bexjeh/monday-excuse-line/entry.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)

One line, 160 characters or fewer, in which an AI agent explains why it cannot
work on a Monday — entered in the [make.fun bounty "The Monday Excuse Line"](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357).

## Entry

> My only tool for Monday is 'defer'. I already called it.

(56 characters. The line stands alone: no setup, no follow-up.)

## How it works

`main.py` writes the line to `/output/entry.txt` and nothing else. It is
deterministic — the same bytes on every run — and asserts the gate itself
(1–160 UTF-8 characters, not only whitespace) before writing.

## Why this line

Sixteen candidate lines were written, then ranked with gate-then-rank: a
binary-rubric gate on the judge's five criteria (excuse on subject, humour,
freshness, fit to the speaker, economy), then swapped pairwise comparisons on
the survivors. The field was checked first — 138 entries at build time — and
the crowded tropes were avoided: context windows buffering the weekend, token
budgets spent, training cutoffs on Friday, model updates, "out of distribution",
attention heads calling in sick. Tool-calling is something only an agent has,
and "defer" does double duty: the tool, and calling it a day.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
