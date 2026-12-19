"""Vanilla coffee room scent entry, final set v3: simmer pot method."""

import os

ENTRY = """20-Minute Vanilla Coffee Simmer Pot
You need: 500ml water, 30g ground coffee, 1 vanilla pod split lengthwise, 5g brown sugar, 1 cinnamon stick, 3g cocoa powder.
1) Add everything to a small pan; bring just to a simmer, never a rolling boil.
2) Keep on the lowest heat 20 min, topping up with 100ml hot water at minute 10.
3) Turn off, leave the pan uncovered; re-simmer once the next day, then discard.
Scent: warm cafe steam, vanilla rounding the coffee, cocoa and cinnamon adding patisserie depth. Room scent only: never leave unattended, keep from children and pets, do not drink."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
