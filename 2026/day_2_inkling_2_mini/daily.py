#!/usr/bin/env python3
"""2026 Day 2 - Fulminating Farmland (Python 3, attempt by inkling-2-mini).

Waypoints repeat in the fixed pattern r,o,y,g,b,v (index 0..5). The robot
starts at a red waypoint. An instruction for a color moves the robot to the
next waypoint of that color (same color -> 6 steps ahead).

Part One: total distance traveled for the given program.
Part Two: rearrange the program so that, greedily, each instruction causes
the robot to move as far as possible from the current position.

Run: python3 daily.py   (falls back to the statement's worked example when
input.txt is missing or empty)
"""

from collections import Counter

COLORS = "roygbv"

SAMPLE = "obbvb"
SAMPLE_PART1 = 16
SAMPLE_PART2 = "rrbbyy"  # statement's stated answer: total distance 32
SAMPLE_PART2_TOTAL = 32


def parse(text):
    """Parse the puzzle input: a single-line program of color letters."""
    return "".join(text.split())


def distance(color, position):
    """Steps from `position` (0-indexed waypoint) to the next `color` waypoint."""
    d = (COLORS.index(color) - (position % 6)) % 6
    return d if d else 6


def part1(program):
    pos = 0
    total = 0
    for ch in program:
        d = distance(ch, pos)
        total += d
        pos += d
    return total


def part2(program):
    pos = 0
    total = 0
    remaining = Counter(program)
    while remaining:
        distances = {ch: distance(ch, pos) for ch in remaining}
        best = max(distances.values())
        tied = [ch for ch, d in distances.items() if d == best]
        if len(tied) > 1:
            raise ValueError(
                f"tie at position {pos}: {tied} all move {best} steps"
            )
        ch = tied[0]
        total += best
        pos += best
        remaining[ch] -= 1
        if remaining[ch] == 0:
            del remaining[ch]
    return total


def main():
    try:
        with open("input.txt", encoding="utf-8") as f:
            text = f.read()
        program = parse(text)
        source = "input.txt"
    except OSError:
        program = SAMPLE
        source = "worked example (input.txt missing/empty)"

    if not program:
        program = SAMPLE
        source = "worked example (input.txt missing/empty)"

    print(f"source: {source} ({len(program)} instructions)")
    print(f"part 1: {part1(program)}")
    print(f"part 2: {part2(program)}")


if __name__ == "__main__":
    main()
