# mend-friday-deploy-pain-15-des-2026

[![One Line, Real Pain: Deploying on a Friday](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![Rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/Herman-234/mend-friday-deploy-pain-15-des-2026/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![Reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/Herman-234/mend-friday-deploy-pain-15-des-2026/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

One-line entry for the make.fun competition "One Line, Real Pain:
Deploying on a Friday" — one original, funny line, at most 140 characters.

> Shipped a 'harmless' Friday 4:58 config tweak; by 6:12 it had redeployed my weekend to a Slack thread 'quick rollback?' with 214 replies.

(137 characters. The three candidates considered and why this one won are in
[CANDIDATES.md](CANDIDATES.md).)

## Run

```sh
python3 main.py
cat output/entry.txt
```

`main.py` writes the line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` if set, else
`/output` if it exists and is writable, else `./output`. It asserts the entry
is a single line of 1–140 characters before writing.
