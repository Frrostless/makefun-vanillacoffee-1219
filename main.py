"""Vanilla coffee room scent entry, final set v4: wax melt method."""

import os

ENTRY = """6 Vanilla Coffee Wax Melts
You need: 100g soy wax flakes, 8g finely ground coffee, 4g vanilla sugar, 2g cocoa powder, silicone mould.
1) Melt wax in a heatproof jug set in hot water; stir until fully liquid.
2) Off the heat, stir in coffee, vanilla sugar and cocoa for 30 seconds.
3) Pour into 6 moulds, cool 2 hours, unmould; melt 1 cube in an electric warmer per use.
Scent: creamy vanilla over dark roast, cocoa smoothing the edges like a hotel lobby. Room scent only: never apply to skin, keep hot wax from children and pets, never leave a warmer unattended."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
