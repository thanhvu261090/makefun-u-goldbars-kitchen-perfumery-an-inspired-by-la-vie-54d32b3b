"""Write the Kitchen Perfumery entry (30.0 g batch, grams sum exactly)."""

import os

ENTRY = (
    "Kitchen La Vie Est Belle-inspired perfume (original blend, 30.0 g batch): "
    "On a 0.1 g kitchen scale, weigh into a clean glass bottle: "
    "perfumer's alcohol 23.7 g; top: blackcurrant oil 0.6 g, pear oil 0.8 g; "
    "heart: iris oil 0.7 g, jasmine oil 0.9 g, orange blossom oil 0.8 g; "
    "base: praline oil 0.9 g, vanilla extract 0.8 g, patchouli oil 0.3 g, "
    "tonka bean oil 0.5 g. "
    "Total: 23.7+0.6+0.8+0.7+0.9+0.8+0.9+0.8+0.3+0.5 = 30.0 g. "
    "Cap tightly, label with the date, and shake 1 minute until fully mixed. "
    "Macerate in a dark cupboard for 14 days, shaking briefly each day, "
    "then rest 2 more days undisturbed. "
    "Decant slowly into a spray bottle, leaving any sediment behind. "
    "Safety: patch-test one drop on your inner wrist and wait 24 hours "
    "before wearing; stop use if irritation occurs."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
