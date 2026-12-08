# SPDX-License-Identifier: MIT
"""Emit the final One Packet, One Genius Upgrade entry text to /output/entry.txt."""
import os

ENTRY = (
    'Whisk a raw egg yolk into the hot broth off the heat, then toss: the soup turns silky and golden, coating each springy strand like carbonara without the bacon.'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
