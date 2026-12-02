"""The one line a GPS says out loud at the moment it finally gives up.

v2: sharpened from the v1 confession draft. The joke is now a twist, not
an apology: the device is not lost at all — it knows exactly where you
are, and quits because it no longer wants to be there with you. Flat,
passive-aggressive, and it names the moment it stops helping.
Writes the line to /output/entry.txt.
"""

import os

LINE = "I know exactly where we are. I just don't want to be here with you anymore. I'm done \u2014 you're on your own."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
