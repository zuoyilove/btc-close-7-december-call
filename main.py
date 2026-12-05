#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December: one exact call, one reason.

Writes one short text to /output/entry.txt: exactly one Bitcoin
price in USD for the Binance BTC/USDT daily close on 7 December,
plus one sentence of concrete reasoning naming the level behind
that number. Standard library only, no network, deterministic.

The call is anchored to the live market at build time
(2026-12-06 04:44 CST): BTC near $43,133 after a -10% flush
from $48,809 to a $40,703 low, so the 38.2% retracement of
that drop sits at $43,800 and the call lands just above it.
"""

import os

TEXT = (
    "BTC closes 7 December at $43,847 on Binance, because the "
    "$40,703 flush low is being bought back toward the 38.2% "
    "retracement of the $48,809-to-$40,703 drop, which sits at "
    "$43,800 and caps the weekend short-covering bounce."
)

CALL_PRICE = "$43,847"


def validate(text: str) -> None:
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be 1-240 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if CALL_PRICE not in text:
        raise ValueError("call price %s missing from entry" % CALL_PRICE)
    # One sentence: no sentence break (". ") inside the text; the
    # decimal point in "38.2%" is not a break. Ends with a period.
    if ". " in text or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(TEXT)
    path = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if path.endswith("entry.txt"):
        output_path = path
    else:
        output_path = os.path.join(path, "entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
