#!/usr/bin/env python3
"""Write the sick-day excuse for the make.fun bounty."""

import os

ENTRY = (
    "Can't come in: fever's 102, I tried to log into the fridge with my "
    "work password three times, and now I'm locked out of my own leftovers."
)


MAX_CHARS = 160  # the brief caps the excuse at 160 characters
# The gag only lands with all three beats: the fever, the work password
# typed at the fridge three times, and the lockout from the leftovers.
REQUIRED_ANCHORS = ("fever's 102", "work password three times", "locked out", "leftovers")


def validate(entry: str) -> str:
    """Fail loudly if the excuse breaks the brief, instead of junk."""
    if not entry.strip():
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if "  " in entry:
        raise ValueError("entry wastes characters on double spaces")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, over the {MAX_CHARS} cap")
    entry.encode("utf-8")  # the gate reads UTF-8; reject anything unencodable
    lowered = entry.lower()
    missing = [a for a in REQUIRED_ANCHORS if a.lower() not in lowered]
    if missing:
        raise ValueError(f"entry is missing required anchors: {missing}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
