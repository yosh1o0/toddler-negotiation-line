"""Write the entry text for the toddler negotiation contest.

The entry is a single line of at most 120 characters, in a toddler's
voice, negotiating bites, stories, and bedtime.
"""

import os
from pathlib import Path

ENTRY_TEXT = "Three bites of the green stuff, TWO stories, then sleep, but Teddy stays awake in case you do fun without me. Deal?"

assert len(ENTRY_TEXT) <= 120
assert "\n" not in ENTRY_TEXT


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
