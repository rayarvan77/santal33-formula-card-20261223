#!/usr/bin/env python3
"""Inspired-by Santal 33 formula card: a precise 50 g eau de parfum batch.

The concentrate is built in grams on a 0.01 g scale, grouped by note
family, then diluted to a 20 percent eau de parfum. Every total below is
asserted before the card is written, so the printed recipe always adds up.
"""
from pathlib import Path

# (ingredient, grams) -- the dry, leathery sandalwood core carries the scent,
# so the base is deliberately heavy and the top is only a brief green spark.
TOP = [
    ("cardamom oil", 0.30),
    ("bergamot FCF oil", 0.20),
    ("black pepper oil", 0.10),
]
HEART = [
    ("orris butter (iris)", 0.40),
    ("violet leaf absolute 10%", 0.30),
    ("cypriol (papyrus)", 0.50),
]
BASE = [
    ("sandalwood replacer (Ebanol)", 3.20),
    ("Iso E Super", 2.00),
    ("ambroxan crystals", 1.20),
    ("Virginia cedarwood", 1.00),
    ("leather accord (IBQ 10%)", 0.40),
    ("white musk (ambrettolide)", 0.40),
]
ALCOHOL_G = 40.0  # perfumer's alcohol, 96 percent ethanol


def block(title, rows):
    lines = [title]
    lines += [f"  {name}: {grams:.2f} g" for name, grams in rows]
    return lines


def render():
    concentrate = sum(g for _, g in TOP + HEART + BASE)
    total = concentrate + ALCOHOL_G
    assert abs(concentrate - 10.00) < 1e-9, concentrate
    assert abs(total - 50.00) < 1e-9, total
    assert abs(concentrate / total - 0.20) < 1e-9  # 20 percent dilution
    lines = ["INSPIRED-BY SANTAL 33 - 50 g eau de parfum (20%)"]
    lines += block("Top", TOP)
    lines += block("Heart", HEART)
    lines += block("Base", BASE)
    lines += [
        f"Concentrate {concentrate:.2f} g + perfumer's alcohol (96% ethanol) "
        f"{ALCOHOL_G:.2f} g = {total:.2f} g; dilution 1:4.",
        "Method: weigh base, heart, then top into a glass beaker on a 0.01 g "
        "scale, stir 2 minutes, add alcohol, stir, funnel into a dark spray "
        "bottle. Macerate 3 weeks cool and dark, shaking gently every few "
        "days, until cardamom softens and leather knits into sandalwood. "
        "Rest 48 hours chilled before first spray.",
        "Safety: patch-test one spray on the inner forearm, wait 24 hours; "
        "stop if redness or itching appears. Keep from eyes, broken skin and "
        "flame (flammable). Not for children.",
    ]
    return "\n".join(lines) + "\n"


def main():
    card = render()
    assert 1 <= len(card) <= 1000, len(card)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(card, encoding="utf-8")
    print(card, end="")


if __name__ == "__main__":
    main()
