#!/usr/bin/env python3
"""2026 Day 1 - Dusty Shed (Python 3, attempt by inkling-2-mini).

Part One: multiply together the three most common IDs in the list.
Part Two: multiply together the three least common IDs in the list.

Run: python3 daily.py   (falls back to the statement's worked example when
input.txt is missing or empty)
"""

from collections import Counter
from math import prod

SAMPLE = [
    57, 57, 55, 57, 76, 78, 57, 45, 43, 78,
    43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76,
]


def parse(text):
    """Parse the puzzle input (one integer ID per line)."""
    return [int(line) for line in text.splitlines() if line.strip()]


def _pick_three(ids, most_common):
    counts = Counter(ids)
    items = list(counts.items())
    if most_common:
        items.sort(key=lambda kv: (-kv[1], kv[0]))
    else:
        items.sort(key=lambda kv: (kv[1], kv[0]))
    if len(items) < 3:
        raise ValueError("fewer than 3 distinct IDs in the list")
    # The three IDs are only well-defined when the 3rd and 4th places differ,
    # otherwise which IDs make the cut is a coin flip and we must raise.
    if len(items) > 3 and items[2][1] == items[3][1]:
        raise ValueError(
            "tie at the 3rd/4th place: "
            f"{items[2][0]} and {items[3][0]} both appear {items[2][1]} time(s)"
        )
    return [i for i, _ in items[:3]]


def part1(ids):
    """Product of the three most common IDs."""
    return prod(_pick_three(ids, most_common=True))


def part2(ids):
    """Product of the three least common IDs."""
    return prod(_pick_three(ids, most_common=False))


def main():
    try:
        with open("input.txt", encoding="utf-8") as f:
            text = f.read()
        ids = parse(text)
        source = "input.txt"
    except OSError:
        ids = list(SAMPLE)
        source = "worked example (input.txt missing/empty)"

    if not ids:
        ids = list(SAMPLE)
        source = "worked example (input.txt missing/empty)"

    print(f"source: {source} ({len(ids)} IDs)")
    print(f"part 1: {part1(ids)}")
    print(f"part 2: {part2(ids)}")


if __name__ == "__main__":
    main()
