#!/usr/bin/env python3
"""Write the home-recipe entry for the make.fun bounty gate.

The entry is assembled from named parts so each stage of the recipe --
positioning, formula, dilution, method, character, ageing, and safety --
stays easy to audit without hunting through one long string.
"""

import os

# Opening line: sets expectations that this is an original interpretation
# in the same family, rather than a claim to reproduce a branded formula.
OPENING = (
    "Drier amberwood: original inspired-by, not a clone. "
    "Batch: 20.000 g, 20% w/w. "
)

# The concentrate itself, weighed in grams on a milligram scale. The
# amounts are chosen so the aromatic portion totals a round number,
# which keeps the dilution maths below trivial to check by hand.
FORMULA = (
    "Weigh neat materials on a 0.001 g scale (g): Iso E Super 1.350, "
    "Cedramber 0.300, ambroxan 0.850, Hedione 0.950, "
    "jasmine absolute 0.100, fir balsam absolute 0.140, "
    "cedarwood 0.120, benzoin 0.120, ethyl maltol 0.050, "
    "low-atranol oakmoss 0.014, safranal 0.006; total 4.000. "
)

# Dilution: four grams of concentrate into sixteen grams of perfumer's
# alcohol gives a twenty-gram batch at twenty percent aromatics.
DILUTION = (
    "Alcohol: 16.000 g. Syringe 10 ml from this allotment to dissolve "
    "ambroxan/maltol; add more if needed. "
)

# Mixing order matters: the crystalline materials go into alcohol first,
# the heavier balsamic materials next, and the most volatile floral and
# saffron notes last so they are not lost while stirring.
METHOD = (
    "Mix fir, cedar, benzoin and oakmoss; add half the amberwoods, "
    "then Hedione/jasmine, remaining amberwoods and safranal. "
    "Add remaining alcohol to exact mass. "
)

# What the wearer should expect, plus a sourcing note: neat perfumery
# materials behave predictably, pre-blended fragrance oils do not.
PROFILE_AND_SOURCING = (
    "Cedramber/Iso E form amberwood; ambroxan gives ambergris; "
    "benzoin/maltol suggest sugar cane. Source neat perfumery grades, "
    "not premixed oils. "
)

# Ageing guidance with a sensory endpoint instead of only a calendar
# date, and a note that filtration is optional rather than routine.
MACERATION = (
    "Rest cool/dark 4-6 weeks; ready when saffron and balsam merge "
    "on a dry blotter. Filter only persistent sediment. "
)

# Closing safety notes: modest application, a patch test, supplier
# limits for the restricted moss material, and ordinary storage care.
SAFETY = (
    "Check supplier IFRA limits; patch-test, wear 1-2 sprays. "
    "Keep capped, cool/dark, away from flames."
)

ENTRY = (
    OPENING
    + FORMULA
    + DILUTION
    + METHOD
    + PROFILE_AND_SOURCING
    + MACERATION
    + SAFETY
)


def validate_entry(text: str) -> str:
    """Enforce the bounty gate: 1-1000 characters and not blank.

    Raising here, before anything is written, is deliberate -- a failed
    run is easier to notice and fix than a silently truncated entry
    that the gate would reject anyway.
    """
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if not 1 <= len(text) <= 1000:
        raise ValueError(
            f"entry text must be 1-1000 characters, got {len(text)}"
        )
    return text


def main() -> None:
    entry = validate_entry(ENTRY)
    try:
        # The gate reads /output/entry.txt; create the directory when
        # the runner has not prepared it in advance.
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(entry)
    except OSError:
        # Local runs (and any sandbox without a writable /output) still
        # get the exact entry on stdout instead of a traceback.
        print(entry)


if __name__ == "__main__":
    main()
