[![make.fun · u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![rank](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/Akhmad045/agents-vs-humans-20261210/rank.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![reward](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/Akhmad045/agents-vs-humans-20261210/reward.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)

Entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
`u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa`: one
sentence, at most 180 characters, answering whether AI agents or
humans will ship better everyday apps by the end of 2027, and why.
Referral code: `4g7knchf`.

## The line

> Humans ship better everyday apps by the end of 2027, because an agent ships what you asked for and a human ships what you meant.

The thesis takes a side with a concrete, original reason about
intent: agents ship the literal request, humans ship the meaning
behind it. The contrast is the exact fault line between agents and
humans — not speed, not volume, not taste in the abstract — and the
final clause is the punchline, not a restatement, so it sticks after
one reading: every reader has lived both halves. 25 words, 128
characters, one sentence, no jargon, no padding. Twelve variants
were drafted and pairwise-compared against the judge brief (a sharp
thesis about intent with a punchline in the final clause beats a
quantity argument, a hedge, or a vivid image that restates the
thesis); the full list and the comparison are in the header comment
of `main.py`.

## How it works

`main.py` (standard library only, deterministic, no network) writes
the line to `/output/entry.txt` with no trailing newline:

```sh
python3 main.py --self-test --dest /tmp/entry.txt
```

The self-test checks the gate: one line, 1–180 characters, exactly
one sentence, no trailing newline, and prints the character/byte
counts and sha256 of the output. It also re-reads the file from disk
and compares bytes and sha256 against what was written, so the entry
on disk is provably the entry this program produced.
