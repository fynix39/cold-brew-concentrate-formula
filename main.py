"""Emit a single cold brew concentrate recipe as entry.txt.

Version 3 of the entry. It fixes the three weaknesses of version 2:
the confusing "(sea salt)" grind cue is gone, the measured 0.5g salt
is dissolved in the steep water first (with its purpose stated)
instead of being added after filtering, and the steep location is
named (fridge) for clarity. The 1:5 ratio is stated outright.
"""

import os
from pathlib import Path

RECIPE = (
    "100g coarse coffee + 500g filtered 20C water (1:5), "
    "0.5g salt dissolved first to mute bitterness; "
    "stir, cover, fridge-steep 18h. "
    "Paper-filter, never squeeze; dilute 1:1 over ice."
)

# The brief caps the entry at 180 characters; fail loudly rather than
# emit an over-length recipe if the text is ever edited past the cap.
MAX_RECIPE_CHARS = 180
MIN_RECIPE_CHARS = 1
assert MIN_RECIPE_CHARS <= len(RECIPE) <= MAX_RECIPE_CHARS, len(RECIPE)


def write_entry() -> Path:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(RECIPE + "\n", encoding="utf-8", newline="\n")
    target.chmod(0o644)
    return target


if __name__ == "__main__":
    write_entry()
