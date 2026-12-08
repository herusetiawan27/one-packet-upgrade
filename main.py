# SPDX-License-Identifier: MIT
"""Noodle upgrade entry: write the judged line to /output/entry.txt."""
from pathlib import Path

ENTRY_TEXT = (
    "Whisk a raw egg yolk into the hot broth off the heat, then toss: "
    "the soup turns silky and golden, coating each springy strand "
    "like carbonara without the bacon."
)


def write_entry() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
