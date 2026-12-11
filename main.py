"""Write the one-line 3-ingredient recipe entry to /output/entry.txt.

The trick is a soy-sauce cure: burying raw yolks in soy sauce for
8 hours draws out water and firms them into a jammy, amber gel.
Spooned over steaming rice, the cured yolk reads as salty and
fudgy -- the poor cook's bottarga, from just three ingredients.
"""

import os

# The three named ingredients and the cure parameters that shape the line.
INGREDIENTS = ("egg yolks", "soy sauce", "rice")
YOLK_COUNT = 4
CURE_HOURS = 8
MAX_CHARS = 160

ENTRY = (
    f"Bury {YOLK_COUNT} egg yolks in soy sauce {CURE_HOURS} hours, then "
    "spoon them, jammy and amber, over steaming rice: salty-fudgy, "
    "like bottarga shavings."
)


def validate_entry(entry: str) -> None:
    """Enforce the bounty limits: one line, at most 160 characters."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    # Exactly the three named ingredients must appear in the text.
    missing = [name for name in INGREDIENTS if name not in entry]
    if missing:
        raise ValueError(f"entry is missing ingredients: {missing}")
    if len(INGREDIENTS) != 3:
        raise ValueError("recipe must use exactly 3 ingredients")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
