#!/usr/bin/env python3
"""Emit the La Vie Kitchen perfumery entry card.

The recipe is kept as separate lines so each stage of the build --
materials, concentrate, blending order, maceration, wearing -- can be
checked on its own before the whole card is written out.
"""

import os
from pathlib import Path

TITLE = "La Vie Kitchen (30 ml, 20% EDP, inspired-by)"

MATERIALS = (
    "Pre-diluted perfumery materials, glass pipettes, gloves, amber spray "
    "bottle. No kitchen extracts: they spoil and stain."
)

CONCENTRATE = (
    "Concentrate 6.0 ml: ethyl maltol 10% 1.2 ml (praline sugar); "
    "Hedione 1.0; vanillin 10% 0.8; Iso E Super 0.7; "
    "iris butter 10% 0.5 (powdery heart); jasmine sambac absolute 10% 0.4; "
    "orange blossom absolute 10% 0.3; blackcurrant bud absolute 10% 0.3; "
    "pear accord 0.3; tonka absolute 10% 0.2; patchouli 0.2; "
    "Galaxolide 50% 0.1."
)

BLENDING = (
    "Order: patchouli, tonka, vanillin, ethyl maltol first, hand-warm till "
    "clear; iris, jasmine, orange blossom next; Hedione, Iso E, Galaxolide "
    "after; blackcurrant and pear last, keeping the fruity lift bright. "
    "Rest capped 7 days dark."
)

MACERATION = (
    "Add 24 ml perfumer's alcohol, shake, macerate 3-4 weeks cool/dark, "
    "shake every few days; filter if hazy."
)

WEARING = (
    "Wear 2 sprays, never rub: pear-blackcurrant sparkle, iris-jasmine "
    "powder, then praline, vanilla and tonka on clean patchouli. "
    "Patch-test; keep from flame/light."
)

SECTIONS = (TITLE, MATERIALS, CONCENTRATE, BLENDING, MACERATION, WEARING)

LIMIT = 1000


def build_card():
    """Join the sections into the final entry text."""
    return "\n".join(SECTIONS)


def check_length(card):
    """Refuse to emit a card that breaks the character budget."""
    if len(card) > LIMIT:
        raise ValueError(f"entry is {len(card)} chars, limit is {LIMIT}")
    return len(card)


def output_path():
    """Resolve where entry.txt belongs, honouring the platform env var."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    card = build_card()
    size = check_length(card)
    destination = output_path()
    # Write beside the target first, then swap in one step, so a reader
    # never catches entry.txt half-written.
    staging = destination.with_suffix(".tmp")
    staging.write_text(card + "\n", encoding="utf-8")
    staging.replace(destination)
    print(card)
    print(f"\n[{size}/{LIMIT} chars -> {destination}]")


if __name__ == "__main__":
    main()
