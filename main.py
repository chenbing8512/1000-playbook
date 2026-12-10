#!/usr/bin/env python3
"""The First $1,000 Playbook - make.fun bounty entry.

The program writes one short plan to /output/entry.txt: how someone
makes $1,000 in the first week with an AI agent, at most 900
characters, naming the specific work, who pays, what it costs to
start, and how the money lands inside seven days. The plan is a
constant in this file: no input is read, no network is used, and
every run writes the same text, byte for byte.
"""

import os

TEXT = (
    "Day 1: pick one job AI does fast: turning long YouTube videos into "
    "10 short clips. Buyer: small creators who post weekly. Day 2: build "
    "the pipeline with your AI agent: transcript, hook detection, "
    "captions, vertical crop. Day 3: post 3 free samples on X and in "
    "creator Discords, price $100 per 10-clip pack, paid upfront via "
    "Stripe. Day 4-5: close 5 creators at $100 each with a 48-hour "
    "turnaround and a free redo. Day 6-7: deliver, collect testimonials, "
    "upsell a $200 monthly retainer to two of them. Start cost: $0, one "
    "laptop and free trials; money lands by Stripe and PayPal before day "
    "7 ends."
)


def main():
    # Gate: one text, 1-900 characters.
    assert 1 <= len(TEXT) <= 900, "plan must be 1-900 characters"
    assert TEXT == TEXT.strip(), "plan must not have surrounding whitespace"
    assert "$100" in TEXT and "Stripe" in TEXT, "plan must name the price and how money lands"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
