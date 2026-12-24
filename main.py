"""2 AM Fridge Excuse — make.fun entry.

The fridge's alibi, written to /output/entry.txt.
"""

import os

LINE = (
    "2 a.m. The cheese is gone because someone 'just checked' "
    "six times. I only keep the light on."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
