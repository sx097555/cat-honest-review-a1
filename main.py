#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's one-line review of its human to /output/entry.txt.
The line is a single sentence of 107 characters, within the 1-120 limit.

Why this line: it reads like a review form filed by the cat itself
(Food / Doors / My bed), the twist is the rating -- "one star, would nap
here again" -- and every detail is specific: dinner late, doors locked,
the laptop claimed as a bed, 3 a.m. zoomies run across his face.
"""

import os

ENTRY = "Food: late. Doors: locked. My bed: his laptop. 3 a.m. zoomies on his face \u2014 one star, would nap here again."

# The competition gate: /output/entry.txt must be 1-120 characters.
assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} characters, outside 1-120"
assert "\n" not in ENTRY, "entry must be a single line"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")

if __name__ == "__main__":
    main()
