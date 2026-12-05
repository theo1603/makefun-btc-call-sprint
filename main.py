#!/usr/bin/env python3
"""Rapid BTC Call Sprint — one-line Bitcoin price call.

Draft v2 (revised from v1): sharper verb ("snaps back" over "rebounds"),
a concrete weekday deadline ("by Monday") instead of the vague "within
48 hours", and a stronger signal — the $3.6B liquidation flush — with a
committed claim that the $42,000 wick marks the low, not a bear market.
Dropped the generic "quantum-scare selling exhausts itself" phrasing.
"""

import os

CALL = (
    "Bitcoin snaps back to $48,000 by Monday \u2014 the $42,000 capitulation "
    "wick and $3.6B liquidation flush mark the low, not the start of a "
    "bear market."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
