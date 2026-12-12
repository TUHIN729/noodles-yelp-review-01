#!/usr/bin/env python3
"""One-line Yelp review, spoken by the packet itself."""

import os

LINE = (
    "★★☆☆☆ Third packet this week, boiled 2:11am in yesterday's "
    "unwashed mug over his blank 9am assignment — he didn't pick me "
    "over sleep, he picked me over starting, and I'd let him again Thursday."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
