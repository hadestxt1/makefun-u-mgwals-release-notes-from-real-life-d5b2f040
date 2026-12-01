"""Release Notes From Real Life - make.fun entry.

Writes one changelog line about an everyday habit to /output/entry.txt.
Deterministic and model-free: the text is fixed, with no clock, no
randomness, and no network access.
"""

import os

ENTRY_TEXT = (
    "v2.6.1 - Known issue #001: microwave still stopped at 0:01 "
    "to avoid the beep. Leftovers remain classified as ordnance."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
