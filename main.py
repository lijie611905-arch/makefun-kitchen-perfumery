#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry text. Standard library only, no network."""
from pathlib import Path

ENTRY = "Coffee Vanilla (inspired-by)\n30.0g batch, 20% eau de parfum. Use a 0.1g scale and alcohol-soluble, skin-safe oils below supplier IFRA Category 4 limits.\n\nConcentrate 6.0g: coffee fragrance oil 1.2g; vanilla fragrance oil 1.7g; pear fragrance oil 0.6g; pink pepper essential oil 0.1g; jasmine fragrance oil 0.6g; orange blossom fragrance oil 0.3g; patchouli essential oil 0.4g; cedarwood essential oil 0.5g; Iso E Super (cashmere-wood effect) 0.6g.\nCarrier: perfumer's alcohol 24.0g.\n\nMethod: Tare a glass beaker. Add vanilla, patchouli, cedarwood, Iso E Super; then coffee, jasmine, orange blossom; pear and pink pepper. Stir 1 minute, add alcohol slowly, stir 2 minutes, funnel into an amber spray bottle and label.\n\nMacerate 14 days in darkness, shaking daily for week one; rest 48 hours. Expect pear-pepper, white flowers, then coffee-vanilla woods.\n\nSafety: Flammable; avoid heat, eyes, broken skin and children. Patch-test inside the elbow for 24 hours; stop if irritation occurs."


def main() -> None:
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 1000
    assert text.strip()
    sandbox_path = Path("/output/entry.txt")
    try:
        sandbox_path.parent.mkdir(parents=True, exist_ok=True)
        sandbox_path.write_text(text, encoding="utf-8")
    except OSError:
        fallback = Path.cwd() / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
