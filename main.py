#!/usr/bin/env python3
"""Kitchen perfumery: an inspired-by recipe weighed in grams.

Built only from La Vie Est Belle's public notes. Writes the recipe to
entry.txt in the make.fun output directory. Stdlib only, deterministic.
646 characters, inside the 800 gate; safety note closes the recipe.
"""
import os

# 30 g batch. Every amount is weighable on a 0.1 g kitchen scale and
# the parts sum to exactly 30.0 g including the alcohol.
TOP = "Top: blackcurrant fragrance oil 1.2 g, pear oil 0.9 g."
HEART = "Heart: iris oil 1.5 g, jasmine oil 1.8 g, orange blossom oil 1.2 g."
BASE = ("Base: praline oil 2.4 g, vanilla oil 1.8 g, "
        "patchouli oil 0.6 g, tonka oil 0.9 g.")
ALCOHOL = "Perfumer's alcohol 17.7 g."
METHOD = ("Method: weigh base oils into a clean glass bottle first, "
          "add heart, then top; swirl 30 seconds, add alcohol, cap. "
          "Rest dark and cool 14 days, swirling daily; the "
          "praline-vanilla sweetness rounds out in week two. "
          "Decant, label with date.")
SAFETY = ("Safety: patch-test one drop on the inner elbow and wait "
          "24 hours; stop if it itches or reddens, keep away from "
          "eyes and broken skin.")

ENTRY = " ".join([
    "Inspired-by (public notes only), 30 g total.",
    TOP, HEART, BASE, ALCOHOL, METHOD, SAFETY,
])
MAX_CHARS = 800  # gate: 1-800 characters
# grams check: 1.2+0.9 + 1.5+1.8+1.2 + 2.4+1.8+0.6+0.9 + 17.7 = 30.0


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output")


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
