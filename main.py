"""Rapid BTC Call Sprint — make.fun entry.

Writes one tight line calling where the Bitcoin price goes next, to
/output/entry.txt: one specific price, direction, and the read
behind it, inside the 160-character cap.

Price basis (checked 5 Dec 2026, ~03:10 UTC): BTC was trading around
$43,900, down about 16% in 24 hours after a flash crash to $41,541
— the lowest since February 2024 — with roughly $3.7B of
liquidations and Fear & Greed at 9. The call below is a modest
oversold bounce toward $45k, not a return to the $52k zone, with
the downside break level stated honestly.

Entry for make.fun bounty
u-anii-rapid-btc-call-sprint-5befcdb8.
"""

import os

ENTRY = (
    "BTC: $45,000 next. The flash crash to $41,541 and $3.7B of "
    "liquidations flushed weak longs, so a bounce to $45k is likeliest; "
    "lose $42k and $40k follows fast."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, must be 1-{MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}:")
    print(text)


if __name__ == "__main__":
    main()
