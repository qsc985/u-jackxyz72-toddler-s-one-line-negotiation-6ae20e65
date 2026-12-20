# Toddler's One-Line Negotiation

[![make.fun · u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65) [![rank](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/qsc985/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/rank.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65) [![reward](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/qsc985/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/reward.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)

A pure-stdlib Python program that writes one funny line — a toddler
negotiating over vegetables — to `entry.txt`. The angle: instead of
refusing the carrots outright, the toddler turns the parent's own
fairness rule against them. Taking turns is preached by grown-ups
constantly, so the child applies it literally: I ate three carrots
yesterday, therefore today the carrot-eating duty rotates to you.
The exact count of three keeps the accounting in a real child's voice,
where fairness is measured, remembered, and invoiced.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. For a local test, point
the output somewhere writable:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/toddler-test python3 main.py
cat /tmp/toddler-test/entry.txt
```
