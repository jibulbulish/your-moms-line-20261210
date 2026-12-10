"""Entry for make.fun competition
u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7:
"Your Mom's Most Repeated Line".

Writes one line (English, at most 200 characters): the sentence a mom
repeats most often, tied to the exact recurring moment of leaving
the house.

Standard library only. No network, no reads outside this repository.
"""

import os

LINE = (
    "Keys, wallet, phone \u2014 and call me the second you get there, "
    "not when you remember."
)


MAX_CHARS = 200  # competition gate: one line, 1-200 characters


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    assert LINE.strip(), "line must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
