"""Emit a single cold brew concentrate recipe as entry.txt.

Version 2 of the entry: a stronger 1:5 concentrate (100g coffee to
500g water), an exact 20C steep for 18 hours, and a measured 0.5g
salt secret that mutes bitterness. The recipe text is 175 characters,
inside the 180-character cap, and names every element the brief asks
for: grams of coffee and water, a grind cue, a steep time, a dilution
ratio, and the anti-bitterness secret.
"""

import os
from pathlib import Path

RECIPE = (
    "100g coarse coffee (sea salt) + 500g filtered 20C water; "
    "stir, cover, steep 18h. Paper-filter, never squeeze. "
    "Add 0.5g salt to mute bitterness; dilute 1:1 with water over ice."
)

# The brief caps the entry at 180 characters; fail loudly rather than
# emit an over-length recipe if the text is ever edited past the cap.
MAX_RECIPE_CHARS = 180
assert len(RECIPE) <= MAX_RECIPE_CHARS, len(RECIPE)


def write_entry() -> Path:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(RECIPE + "\n", encoding="utf-8", newline="\n")
    target.chmod(0o644)
    return target


if __name__ == "__main__":
    write_entry()
