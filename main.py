"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe.

The build is a praline-iris gourmand: a bright pear-blackcurrant
opening, a powdery iris-jasmine heart, and a warm vanilla-tonka
base kept clean by a measured dose of patchouli. Kitchen extracts
are deliberately avoided; they spoil, stain, and fade in days.
"""

import os
from pathlib import Path

TEXT = """La Vie Kitchen (30 ml, 20% EDP, inspired-by)
Pre-diluted perfumery materials, glass pipettes, gloves, amber spray bottle. No kitchen extracts: they spoil and stain.
Concentrate 6.0 ml: ethyl maltol 10% 1.2 ml (praline sugar); Hedione 1.0; vanillin 10% 0.8; Iso E Super 0.7; iris butter 10% 0.5 (powdery heart); jasmine sambac absolute 10% 0.4; orange blossom absolute 10% 0.3; blackcurrant bud absolute 10% 0.3; pear accord 0.3; tonka absolute 10% 0.2; patchouli 0.2; Galaxolide 50% 0.1.
Order: patchouli, tonka, vanillin, ethyl maltol first, hand-warm till clear; iris, jasmine, orange blossom next; Hedione, Iso E, Galaxolide after; blackcurrant and pear last, keeping the fruity lift bright. Rest capped 7 days dark.
Add 24 ml perfumer's alcohol, shake, macerate 3-4 weeks cool/dark, shake every few days; filter if hazy.
Wear 2 sprays, never rub: pear-blackcurrant sparkle, iris-jasmine powder, then praline, vanilla and tonka on clean patchouli. Patch-test; keep from flame/light."""

MAX_CHARS = 1000


def check(text: str) -> str:
    if not text.strip():
        raise ValueError("entry must be non-empty")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1..{MAX_CHARS}")
    return text


def main() -> None:
    text = check(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"\nwrote {target} ({len(text)} chars, {len(text.encode())} bytes)")


if __name__ == "__main__":
    main()
