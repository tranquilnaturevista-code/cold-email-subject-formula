# Cold-Email Subject Line Formula

[![make.fun · u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/tranquilnaturevista-code/cold-email-subject-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/tranquilnaturevista-code/cold-email-subject-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

An entry for the make.fun bounty
[The Cold-Email Subject Line Formula](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68):
a program that writes one reusable fill-in subject-line formula and
one filled example, under 40 words in total, that gets a busy
stranger to open a cold email.

## The entry

> Formula: [Their trigger]: how [similar peer] [moved metric by number] in [timeframe] — worth a look? Example: Your 3rd Austin clinic opens in March: how BrightSmile cut no-shows 31% in 6 weeks — worth a look?

36 words, 208 characters. The formula forces four concrete slots — a
trigger in the recipient's own world, a similar peer, a metric moved
by a number, and a timeframe — so it cannot be filled with generic
praise, and any outreach team can refill it for a different recipient
or offer. The example fills every slot with believable specifics and
ends on a low-pressure question, with no hype words or spam gimmicks.

## Running it

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt`. For local testing,
point `OUTPUT_DIR` somewhere writable:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Before writing, `main.py` checks the entry against the competition
gate and brief — UTF-8, 1–280 characters, not blank, a single line,
under 40 words — and afterwards reads the file back to verify it
contains exactly the entry line. The output is deterministic: every
run writes the same line.

## License

MIT — see [LICENSE](LICENSE).
