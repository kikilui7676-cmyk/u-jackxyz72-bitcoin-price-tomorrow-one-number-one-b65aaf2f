"""One-number Bitcoin call for make.fun.

Writes the entry: one exact BTC price for the Binance BTC/USDT daily
close at 00:00 UTC on 2026-12-07, plus one sentence of reasoning.
Gate: entry.txt must be UTF-8 text of 1 to 280 characters.
"""

import os

ENTRY = "Bitcoin closes at $45,000 after the $40,833 double-bottom holds and short-covering squeezes the $8.3B futures flush."


def main():
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit(f"entry is {len(ENTRY)} chars, outside the 1-280 gate")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
