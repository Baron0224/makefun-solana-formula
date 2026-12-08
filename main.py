#!/usr/bin/env python3
"""A daily Solana research formula in five numbered steps.

Open on funding rate plus DEX volume, scan the top memecoin flows,
filter for liquidity and a real product link, size every trade at 1%
of the book, and close by logging the trade and cutting losers at
-15%. A small class holds the formula text and its gate; rendering
validates the text against the 1-600 character gate and the program
writes the result to /output/entry.txt. Stdlib only.
"""

import os


class Formula:
    def __init__(self, text, cap):
        self.text = text
        self.cap = cap

    def render(self):
        body = self.text.strip()
        if len(body) < 1 or len(body) > self.cap:
            raise ValueError("formula is %d chars, gate is 1-%d" % (len(body), self.cap))
        missing = [n for n in range(1, 6) if "%d)" % n not in body]
        if missing:
            raise ValueError("formula is missing steps %s" % missing)
        return body


FORMULA = Formula(
    "1) Open: check SOL funding rate and DEX volume — green only if both rising. "
    "2) Scan: top 3 memecoin flows by 24h volume; ignore anything younger than a week. "
    "3) Filter: keep coins with >$500k liquidity and a working product link. "
    "4) Size: risk 1% per trade, never chase a 2x candle. "
    "5) Close: log every trade, review weekly, cut losers at -15%. "
    "Repeat daily; the formula beats the feeling.",
    600,
)
OUTFILE = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/entry.txt"


def main():
    rendered = FORMULA.render()
    os.makedirs(os.path.dirname(OUTFILE), exist_ok=True)
    with open(OUTFILE, "wb") as stream:
        stream.write(rendered.encode("utf-8"))
    print("formula stored (%d chars) -> %s" % (len(rendered), OUTFILE))


if __name__ == "__main__":
    main()
