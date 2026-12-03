"""Advent of Code 2026, Day 3: Foggy Forest.

The map is a grid of trees (`#`) and ground (`.`). An artificial forest has
trees spaced evenly enough that four trees land exactly on the corners of a
grid-aligned (axis-aligned) square. Part 1 counts how many such squares the map
contains.

A square is determined by its top-left corner (r, c) and its side length s >= 1;
its corners are (r, c), (r, c+s), (r+s, c), (r+s, c+s). Interiors are irrelevant
-- only the four corners have to be trees.

Each row is packed into an integer bitmask, so "row r has trees at both c and
c+s" is `mask & (mask >> s)` having bit c set. That makes counting a single
popcount per (side, top row) pair.
"""

import os
import sys

TREE = "#"
GROUND = "."

# The statement's worked examples: (map text, stated square count). The 5x5
# fully-planted map is the canonical SAMPLE because it is the one the statement
# gives the largest, most discriminating total for.
SAMPLE = """\
#####
#####
#####
#####
#####"""

SAMPLE_ANSWERS = {
    # "each of these small maps contains one square"
    """\
#...#
.....
.....
.....
#...#""": 1,
    """\
.#..#
.....
.....
.#..#
.....""": 1,
    """\
.....
.....
.##..
.##..
.....""": 1,
    """\
#.###
.##.#
##.##
.#.#.
.##.#""": 1,
    # "these maps each contain two squares"
    """\
#..#
.##.
.##.
#..#""": 2,
    """\
#...#
.....
..#.#
.....
#.#.#""": 2,
    """\
#...#..
.......
..#...#
.......
#...#..
.......
..#...#""": 2,
    """\
.##..
.##.#
.....
#.##.
..##.""": 2,
    # "this map contains 5 squares (four small and one large)"
    """\
#.#.#
.....
#.#.#
.....
#.#.#""": 5,
    # "this map contains 30 squares"
    SAMPLE: 30,
}

# Part 2's worked examples -- the same grid-aligned maps still qualify, now
# joined by tilted ones, and the totals grow.
SAMPLE_ANSWERS_P2 = {
    """\
#...#
.....
.....
.....
#...#""": 1,
    """\
.#...
....#
.....
#....
...#.""": 1,
    """\
..#..
.....
#...#
.....
..#..""": 1,
    """\
....#..
.......
#......
.......
......#
.......
..#....""": 1,
    """\
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""": 6,
    """\
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""": 6,
    """\
#.###
.##.#
##.##
.#.#.
.##.#""": 5,
    """\
#######
#######
#######
#######
#######
#######
#######""": 196,
}


def parse(text):
    """Return the map as a list of equal-length strings, top row first.

    Blank lines are ignored. Raises on anything that is not `#`/`.`, on a
    ragged map, or on an empty one -- a silently-truncated row would quietly
    lose squares rather than fail loudly.
    """
    rows = [line for line in text.splitlines() if line.strip() != ""]
    for i, row in enumerate(rows):
        bad = set(row) - {TREE, GROUND}
        if bad:
            raise ValueError(f"row {i} has unexpected characters: {sorted(bad)}")
    widths = {len(row) for row in rows}
    if not rows:
        raise ValueError("empty map")
    if len(widths) != 1:
        raise ValueError(f"ragged map, widths: {sorted(widths)}")
    return rows


def row_masks(rows):
    """Pack each row into an int whose bit c is set iff rows[r][c] is a tree.

    Bit 0 is column 0, so shifting right by s aligns column c+s with column c.
    """
    masks = []
    for row in rows:
        m = 0
        for c, ch in enumerate(row):
            if ch == TREE:
                m |= 1 << c
        masks.append(m)
    return masks


def count_squares(rows):
    """Count axis-aligned squares whose four corners are all trees.

    For a fixed side s and top row r, bit c is set in
    `top & (top >> s) & bot & (bot >> s)` exactly when all four corners
    (r, c), (r, c+s), (r+s, c), (r+s, c+s) are trees. Columns c with
    c + s >= width can never have a tree there, so the shifted terms already
    exclude them and no extra column bound is needed.
    """
    if not rows:
        return 0
    height, width = len(rows), len(rows[0])
    masks = row_masks(rows)
    total = 0
    for s in range(1, min(height, width)):
        for r in range(height - s):
            top, bot = masks[r], masks[r + s]
            total += bin(top & (top >> s) & bot & (bot >> s)).count("1")
    return total


def part1(text_or_rows):
    rows = parse(text_or_rows) if isinstance(text_or_rows, str) else text_or_rows
    return count_squares(rows)


def count_all_squares(rows):
    """Count squares at any rotation whose four corners are all trees.

    A square is pinned down by one of its diagonals: given opposite corners A
    and C, the other two corners are the midpoint plus/minus the half-diagonal
    rotated 90 degrees.  With A=(r1,c1), C=(r2,c2):

        B = ((r1+r2-(c2-c1))/2, (c1+c2+(r2-r1))/2)
        D = ((r1+r2+(c2-c1))/2, (c1+c2-(r2-r1))/2)

    Both land on lattice points exactly when r1+r2+c1+c2 is even -- the two
    parity requirements are the same condition mod 2.  Every square has two
    diagonals, so each square is found twice and the total is halved.  If B and
    D are trees they are inside the map by construction, so no bounds check is
    needed.
    """
    trees = {(r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == TREE}
    pts = sorted(trees)
    found = 0
    for i, (r1, c1) in enumerate(pts):
        for (r2, c2) in pts[i + 1:]:
            if (r1 + r2 + c1 + c2) & 1:
                continue  # the other two corners would fall off-lattice
            # twice the coordinates, so the parity test above is exact
            sr, sc = r1 + r2, c1 + c2
            dr, dc = c2 - c1, r2 - r1
            b = ((sr - dr) // 2, (sc + dc) // 2)
            d = ((sr + dr) // 2, (sc - dc) // 2)
            if b in trees and d in trees:
                found += 1
    return found // 2


def part2(text_or_rows):
    rows = parse(text_or_rows) if isinstance(text_or_rows, str) else text_or_rows
    return count_all_squares(rows)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    path = argv[0] if argv else os.path.join(os.path.dirname(__file__), "input.txt")
    if os.path.exists(path) and os.path.getsize(path) > 0:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        source = path
    else:
        text = SAMPLE
        source = "SAMPLE (input.txt missing or empty)"
    rows = parse(text)
    print(f"input: {source} ({len(rows)}x{len(rows[0])})")
    print(f"part 1: {count_squares(rows)}")
    print(f"part 2: {count_all_squares(rows)}")


if __name__ == "__main__":
    main()
