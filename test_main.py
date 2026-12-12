# SPDX-License-Identifier: MIT
"""Spoken checks for the Letter Friend redo13 entry.

Survivor: one pile of money made to do two jobs after the bills
landed, then one lesson -- home piles first, spare money only.
"""

from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from main import ENTRY_TEXT as shipped

FINAL_TEXT = (
    "Hey love, I keep picturing you at the table after the bills landed, turning the same money over in your hands, trying to make one pile do two jobs. I did that sum too, love, and the coin took the rent pile first. You were not reckless. Nobody showed you the order. Rent, food, lights, then only then coin money. That order is the lesson I keep now. Money already spoken for is not brave money, whatever the chat calls it. Learn it slowly with me, love. Spare money only is enough."
)

BANNED = [
    "drawer", "kitchen floor", "kettle", "count the zeros", "fifty quid",
    "stairs", "brother", "receipt", "tape label", "copycat", "copy in chat",
    "green screenshot", "supper", "dumb question", "seed", "screensaver",
    "middle address", "fee line", "grey fee", "eleven pounds",
    "bus stop", "get in now", "price and the date", "recovery-form",
    "half-asleep", "refreshing your first coin", "afford to lose",
    "tuition", "half-past-one", "shoes on at the edge of your bed",
    "tap tap", "saying the because", "sick by morning", "without flinching",
    "sick-morning", "cold tea", "thumb hovering", "Tuesday test",
    "boring Tuesday", "vest", "withdrawal", "exchange queue",
    "screenshot-buy", "one pile do two jobs is enough brave",
]


def verify_final() -> None:
    assert shipped == FINAL_TEXT
    assert shipped.strip() == shipped
    assert 1 <= len(shipped) <= 700, len(shipped)
    assert len(shipped.encode("utf-8")) == len(shipped)
    assert "\n" not in shipped
    assert shipped.startswith("Hey love, I keep picturing you at the table")
    assert shipped.endswith("Spare money only is enough.")
    low = shipped.lower()
    for word in BANNED:
        assert word.lower() not in low, word


def verify_lesson() -> None:
    assert "after the bills landed" in shipped
    assert "trying to make one pile do two jobs" in shipped
    assert "the coin took the rent pile first" in shipped
    assert "You were not reckless" in shipped
    assert "Nobody showed you the order" in shipped
    assert "Rent, food, lights, then only then coin money" in shipped
    assert "Money already spoken for is not brave money" in shipped


def verify_load_bearing_ending() -> None:
    assert shipped.rsplit(".", 2)[-2].strip().endswith("is enough")
    downgrade = shipped.replace(
        "Rent, food, lights, then only then coin money",
        "thinking it over carefully sometime",
    )
    assert downgrade != shipped


def verify_run() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run([sys.executable, str(HERE / "main.py")], text=True, capture_output=True)
    assert proc.returncode == 0, proc.stderr
    assert out.read_text(encoding="utf-8") == shipped


if __name__ == "__main__":
    verify_final()
    verify_lesson()
    verify_load_bearing_ending()
    verify_run()
    print("OK", len(shipped))
