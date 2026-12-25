#!/usr/bin/env python3
"""Kitchen Perfumery: inspired-by Santal 33 formula (make.fun entry).

Writes one concise DIY fragrance formula to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os

ENTRY = """Santal-inspired formula, 10.00 g concentrate
Top: cardamom EO 0.35 g; violet leaf absolute (10% in DPG) 0.20 g.
Heart: methyl ionone gamma 0.85 g; orris butter (10% in DPG) 0.35 g; cypriol EO 0.25 g.
Base: Sandalore 2.40 g; Ebanol 1.50 g; Polysantol 0.60 g; Australian sandalwood EO 0.70 g; Virginia cedarwood EO 0.90 g; Iso E Super 1.30 g; ambroxan 0.40 g; Suederal LT leather base 0.20 g.
Dilution: add 40.00 g perfumer's alcohol = 50.00 g at 20% w/w, EDP strength.
Method: on a 0.01 g scale weigh base, heart, then top into clean glass; stir 2 min, cap, rest 48 h dark. Add alcohol, shake gently, macerate 3-4 weeks cool/dark, shaking every few days. If cloudy, chill overnight, paper-filter, rest 48 h, bottle.
Profile: creamy sandalwood, cardamom sparkle, powdery iris-violet, dry papyrus, soft leather.
Safety: check supplier SDS/IFRA limits and allergens; alcohol is flammable. Patch-test one spray on inner elbow for 24-48 h; stop if red/itchy. Avoid eyes and broken skin."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
