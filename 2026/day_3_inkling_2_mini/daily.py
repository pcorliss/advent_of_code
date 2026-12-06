#!/usr/bin/env python3
"""2026 Day 3 - Foggy Forest (Python 3, attempt by inkling-2-mini).

The map is a grid: '#' = tree, '.' = ground. Count grid-aligned squares whose
four corners are all trees.

Run: python3 daily.py   (falls back to the statement's worked example when
input.txt is missing or empty; part 2 prints until it is released)
"""

SAMPLE = """#.#.#
.....
#.#.#
.....
#.#.#"""  # statement's worked example: 5 squares


def parse(text):
    return [line for line in text.splitlines() if line]


def part1(grid):
    """Count grid-aligned squares with tree corners."""
    rows = len(grid)
    cols = len(grid[0])
    count = 0
    for r1 in range(rows):
        for c1 in range(cols):
            if grid[r1][c1] != '#':
                continue
            for r2 in range(r1 + 1, rows):
                d = r2 - r1
                for c2 in range(c1 + 1, cols):
                    if c2 - c1 != d:
                        continue
                    if (grid[r2][c1] == '#'
                            and grid[r1][c2] == '#'
                            and grid[r2][c2] == '#'):
                        count += 1
    return count


def part2(grid):
    """Count squares (any rotation) with tree corners."""
    rows = len(grid)
    cols = len(grid[0])
    trees = [(r, c) for r in range(rows) for c in range(cols)
             if grid[r][c] == '#']
    squares = set()
    n = len(trees)
    for i in range(n):
        r1, c1 = trees[i]
        # math coords: x = col, y = row
        x1, y1 = c1, r1
        for j in range(i + 1, n):
            r2, c2 = trees[j]
            x2, y2 = c2, r2
            dx, dy = x2 - x1, y2 - y1
            sx, sy = x1 + x2, y1 + y2
            # other diagonal endpoints, in (row, col) grid coordinates:
            # p1: x = (sx - dy)/2, y = (sy + dx)/2
            # p2: x = (sx + dy)/2, y = (sy - dx)/2
            if (sx - dy) % 2 or (sx + dy) % 2 or (sy + dx) % 2 or (sy - dx) % 2:
                continue
            p1 = ((sy + dx) // 2, (sx - dy) // 2)
            p2 = ((sy - dx) // 2, (sx + dy) // 2)
            if (0 <= p1[0] < rows and 0 <= p1[1] < cols
                    and 0 <= p2[0] < rows and 0 <= p2[1] < cols
                    and grid[p1[0]][p1[1]] == '#'
                    and grid[p2[0]][p2[1]] == '#'):
                key = tuple(sorted([(r1, c1), (r2, c2), p1, p2]))
                squares.add(key)
    return len(squares)


def main():
    try:
        with open("input.txt", encoding="utf-8") as f:
            grid = parse(f.read())
        source = "input.txt"
    except OSError:
        grid = parse(SAMPLE)
        source = "worked example (input.txt missing/empty)"

    if not grid:
        grid = parse(SAMPLE)
        source = "worked example (input.txt missing/empty)"

    print(f"source: {source} ({len(grid)}x{len(grid[0])})")
    print(f"part 1: {part1(grid)}")
    try:
        print(f"part 2: {part2(grid)}")
    except NotImplementedError as e:
        print(f"part 2: not started yet ({e})")


if __name__ == "__main__":
    main()
