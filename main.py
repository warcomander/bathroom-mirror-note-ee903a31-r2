#!/usr/bin/env python3
"""Write one bathroom-mirror note to /output/entry.txt.

The note is left for a partner who is about to be conned by the
cat: Miso was already fed at 6, whatever starving-since-2019 act
she performs next. The warmth is in the act itself — someone got
up first, fed the cat, and left a warning plus a good-luck wish
behind, so the first thing read that morning is care, not a con.
"""

from pathlib import Path

ENTRY = (
    "I fed Miso at 6. She will tell you she hasn't eaten since "
    "2019. Believe the note, not the cat. Love you — good luck today."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARACTERS = 140


def validate_entry(entry: str) -> None:
    """Raise ValueError unless the entry obeys the format rules.

    The gate accepts UTF-8 text of 1 to 140 characters, not only
    white space. This entry is also held to one glanceable line
    with single spacing, keeping the named cat, the feeding hour,
    the 2019 exaggeration and the closing good-luck wish.
    """
    if not 1 <= len(entry) <= MAX_CHARACTERS:
        raise ValueError("entry must be 1-140 characters")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("entry must be one line")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must not have padded spacing")
    entry.encode("utf-8")
    if not entry.endswith("."):
        raise ValueError("entry must close as one finished line")
    if "!" in entry:
        raise ValueError("entry must land without shouting")
    if "Miso" not in entry:
        raise ValueError("entry must keep the named cat")
    if "fed Miso at 6" not in entry:
        raise ValueError("entry must keep the feeding hour")
    if "since 2019" not in entry:
        raise ValueError("entry must keep the exaggeration")
    if "Believe the note, not the cat" not in entry:
        raise ValueError("entry must keep the warning turn")
    if "good luck today" not in entry:
        raise ValueError("entry must close on the good-luck wish")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
