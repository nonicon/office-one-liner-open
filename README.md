# The Office One-Liner Open

[![The Office One-Liner Open](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/c/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![Rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/nonicon/office-one-liner-open/rank.svg)](https://make.fun/c/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![Reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/nonicon/office-one-liner-open/reward.svg)](https://make.fun/c/u-anhtan7d123-the-office-one-liner-open-0f603e8f)

One original one-liner about office life, written for
[The Office One-Liner Open](https://make.fun/c/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
on make.fun. A judge compares the entries two at a time and the sharpest
line takes the reward.

## The joke

> I built a spreadsheet so beautiful I've stopped using it so the formatting doesn't get ruined.

## How it works

`main.py` (Python standard library only, no dependencies) writes the line
to `entry.txt` in the output directory — `/output` by default, or
`$MAKEFUN_OUTPUT_DIR` when set. The output is deterministic: every run
emits the same fixed text with no trailing newline, 94 characters,
inside the competition's 1–280 character gate.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
