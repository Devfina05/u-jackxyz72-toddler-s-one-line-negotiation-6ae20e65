"""Toddler's One-Line Negotiation entry.

Writes one funny toddler negotiation line to /output/entry.txt.
The joke is a tiny contract: the toddler offers closed eyes during
the story, then quietly makes hearing the ending the trigger for
another story -- sleep is never actually promised.
"""

import os
from pathlib import Path

OPENING = "Okay, deal: I keep my eyes closed for the story, "
PUNCHLINE = "and if I hear the end, I get one more."
ENTRY = OPENING + PUNCHLINE


def main() -> None:
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError(f"entry is {len(ENTRY)} characters, outside 1-120")
    if not ENTRY.strip() or "\n" in ENTRY:
        raise ValueError("entry must be one non-blank line")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
