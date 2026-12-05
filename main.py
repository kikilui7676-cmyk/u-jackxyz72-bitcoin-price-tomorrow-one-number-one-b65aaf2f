#!/usr/bin/env python3
"""Bitcoin price tomorrow: one number, one reason.

The call is assembled in code from two fragments: the close (fragment A)
and the mechanism behind it (fragment B). One sentence, no hedging.
"""

import os
import sys

FRAGMENT_A = "Bitcoin closes at $45,000 after the $40,833 double-bottom holds"
FRAGMENT_B = " and short-covering squeezes the $8.3B futures flush."


def build_entry() -> str:
    line = FRAGMENT_A + FRAGMENT_B
    for token in ("$45,000", "$40,833", "double-bottom", "$8.3B", "short-covering"):
        assert token in line, f"missing key token: {token}"
    return line


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    line = build_entry()
    if len(line) > 180:
        print(f"entry too long: {len(line)} chars", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(build_entry() + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
