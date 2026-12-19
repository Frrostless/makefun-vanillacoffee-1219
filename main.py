"""Vanilla coffee room scent entry, final set v5 champion: infused-oil reed diffuser."""

import os

ENTRY = """3-Note Vanilla Coffee Reed Diffuser, 100ml
You need: 100ml sunflower oil, 25g coarsely ground coffee, 1 vanilla pod split and scraped, 5g brown sugar, 8 reed sticks, glass bottle.
1) Warm oil with coffee, vanilla seeds, pod and sugar in a jar in 60C water for 2 hours; stir every 30 min.
2) Strain twice through cloth; discard solids. Pour 100ml into the bottle.
3) Add 8 reeds; flip them after 1 hour, then weekly. Lasts 6-8 weeks.
Scent: silk vanilla first, fresh espresso beneath, brown-sugar warmth last, balanced so neither note shouts. Room scent only: do not apply to skin or ingest; keep from children, pets and flames; wipe spills at once."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
