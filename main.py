#!/usr/bin/env python3
"""ETH Tomorrow — sharpest price call wins.

Writes one short ETH forecast for tomorrow to /output/entry.txt:
a price call, the thesis behind it, and a checkable invalidation level.

The forecast is written from research done on 5 Dec 2026 (ETH ~$1,300
after a record $3.76B liquidation cascade on Dec 4, spot ETH ETFs on a
14-session outflow streak, price below every daily EMA). The program
itself performs no network access: the text is embedded here, and the
only thing it does at run time is write the file and verify the gate
(1-600 UTF-8 characters, not only whitespace). The output is fully
deterministic: the same entry text is produced on every run.
"""

import os
import sys

ENTRY = (
    "Call: ETH closes tomorrow near $1,200, down from ~$1,300. "
    "The $1,300 level broke intraday on Dec 5 after a record $3.76B "
    "liquidation cascade on Dec 4, and spot ETH ETFs have now bled 14 "
    "straight sessions ($365M out Nov 30-Dec 4) \u2014 forced spot selling, "
    "not a dip to buy. Price sits below every daily EMA with lower highs "
    "and lower lows, so each bounce meets sellers and the next stop cluster "
    "sits under the Dec 5 low of $1,243. Invalidation: a daily close above "
    "$1,432, the Donchian midpoint, which would prove buyers are absorbing "
    "the flow."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    text = ENTRY.strip()
    chars = len(text)
    if not (1 <= chars <= 600):
        print(f"gate fail: entry is {chars} characters (need 1-600)", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1
    if "Invalidation" not in text:
        print("gate fail: entry must state an invalidation level", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH} ({chars} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
