#!/usr/bin/env python3
"""Kitchen perfumery: inspired-by recipe from public notes, weighed in grams.

Stdlib only, deterministic, writes entry.txt to MAKEFUN_OUTPUT_DIR.
"""
import os

PARTS = [
    "Inspired-by (public notes only), 30 g total.",
    "Top: blackcurrant fragrance oil 1.2 g, pear oil 0.9 g.",
    "Heart: iris oil 1.5 g, jasmine oil 1.8 g, orange blossom oil 1.2 g.",
    "Base: praline oil 2.4 g, vanilla oil 1.8 g, patchouli oil 0.6 g, tonka oil 0.9 g.",
    "Perfumer's alcohol 17.7 g.",
    "Method: weigh base oils into a clean glass bottle first, add heart, "
    "then top; swirl 30 seconds, add alcohol, cap. Rest dark and cool "
    "14 days, swirling daily; the praline-vanilla sweetness rounds out "
    "in week two. Decant, label with date.",
    "Safety: patch-test one drop on the inner elbow and wait 24 hours; "
    "stop if it itches or reddens, keep away from eyes and broken skin.",
]
LINE = " ".join(PARTS)
LIMIT = 800  # gate 1-800; all grams sum to exactly 30.0
# grams: 1.2+0.9+1.5+1.8+1.2+2.4+1.8+0.6+0.9+17.7 = 30.0


def emit(text):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not folder:
        folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


def main():
    assert 1 <= len(LINE) <= LIMIT
    emit(LINE)
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
