"""Cold Brew Concentrate — entry program.

Writes a short recipe (under 100 words) to /output/entry.txt,
where the bounty gate reads it. The recipe gives the exact
coffee-to-water ratio, grind size, steep time, straining
method, and serving dilution.
"""

import os

ENTRY = (
    "Stir 100 g coarsely ground coffee (like raw sugar) into 500 ml "
    "cold filtered water (1:5) in a jar. Cover and steep 14 hours "
    "at room temperature. Pour slowly through a paper coffee "
    "filter, then squeeze gently. For serving, dilute 1 part "
    "concentrate with 2 parts cold water or milk over ice; add "
    "sweetener to taste. Keeps refrigerated up to 10 days."
)


ENTRY_WORDS = len(ENTRY.split())
assert ENTRY_WORDS < 100, ENTRY_WORDS


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
# Cold-brew recipe kept under one hundred words.
# Ratio, steep, strain, and dilution all stated.
