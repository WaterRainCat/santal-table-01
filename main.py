"""Write the Santal 33-inspired beginner perfume recipe to /output/entry.txt."""

import os
import re
from decimal import Decimal

ENTRY = """Santal 33 at the Kitchen Table — beginner 100.00g batch
Creamy sandalwood and leather, powdery iris/violet, dry cedar/papyrus, cardamom spark, ambrox glow.
Weigh (cosmetic-grade, 0.1g scale): perfumer's alcohol 82.00g; sandalwood oil 7.00g; cedarwood oil 3.00g; iris accord 2.00g; leather accord 2.00g; ambroxan (ambrox) 1.60g; violet accord 1.00g; papyrus/cypriol oil 0.80g; cardamom oil 0.60g. Total = 100.00g.
1) Tare a clean glass bottle; add ambroxan + half the alcohol, swirl (no heat) until clear. 2) Add oils/accords, then remaining alcohol; cap, shake 30 seconds, label with date; store upright. 3) Macerate 4 weeks, cool and dark: shake daily week 1, then weekly. Test on a paper strip at weeks 2 and 4; if cloudy, paper-filter into a spray bottle.
PATCH-TEST WARNING: Dab a little on your inner elbow and wait 24 hours before wearing. Do not use if it itches, burns or reddens; never on broken skin or near eyes. Keep from flames/children; follow suppliers' maximum-use limits."""

REQUIRED_NOTES = (
    "sandalwood", "cardamom", "iris", "violet",
    "ambrox", "leather", "papyrus", "cedar",
)


def validate(entry: str) -> None:
    """Fail loudly if the entry ever breaks the bounty constraints."""
    assert 1 <= len(entry) <= 1000, f"entry is {len(entry)} chars (limit 1000)"
    # Ingredient amounts sit between "Weigh" and "Total ="; parse only those
    # so the 100.00g mentions in the title/total are not double-counted.
    weigh = entry.split("Weigh", 1)[1].split("Total =", 1)[0]
    amounts = [Decimal(x) for x in re.findall(r"(\d+\.\d{2})g", weigh)]
    assert len(amounts) == 9, f"expected 9 ingredients, found {len(amounts)}"
    total = sum(amounts, Decimal("0"))
    assert total == Decimal("100.00"), f"ingredients sum to {total}g, not 100.00g"
    lowered = entry.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    assert not missing, f"missing notes: {', '.join(missing)}"
    assert all(amount > 0 for amount in amounts), "amounts must be positive"
    assert amounts[0] == Decimal("82.00"), "perfumer's alcohol must be 82.00g"
    scent = total - amounts[0]
    assert scent == Decimal("18.00"), f"scent materials sum to {scent}g, not 18.00g"
    for step in ("1)", "2)", "3)", "Macerate 4 weeks", "no heat"):
        assert step in entry, f"missing instruction: {step}"
    assert "PATCH-TEST WARNING" in entry and "24 hours" in entry


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
