"""Empty Mug, 3 PM: one text, 160 characters.

Writes a single text message from an empty desk mug begging its
owner for an afternoon refill to /output/entry.txt.
"""

import os

TEXT = (
    "3:09 PM, empty since 11:47: you refilled the blue bottle twice "
    "and misted the fern once. Refill me, or I start "
    "photosynthesizing out of spite."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
