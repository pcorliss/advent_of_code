"""Advent of Code 2026, Day 2: Fulminating Farmland.

Waypoints repeat on a six-colour cycle "roygbv". The robot starts on the red
waypoint (cycle index 0) and follows a program of colour letters, always
walking forward to the very next waypoint of the indicated colour. Part 1 asks
for the total distance travelled.
"""

import os
import sys

COLORS = "roygbv"
OFFSET = {c: i for i, c in enumerate(COLORS)}
PERIOD = len(COLORS)

# The statement's worked examples; the first one is the canonical SAMPLE.
SAMPLE = "obbvb"
SAMPLE_ANSWERS = {
    "obbvb": 16,
    "roygbv": 11,
    "vbgyor": 30,
    "vvvvvv": 35,
}

# Part 2's worked examples: (program, rearranged total distance)
SAMPLE_ANSWERS_P2 = {
    "rybryb": 32,
    "vrvbvg": 33,
    "groovyyoyo": 55,
    "roygbvroygbvroygbv": 103,
}


def parse(text):
    """Return the program as a string of colour letters.

    Accepts the real input (which may be a single line, possibly with trailing
    whitespace/newlines) and anything newline-separated.
    """
    prog = "".join(ch for ch in text if ch in OFFSET)
    if not prog:
        raise ValueError("empty program")
    return prog


def step(pos, color):
    """Distance from `pos` to the next waypoint of `color` strictly ahead.

    The waypoint at index i has colour COLORS[i % 6]; the next occurrence of
    `color` is ((offset - pos) % PERIOD) away, except that a same-colour
    waypoint is a full lap away, never zero.
    """
    dist = (OFFSET[color] - pos) % PERIOD
    return dist if dist else PERIOD


def part1(program):
    total = 0
    pos = 0  # starts on a red waypoint
    for i, color in enumerate(program):
        if color not in OFFSET:
            raise ValueError(f"unknown colour {color!r} at index {i}")
        d = step(pos, color)
        total += d
        pos += d
    return total


def best_move(pos, counts):
    """The colour with the strictly-furthest move among those still available.

    From a given position the six colours have six distinct distances (6, 5,
    ... 1), so the argmax is unique as long as it exists.
    """
    ranked = sorted(
        ((step(pos, c), c) for c in counts if counts[c] > 0), reverse=True
    )
    if len(ranked) >= 2 and ranked[0][0] == ranked[1][0]:
        raise ValueError(f"tie for furthest move at position {pos}: {ranked[:2]}")
    return ranked[0][1]


def rearrange(program):
    """Greedy rearrangement: returns (order, total_distance).

    At each step, play the colour with the furthest move that still has an
    unused instruction left.
    """
    counts = {c: program.count(c) for c in OFFSET}
    order = []
    total = 0
    pos = 0
    for _ in range(len(program)):
        c = best_move(pos, counts)
        counts[c] -= 1
        d = step(pos, c)
        total += d
        pos += d
        order.append(c)
    return "".join(order), total


def part2(program):
    """Total distance of the greedily rearranged program."""
    return rearrange(program)[1]


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "input.txt")
    if os.path.exists(path) and os.path.getsize(path) > 0:
        text = open(path, encoding="utf-8").read()
        source = "input.txt"
    else:
        text = SAMPLE
        source = "SAMPLE"

    program = parse(text)
    print(f"source: {source} ({len(program)} instructions)")
    print(f"part1: {part1(program)}")
    print(f"part2: {part2(program)}")


if __name__ == "__main__":
    sys.exit(main())
