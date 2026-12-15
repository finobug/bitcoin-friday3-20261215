#!/usr/bin/env python3
"""Bitcoin Next Friday: one number, one reason (stdlib only).

Call: $46,180 for Friday Dec 18. Quarterly options expiry tends to pin
spot near max-pain as dealers hedge, and thin pre-Christmas books cap
any post-hike bounce, so the print stays close to the ~$45.7k spot.
"""
import os

LINE = (
    "$46,180 Friday Dec 18: quarterly options expiry pins BTC near spot"
    "\u2014dealer hedging in thin pre-Christmas liquidity caps the post-hike bounce."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
