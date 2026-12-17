"""Write one cold brew concentrate recipe to entry.txt.

The recipe is a single line of at most 180 characters: exact grams of
coffee and water, a grind cue, a steep time, a dilution ratio, and one
pro secret that keeps bitterness out of the cup.
"""

import os

LINE = (
    "100g coarse coffee (breadcrumbs) + 600g room-temp water in jar. "
    "Stir, cover, steep 16h. Strain twice via paper; never squeeze "
    "grounds; it pulls bitter fines. Dilute 1:1 over ice."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
