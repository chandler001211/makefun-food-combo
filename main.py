#!/usr/bin/env python3
"""make.fun bounty entry: Defend Your Weirdest Food Combo in One Line.

Writes one line (178 characters, English) to /output/entry.txt.
Bounty: https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870
"""

import os

LINE = (
    "Cottage cheese on hot toast with honey and cracked pepper: "
    "the warm bread melts the curds into savory custard, "
    "the honey says dessert, the pepper says dinner, and both are right."
)


def main() -> None:
    assert len(LINE) == 178, len(LINE)
    assert "\n" not in LINE
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
