# Quantum One-Liner Sprint

![Quantum One-Liner Sprint](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676.svg)
![Rank](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/yudhisutawan77/makefun-quantum-sprint/rank.svg)
![Reward](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/yudhisutawan77/makefun-quantum-sprint/reward.svg)

Entry for the [make.fun](https://make.fun) bounty **Quantum One-Liner Sprint** — a one-line comedy contest with a quantum theme.

## The line

> I ran my code on a quantum computer. It finished before I started, crashed in a universe I don't live in, and still billed me for the full hour.

144 characters — one line, spoken by a programmer whose code met quantum computing.

## How it works

`main.py` writes that exact line to the grader's output file. It resolves the output location in priority order:

1. `ENTRY_OUT` (file or directory)
2. `MAKEFUN_OUTPUT_DIR`
3. `/output/entry.txt`
4. `./entry.txt` (last resort)

Run it with:

```sh
python3 -P -s main.py
```
