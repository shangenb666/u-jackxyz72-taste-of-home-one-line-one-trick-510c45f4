"""Taste of home: one dish, one trick, one line.

Craft: named dish first, exactly one doable trick (tomatoes fried in
the egg pan's leftover oil until they slump into jam), and an ending
that has already happened -- the sister has stolen the last bowl.
"""

import os

# One trick only, counted: 176 characters, 178 UTF-8 bytes.
ENTRY = (
    "Mum's tomato-egg noodles: fry the tomatoes in the egg pan's "
    "leftover oil till they slump into jam, then toss — it tastes "
    "like Sunday, and my sister already stole the last bowl."
)


def main() -> None:
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
