"""Empty mug, 3 PM: one text, at most 160 characters.

The mug has watched the printer get refilled twice while it sat dry
on its coaster all afternoon, so it texts its owner with the only
leverage a desk mug has: it was there for the 2:47 typing.
"""

import os

TEXT = (
    "3:00 PM. The printer got refilled twice; I got a coaster. "
    "One coffee, or I tell the keyboard what you typed, deleted, "
    "and typed again at 2:47."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
