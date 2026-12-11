"""Write the one-line 3-ingredient recipe entry to /output/entry.txt."""

import os

ENTRY = (
    "Bury 4 egg yolks in soy sauce 8 hours, then spoon them, jammy and "
    "amber, over steaming rice: salty-fudgy, like bottarga shavings."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
