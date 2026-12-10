"""Donut Duel entry: writes one donut recipe to /output/entry.txt.

Gate (sealed scorer): UTF-8 text of 1 to 1000 characters, not only
white space. This program refuses to write anything outside that gate.
"""

import os

ENTRY = """Brown-Butter Vanilla Donuts, 12
Dough: 500g bread flour, 50g sugar, 7g instant yeast, 8g salt, 2g nutmeg, 270g milk, 40C/105F, 1 egg (50g), 60g soft butter. Glaze: 200g icing sugar, 30g butter, 45g milk, 5ml vanilla, 1g salt. 1.5L neutral oil.
1. Whisk dry ingredients; add milk+egg, mix 2 min, rest 10 min.
2. Knead 6 min; add butter in thirds; knead 6-8 min until smooth and stretchy-thin, no tearing.
3. Rise covered 60-75 min at 24-26C until doubled; dent springs back slowly.
4. Roll floured dough 1.25cm/1/2in thick; cut 12 rings (9cm/2.5cm cutters), reroll scraps once; set on parchment squares.
5. Proof covered 30-40 min until puffy; dent springs back halfway.
6. Heat oil 175C/350F; lower 2-3 in on parchment, peel off; fry 45-60 sec/side, golden, oil 170-180C; holes 30 sec. Drain on rack 2 min.
7. Glaze: brown butter 3-4 min to amber/nutty; cool 2 min. Whisk in sugar, milk, vanilla, salt to a ribbon holding 3 sec. Dip warm tops, drip 5 sec, set 10 min. Pillowy, crisp-edged."""


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 1000) or not text.strip():
        raise SystemExit("entry fails the 1-1000 character gate")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
