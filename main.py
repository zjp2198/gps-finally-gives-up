"""The one line a GPS says out loud at the moment it finally gives up.

v1: a first draft — a confession that the device has been guessing,
and a flat sign-off. Writes the line to /output/entry.txt.
"""

import os

LINE = "I've been guessing since the second left turn. I'm done pretending \u2014 you're on your own now."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
