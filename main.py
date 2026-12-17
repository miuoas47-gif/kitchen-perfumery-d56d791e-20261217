#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write a short Libre-inspired DIY kitchen perfume recipe to entry.txt."""
import os
from pathlib import Path

ENTRY = """Libre-Inspired Kitchen Perfume — 10g bottle
An original inspired-by blend, not the proprietary formula.
TOP: lavender oil 0.60g; mandarin oil 0.40g; blackcurrant bud absolute 0.10g; petitgrain oil 0.30g
HEART: lavender absolute 0.50g; orange blossom absolute 0.35g; jasmine absolute 0.30g
BASE: white musk accord 0.45g; vanilla absolute 0.40g; cedarwood oil 0.30g; ambroxan 0.15g (kitchen-safe ambergris substitute)
Carrier: perfumer's alcohol 6.15g. Total: 10.00g.
1) Weigh alcohol into a clean glass vial on a kitchen scale. Use droppers, tare scale. Add base, then heart, then top; swirl gently.
2) Cap, label, keep dark 14 days, shaking daily. Rest 2 days, then decant into a spray bottle.
Safety: patch-test on inner elbow for 24 hours; stop if irritated. Flammable—keep from heat/flame."""


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        path = Path(env)
        path.mkdir(parents=True, exist_ok=True)
        return path
    try:
        path = Path("/output")
        path.mkdir(parents=True, exist_ok=True)
        probe = path / ".write-test"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return path
    except OSError:
        path = Path.cwd() / "output"
        path.mkdir(parents=True, exist_ok=True)
        return path


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    (output_dir() / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
