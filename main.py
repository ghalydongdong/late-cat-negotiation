#!/usr/bin/env python3
"""Funniest Reason You Are Running Late — original make.fun entry (144 chars, gate <= 200)."""
import os

ENTRY = "Sorry I'm late — my neighbor's cat locked itself in my hallway and negotiated like it owned the building, so now I technically work for the cat."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
