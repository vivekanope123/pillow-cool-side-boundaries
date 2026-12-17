"""A pillow texts at midnight, ending with a period.

Only the pillow knows about the three flips hunting the cool side
and what happened to the winning side afterwards.
"""

import os

TEXT = (
    "Midnight check-in: you flipped me three times for the cool "
    "side, then drooled on the winner. We need boundaries."
)


def main():
    assert TEXT.endswith(".")
    assert "cool side" in TEXT and "drooled" in TEXT
    assert len(TEXT) <= 140, len(TEXT)
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(len(TEXT), "characters")
    print(TEXT)


if __name__ == "__main__":
    main()
