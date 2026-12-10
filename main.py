"""Donut Duel entry: writes one donut recipe to /output/entry.txt.

Gate (sealed scorer): UTF-8 text of 1 to 1000 characters, not only
white space. This program refuses to write anything outside that gate.
"""

import os

ENTRY = """Vanilla Glazed Donuts (12)
Dough: 500g bread flour, 50g sugar, 7g instant yeast, 8g fine salt, 250g warm milk, 1 egg, 60g soft butter. Glaze: 200g icing sugar, 60g milk, 1 tsp vanilla.
1. Mix flour, sugar, yeast and salt. Add milk and egg and mix into a dough. Knead 5 minutes, add the butter, and knead 5 minutes more until smooth.
2. Cover and leave to rise for 1 hour until doubled.
3. Roll out to 1.25cm thick, cut 12 rings, and leave 30 minutes.
4. Fry in oil at 175C/350F for about 1 minute per side until golden. Drain.
5. Whisk the glaze ingredients, dip the warm donuts, and let the glaze set for 10 minutes."""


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
