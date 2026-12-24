"""Write the Santal 33-inspired beginner perfume recipe to /output/entry.txt."""

import os

ENTRY = """Santal 33 at the Kitchen Table — beginner 100.00g batch
Creamy sandalwood and leather, powdery iris/violet, dry cedar/papyrus, cardamom spark, ambrox glow.
Weigh (cosmetic-grade, 0.1g scale): perfumer's alcohol 82.00g; sandalwood oil 7.00g; cedarwood oil 3.00g; iris accord 2.00g; leather accord 2.00g; ambroxan (ambrox) 1.60g; violet accord 1.00g; papyrus/cypriol oil 0.80g; cardamom oil 0.60g. Total = 100.00g.
1) Tare a clean glass bottle; add ambroxan + half the alcohol, swirl/rest until clear. 2) Add oils/accords, then remaining alcohol; cap, shake 30 seconds, label with date. 3) Macerate/cure 4 weeks in a cool dark cupboard: shake daily in week 1, then weekly. Test on a paper strip at weeks 2 and 4; if cloudy, coffee-filter into a spray bottle.
PATCH-TEST WARNING: Dab a little on your inner elbow and wait 24 hours before wearing. Do not use if it itches, burns or reddens; never on broken skin or near eyes. Keep from flames/children; follow suppliers' maximum-use limits."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
