# SPDX-License-Identifier: MIT
"""Write the Letter Friend redo13 entry to /output/entry.txt.

One short spoken letter: making one pile of money do two jobs
after the bills landed, then one kept lesson of paying the home
piles first and letting only spare money become coin money.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Hey love, I keep picturing you at the table after the bills landed, turning the same money over in your hands, trying to make one pile do two jobs. I did that sum too, love, and the coin took the rent pile first. You were not reckless. Nobody showed you the order. Rent, food, lights, then only then coin money. That order is the lesson I keep now. Money already spoken for is not brave money, whatever the chat calls it. Learn it slowly with me, love. Spare money only is enough."
)
assert 1 <= len(ENTRY_TEXT) <= 700 and ENTRY_TEXT.strip() == ENTRY_TEXT


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
