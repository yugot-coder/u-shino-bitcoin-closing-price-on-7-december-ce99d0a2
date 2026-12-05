#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December 2026 — make.fun entry.

Writes one short text to /output/entry.txt holding exactly two things:
  1. one exact Bitcoin price in USD for the Binance BTC/USDT daily
     close on 7 December 2026, and
  2. one sentence of concrete reasoning naming the level and catalyst
     behind that number.

The call — $41,927 — is deliberate, not a round guess:
  * BTC crashed from ~$59,700 (2 Dec) to an intraday low of $40,833
    on 5 Dec, driven by the AI-panic sell-off, the NSA warning of
    2 Dec and the Trump Media $25m margin call; the 4 Dec close was
    $45,500 and the 5 Dec session was still sliding through ~$43,300.
  * The $40,833 low is the level the market actually printed and
    defended intraday; a close just above it is the retest-holds
    outcome, while the FOMC meeting on 8-9 Dec caps any bounce
    because traders will not chase price into a rate decision.
  * $41,927 sits ~$1,100 above that defended low: close enough to
    the level to follow from it, far enough above it to say the low
    held rather than broke.

Standard library only; no network, no files read besides this one.
"""

import os
import re
import sys

ENTRY_TEXT = (
    "Bitcoin closes 7 December 2026 at $41,927. "
    "The 40,833 low of 5 December holds as support while pre-FOMC "
    "caution caps any bounce, so the close pins just above the "
    "defended low."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Gate mirror: UTF-8, 1-240 chars, not only whitespace, exactly
    one USD price, and one sentence of reasoning after the price."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no leading/trailing whitespace")
    chars = len(text)
    if not 1 <= chars <= 240:
        raise ValueError("entry must be 1-240 characters, got %d" % chars)
    prices = re.findall(r"\$\d[\d,]*", text)
    if len(prices) != 1:
        raise ValueError("entry must hold exactly one USD price, got %r" % prices)
    if prices[0] != "$41,927":
        raise ValueError("unexpected price call: %s" % prices[0])
    if text.count(".") < 2:
        raise ValueError("entry must hold a price sentence and a reasoning sentence")
    return True


def main():
    validate(ENTRY_TEXT)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    # Read back and re-validate what was actually written.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY_TEXT:
        raise ValueError("written entry differs from the validated text")
    validate(written)
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(written)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
