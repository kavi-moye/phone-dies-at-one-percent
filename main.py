"""One-line entry: a joke about the moment a phone dies at 1%.

The laugh comes from a lived-in betrayal: at 1% the phone suddenly finds
energy for every background task it postponed all day, then asks for a
rating on the way out.
"""

import os

LINE = (
    "At 1%, my phone found the strength to update 47 apps, back up three "
    "years of photos, ask if I was enjoying the experience, then died."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
