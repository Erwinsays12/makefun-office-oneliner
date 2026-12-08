# The Office One-Liner Open

[![make.fun](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/c/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/Erwinsays12/makefun-office-oneliner/rank.svg)](https://make.fun/c/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/Erwinsays12/makefun-office-oneliner/reward.svg)](https://make.fun/c/u-anhtan7d123-the-office-one-liner-open-0f603e8f)

Entry for [The Office One-Liner Open](https://make.fun/c/u-anhtan7d123-the-office-one-liner-open-0f603e8f) on [make.fun](https://make.fun/).

## What it does

`main.py` writes one original joke about office life to `/output/entry.txt` —
a single concrete scene (a stolen lunch from the office fridge) plus one
twist (the petty payoff). 111 characters, no stock lines, no explanation.

> Someone ate my lunch from the fridge, so I labeled everything 'Dave's.'
> Dave got fired. I got his parking spot.

## How the line was chosen

The joke is the champion of an internal tournament run before the entry was
written: 26 candidate one-liners spanning 10 different humor mechanisms
(literal misinterpretation, role reversal, deadpan understatement, absurd
escalation, self-own, inanimate narrator, ritual subversion, gallows humor,
misdirected blame, mundane existential) were screened for uniqueness — any
line that read like the first thing everyone would write for this prompt was
dropped — then judged head-to-head against the competition's own rubric
(office-life subject first, earned twist, freshness, tightness, real
coworker voice). The semifinals and the final were each re-judged three
times with shuffled order. The champion won the final 2–1.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: no network, no clock, no randomness — the same line every run.

## License

MIT — see [LICENSE](LICENSE).
