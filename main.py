"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

The router speaks for itself: one specific 2:13 a.m. scene, one
inverted-logic twist, and the whole confession fits on a single line.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 195


def scene() -> str:
    """The concrete moment the connection died."""
    return "Sorry I dropped you at 2:13 a.m."


def excuse() -> str:
    """The router's evidence: two devices fighting for the same signal."""
    return "your fridge was updating, your doorbell was livestreaming a moth"


def twist() -> str:
    """The reversal: dropping you was a choice, not a failure."""
    return "and I had to choose — the moth had better lighting"


def build_entry() -> str:
    """Assemble scene, excuse, and twist into one line."""
    entry = f"{scene()}: {excuse()}, {twist()}."
    assert "\n" not in entry, "entry must be a single line"
    assert len(entry) <= MAX_CHARS, f"entry is {len(entry)} chars, over {MAX_CHARS}"
    return entry


def main() -> None:
    entry = build_entry()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
