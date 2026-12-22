"""Empty Mug, 3 PM: one text, 160 characters.

Writes a single text message from an empty desk mug begging its
owner for an afternoon refill to /output/entry.txt.
"""

import os

TIME_CLAUSE = "3:09 PM, empty since 11:47: "
BOTTLE_CLAUSE = "you refilled the blue bottle twice "
FERN_CLAUSE = "and misted the fern once. "
REFILL_CLAUSE = "Refill me, or I start "
PUNCHLINE = "photosynthesizing out of spite."

TEXT = TIME_CLAUSE + BOTTLE_CLAUSE + FERN_CLAUSE + REFILL_CLAUSE + PUNCHLINE


def main() -> None:
    assert len(TEXT) <= 160, f"text too long: {len(TEXT)} > 160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
