"""One Emoji, One Dream Vacation: write the chosen emoji to /output/entry.txt."""

import os

ENTRY = "\U0001f30c"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
