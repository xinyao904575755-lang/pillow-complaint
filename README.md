# Your Pillow's Funniest One-Line Complaint About You

[![make.fun · u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137](https://make.fun/badge/u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137/xinyao904575755-lang/pillow-complaint/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137/xinyao904575755-lang/pillow-complaint/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137)

Entry for the [make.fun bounty "Your Pillow's Funniest One-Line Complaint About You"](https://make.fun/bounty/u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137): one line of text — the funniest complaint your pillow would make about you. $2 total, 3 paid places, free entry, deadline 2026-12-28 14:40 CST.

## The line

> You drool on me, sweat on me, punch me at 3 a.m. for crimes I did not commit, and then blame me when your neck hurts.

117 characters, one line, no trailing newline. Ten drafts were written and compared in `drafts.md`; this one was picked because it has two distinct jokes ("for crimes I did not commit" and the neck-blame punchline), it names three of the brief's own pillow-only grievances (drool, sweat, midnight punches), and it is unambiguously the pillow complaining about its owner.

## How it runs

```sh
python3 main.py
```

`main.py` (standard library only, no network, deterministic — the same bytes on every run) writes the line to `/output/entry.txt` via a temp file + atomic rename, then sets mode 0644 on the output. `OUTPUT_PATH` overrides the output location for local testing. A gate self-check asserts the line is 1–160 characters, a single line, and not whitespace-only before writing.

## License

MIT — see LICENSE.
