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
    "Airy amber-sugar, an original inspired-by blend, not a clone. "
)

# The concentrate itself, weighed in grams on a milligram scale. The
# amounts are chosen so the aromatic portion totals a round number,
# which keeps the dilution maths below trivial to check by hand.
FORMULA = (
    "Weigh grams (0.001 g scale): Iso E Super 1.650, ambroxan 0.850, "
    "Hedione 0.900, jasmine absolute 0.120, fir balsam absolute 0.100, "
    "Virginia cedarwood 0.200, benzoin resinoid 0.100, "
    "ethyl maltol 0.060, low-atranol oakmoss 0.014, safranal 0.006. "
)

# Dilution: four grams of concentrate into sixteen grams of perfumer's
# alcohol gives a twenty-gram batch at twenty percent aromatics.
DILUTION = (
    "Concentrate = 4.000 g exactly; add 16.000 g perfumer's alcohol "
    "for 20.000 g at 20% aromatics. "
)

# Mixing order matters: the crystalline materials go into alcohol first,
# the heavier balsamic materials next, and the most volatile floral and
# saffron notes last so they are not lost while stirring.
METHOD = (
    "Predissolve ambroxan and ethyl maltol in part of that alcohol; "
    "stir in cedar, fir, oakmoss, benzoin, then Iso E Super, Hedione, "
    "jasmine, safranal last; top up with the rest. "
)

# What the wearer should expect, plus a sourcing note: neat perfumery
# materials behave predictably, pre-blended fragrance oils do not.
PROFILE_AND_SOURCING = (
    "Saffron-jasmine floats over amberwood, a mineral ambergris glow "
    "and sugared balsam. Buy neat materials from perfumery suppliers, "
    "not fragrance oils. "
)

# Ageing guidance with a sensory endpoint instead of only a calendar
# date, and a note that filtration is optional rather than routine.
MACERATION = (
    "Macerate cool and dark 4-6 weeks, swirling weekly; settled when "
    "the saffron edge softens into the sugar on a blotter. "
    "Filter only if sediment persists. "
)

# Closing safety notes: modest application, a patch test, supplier
# limits for the restricted moss material, and ordinary storage care.
SAFETY = (
    "Wear 1-2 sprays; patch-test and check supplier IFRA limits, "
    "especially oakmoss. Store capped, away from flame."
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
