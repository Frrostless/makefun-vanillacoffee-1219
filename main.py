"""Vanilla coffee room scent entry, final set v2: dry layered jar method."""

import os

ENTRY = """3-Layer Vanilla Coffee Jar for 1 Room
You need: 80g whole coffee beans, 20g vanilla sugar, 5g dried orange peel, 1 wide glass jar (250ml).
1) Layer half the beans, then vanilla sugar, then orange peel, then remaining beans.
2) Leave the jar open where air moves gently; stir the top layer every 2 days.
3) Refresh with 10g fresh beans weekly; replace fully after 4 weeks.
Scent: roasted coffee softened by creamy vanilla, orange lifting the top so it reads luxe, not bitter. Room scent only: do not eat or apply to skin, keep from children and pets."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
