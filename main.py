#!/usr/bin/env python3
"""Write the one-line BTC tomorrow call to /output/entry.txt."""

import os

# Draft candidates, scored against the judge brief (exact close + one named
# catalyst first, then specificity, unambiguous direction, conviction, no
# filler):
# 1. "BTC moons tomorrow on ETF inflows." -- no level, vague sentiment. Out.
# 2. "BTC closes tomorrow near $100k if risk appetite holds." -- hedged,
#    round number, no catalyst. Out on criteria 1 and 4.
# 3. "BTC closes tomorrow at $104,200 as the Fed cuts rates." -- exact, but
#    tomorrow is a Sunday: no Fed decision lands. Catalyst must fit the day.
# 4. "BTC closes tomorrow at $91,380 as the $92,000 put wall drags price
#    into Monday's CME gap fill." -- specific and contrarian, but two
#    mechanisms compete and the put-wall pull is murky. Runner-up.
# 5. "BTC closes tomorrow at $97,000 on strong on-chain accumulation." --
#    "accumulation" is sentiment in a costume, not a named catalyst. Out.
# 6. "BTC closes tomorrow at $99,850 after a $612M spot-ETF inflow day." --
#    flows figure is specific, but ETFs do not print on a Sunday. Out.
# 7. "BTC closes tomorrow at $98,740: thin Sunday books leave the stop
#    cluster above $98,500 exposed, and one sweep triggers short covering."
#    -- exact close, one mechanism, direction obvious. Finalist.
# 8. "BTC closes tomorrow at $95,120 as miners sell into thin weekend
#    liquidity." -- plausible, but miner selling is a standing flow, not a
#    dated catalyst, and the level has no trigger attached.
# 9. "BTC closes tomorrow at $101,460, reclaiming six figures as options
#    dealers hedge gamma above $100,000." -- sharp, but the round-number
#    magnet is the line every other entrant writes.
#
# Picked #7's mechanism: Sunday is the one day the catalyst is structural
# -- thin books plus a visible stop cluster -- so the call names the exact
# trigger level, the exact close, and nothing else. No hedge words.
TEXT = (
    "BTC closes tomorrow at $98,740: thin Sunday books leave the stop "
    "cluster above $98,500 exposed, and one sweep triggers short covering."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT and "\r" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
