#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — make.fun bounty entry.

Writes the final entry (a tight Bitcoin outlook ending in one Christmas Day
2026 price call) to /output/entry.txt. Python 3.13, standard library only.
"""

import os

ENTRY = (
    "Bitcoin trades near $48,000 on 7 December, up from a $40,833 low on "
    "5 December \u2014 its lowest since January 2024 \u2014 after a 21% weekly "
    "fall, the worst since June 2022. The bounce is short covering, not "
    "buying: 60% of the $498 million liquidated in 24 hours were shorts, "
    "and open interest is $14.5 billion, its lowest since December 2024. "
    "The tape that matters is the ETF: US spot funds have bled $8.22 "
    "billion since 30 October, outflows on 22 of 25 sessions \u2014 "
    "BlackRock's IBIT alone lost $1.13 billion in December \u2014 and the "
    "Fed is expected to hike on 9 December. Christmas Day call: $50,000, "
    "range $43,000\u2013$57,000, confidence 50%. Wrong if: two straight days "
    "of ETF inflows above $300 million, or a daily close below $40,800."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
