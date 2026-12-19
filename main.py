"""Vanilla coffee room scent entry, final set v1: warm sachet method."""

import os

ENTRY = """Vanilla Coffee Sachet for 1 Small Room
You need: 40g whole coffee beans, 10g vanilla sugar, 2g ground cinnamon, 1 cotton pouch.
1) Lightly crush half the beans with a rolling pin; leave the rest whole.
2) Mix beans, vanilla sugar and cinnamon; spoon into the pouch and tie shut.
3) Set it on a warm (not hot) radiator or sunny sill; squeeze gently each morning to refresh.
Scent: soft cafe warmth, vanilla first, coffee underneath, a whisper of cinnamon. Room scent only: do not apply to skin, keep from children and pets, replace after 3 weeks."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
