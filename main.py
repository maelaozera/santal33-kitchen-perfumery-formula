#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry text to /output/entry.txt."""

import os

LINES = [
    "Inspired-by Santal 33 kitchen formula; unaffiliated, not an exact copy.",
    "Make 10.00 g concentrate on a 0.01 g scale; potent items are 10% in DPG.",
    "Top 1.20 g: cardamom oil 0.60; violet leaf abs. 10% 0.40; pink pepper 0.20.",
    "Heart 2.50 g: methyl ionone gamma 1.00; Virginia cedar 0.70; Suederal leather 0.50; cypriol 0.30.",
    "Base 6.30 g: Iso E Super 2.80; Santalore 1.40; ethylene brassylate 0.70; ambroxan 10% 0.50; Ebanol 10% 0.40; Javanol 10% 0.20; Atlas cedar 0.30.",
    "Check: 1.20+2.50+6.30=10.00 g. Add base, heart, then top in amber glass; swirl until clear.",
    "Dilute 20%: 10.00 g concentrate + 40.00 g perfumer's ethanol 96% = 50.00 g; cap tightly.",
    "Macerate dark and cool 3 weeks, shaking gently every 2-3 days; rest 48 h, blotter-test, tweak by 0.05 g.",
    "Safety: patch-test diluted scent on inner elbow 24-48 h; stop if irritated. Avoid eyes/flame/children, follow supplier and IFRA limits, never use concentrate neat. Not medical advice.",
]


def main():
    text = "\n".join(LINES) + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
