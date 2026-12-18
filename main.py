"""Save the burnt rice: exactly three short rescue steps.

Revision: step order protects texture first (no stirring, damp cloth,
no added water), lemon last to cut the burnt smell.
"""

import os

TEXT = (
    "1. Don't stir: lift the pale top layer into a clean bowl, leaving "
    "every dark grain behind.\n"
    "2. Cover the saved rice with a damp cloth for 5 minutes so steam "
    "loosens it without adding water.\n"
    "3. Fluff with a fork and fold in a squeeze of lemon; serve from the "
    "top of the bowl, never scrape the bottom."
)

assert len(TEXT.splitlines()) == 3


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
