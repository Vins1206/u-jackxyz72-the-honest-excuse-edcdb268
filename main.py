"""The Honest Excuse: write one line to /output/entry.txt."""

import os

LINE = (
    "Sorry it's late — I finished it Tuesday, but last time I handed "
    "work in early I got three new tasks by lunch, so I hid it until "
    "the hiding became the delay."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
