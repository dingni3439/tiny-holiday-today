"""Write one tiny invented holiday to /output/entry.txt."""

import os

LINE = (
    "Sock Reunion Day: pair up every lonely sock in the drawer, "
    "then wear the two that have waited the longest."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
