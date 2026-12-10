"""Baccarat Rouge 540 home recipe entry.

Writes the DIY inspired-by recipe to /output/entry.txt.
Stdlib only: the grader runs with no network and no third-party packages.
"""

import os

ENTRY = """BR540 AT HOME - 10 ml EDP (20%)
CONCENTRATE (40 drops = 2 ml): dissolve 10 drops ambroxan 10% (the ambergris note) + 3 drops ethyl maltol 10% (sugar-cane sweetness) in 0.5 ml perfumer's alcohol first. Then add 8 drops amberwood, 5 drops cedarwood Virginia, 4 drops fir balsam, 5 drops jasmine absolute, 3 drops saffron absolute 10%, 2 drops oakmoss 10% (Evernyl). Swirl; rest 48 h.
DILUTE: top up to 10 ml with perfumer's alcohol (8 ml). Shake 30 s.
MACERATE: 3-4 weeks, cool + dark, shake daily in week 1. Filter through a coffee filter if cloudy.
WEAR: patch-test on the inner arm for 24 h; 1-2 sprays on warm skin or clothes. The saffron-amberwood-balsam spine is the scent; jasmine lifts the top, ethyl maltol the spun-sugar drydown.
STORE: dark glass, cool, away from heat and light; use within 12 months. Shake before use. Buy the aroma chemicals from a perfumery supplier (e.g. Perfumer's Apprentice).
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
