#!/usr/bin/env python3
"""Late excuse involving a negotiating cat."""
from pathlib import Path

EXCUSE = (
    "Sorry I'm late — my neighbor's cat locked itself in my hallway "
    "and negotiated like it owned the building, so now I technically "
    "work for the cat."
)


# Reversal: the cat ends up as the employer.
def emit() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    emit()
