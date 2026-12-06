#!/usr/bin/env python3
"""2026 Day 6 - Obscured Airfield (Python 3, attempt by inkling-2-mini).

The lighting system is a large, square grid of lights; each light is wired to
its orthogonally adjacent lights.  The instruction manual lists, per light, the
other lights it is connected to (connections are undirected; a light need not
appear as the source of a line to be wired).  Find the ID of the light exactly
in the middle of the grid.

Run: python3 daily.py   (falls back to the statement's worked example when
input.txt is missing or empty; part 2 prints until it is released)
"""

import sys
from itertools import permutations

SAMPLE_INPUT = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""
SAMPLE_PART1 = 6  # statement's stated middle light for the worked example

# Part Two: flipping and rotating the grid so lights 1, 2, 3 land at stated
# coordinates.  The worked example places 1 at 11,20 / 2 at 10,22 / 3 at 12,20
# and says light 7 then lands at 12,22.
SAMPLE_PART2_TARGETS = [(1, (11, 20)), (2, (10, 22)), (3, (12, 20))]
SAMPLE_PART2_LIGHT = 7
SAMPLE_PART2_ANSWER = (12, 22)  # statement's stated Part Two example answer

REAL_PART2_TARGETS = [(1, (47, 30)), (2, (29, 59)), (3, (56, 35))]
REAL_PART2_LIGHT = 2026

DIRS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def parse(text):
    """Parse the manual into an undirected adjacency dict: id -> set of ids."""
    adj = {}
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        head, sep, rest = line.partition("-")
        if not sep:
            raise ValueError(f"malformed line (expected '<id>-<neighbors>'): {line!r}")
        node = int(head.strip())
        neighbors = [int(x.strip()) for x in rest.split(",") if x.strip()]
        adj.setdefault(node, set()).update(neighbors)
        for other in neighbors:
            adj.setdefault(other, set()).add(node)
    return adj


def grid_size(nodes):
    """The grid must be square with an odd side so it has one middle light."""
    count = len(nodes)
    n = int(round(count ** 0.5))
    if n * n != count:
        raise ValueError(f"expected a perfect square number of lights, got {count}")
    if n < 2:
        raise ValueError(f"grid too small to have a middle light: {count} light(s)")
    if n % 2 == 0:
        raise ValueError(f"grid size {n} is even - there is no unique middle light")
    return n


def _candidate_cells(cell, n, used):
    x, y = cell
    for dx, dy in DIRS:
        cx, cy = x + dx, y + dy
        if 0 <= cx < n and 0 <= cy < n and (cx, cy) not in used:
            yield (cx, cy)


def _search(placement, adj, n):
    """Backtracking search for a full n x n grid layout compatible with the
    manual.  Returns the placement dict {node: (x, y)} or None.
    A placed cell may only be orthogonally adjacent to manual-adjacent cells."""
    used = set(placement.values())
    remaining = [u for u in adj if u not in placement]
    if not remaining:
        return placement

    # Most-constrained-first: the remaining node with the most placed neighbors.
    best_node = max(
        remaining,
        key=lambda u: sum(1 for v in adj[u] if v in placement),
    )
    placed = [v for v in adj[best_node] if v in placement]

    candidates = None
    for v in placed:
        cells = set(_candidate_cells(placement[v], n, used))
        candidates = cells if candidates is None else candidates & cells
    if not candidates:
        return None

    for cell in sorted(candidates):
        new_placement = dict(placement)
        new_placement[best_node] = cell
        inv = {c: u for u, c in new_placement.items()}
        # Extra-adjacency check: the cells orthogonal to this one must only
        # host manual neighbors of best_node (or be empty).
        ok = True
        for dx, dy in DIRS:
            cx, cy = cell[0] + dx, cell[1] + dy
            if 0 <= cx < n and 0 <= cy < n:
                other = inv.get((cx, cy))
                if other is not None and other not in adj[best_node]:
                    ok = False
                    break
        if not ok:
            continue
        result = _search(new_placement, adj, n)
        if result is not None:
            return result
    return None


def _check_full_grid(placement, adj, n):
    """Verify the placement is exactly a full n x n grid with the manual's edges."""
    cells = set(placement.values())
    if len(cells) != n * n:
        return False
    for x, y in cells:
        if not (0 <= x < n and 0 <= y < n):
            return False
    inv = {c: u for u, c in placement.items()}
    for u in adj:
        for v in adj[u]:
            x1, y1 = placement[u]
            x2, y2 = placement[v]
            if abs(x1 - x2) + abs(y1 - y2) != 1:
                return False
    for u, (x, y) in placement.items():
        for dx, dy in DIRS:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < n:
                other = inv.get((nx, ny))
                if other is None or other not in adj[u]:
                    return False
    return True


def layout(adj):
    """Reconstruct the grid layout from the manual's connections.

    Returns the placement dict {node: (x, y)}.  Raises ValueError if the
    manual cannot be completed into the described full square grid, or if
    the layouts found disagree on the middle light.
    """
    nodes = list(adj)
    n = grid_size(nodes)
    # Depth of the backtracking search is the number of lights.
    sys.setrecursionlimit(max(sys.getrecursionlimit(), n * n + 100))

    corners = [u for u in nodes if len(adj[u]) == 2]
    if len(corners) != 4:
        raise ValueError(
            f"expected 4 corner lights (degree 2), found {len(corners)}: "
            + ", ".join(str(c) for c in corners)
        )

    placements = []
    seen = set()
    for A in corners:
        for B, C in permutations(list(adj[A]), 2):
            placement = {A: (0, 0), B: (1, 0), C: (0, 1)}
            result = _search(placement, adj, n)
            if result is None or not _check_full_grid(result, adj, n):
                continue
            key = tuple(sorted(result.items()))
            if key in seen:
                continue
            seen.add(key)
            placements.append(result)

    if not placements:
        raise ValueError("no square-grid layout matches the instruction manual")

    # The middle cell is fixed by every square symmetry, so every valid layout
    # must agree on its light — refuse to guess if they don't.
    center = (n // 2, n // 2)
    center_nodes = {
        node for p in placements for node, cell in p.items() if cell == center
    }
    if len(center_nodes) != 1:
        raise ValueError(f"layouts disagree on the middle light: {center_nodes}")

    return placements[0]


def dihedral_matrices():
    """The 8 rotations/reflections of the square grid as 2x2 signed matrix
    tuples, each entry (a, b) meaning (x, y) -> (a, b) = (sx*x + 0*y, 0*x + sy*y)
    or, with axes swapped, (x, y) -> (sy*y, sx*x)."""
    mats = set()
    for swap in (False, True):
        for sx in (1, -1):
            for sy in (1, -1):
                if swap:
                    mats.add(((0, sy), (sx, 0)))
                else:
                    mats.add(((sx, 0), (0, sy)))
    return sorted(mats)


def oriented_placement(adj, targets):
    """Rotate/flip the grid (and translate it) so that the lights in `targets`
    land on the given absolute coordinates.  Returns {node: (x, y)} in absolute
    coordinates.  Raises ValueError if no single dihedral orientation matches.
    """
    placement = layout(adj)
    cell = dict(placement)

    anchor_id, anchor_coord = targets[0]
    if anchor_id not in cell:
        raise ValueError(f"light {anchor_id} not in the grid")
    anchor_cell = cell[anchor_id]

    diffs_mine = []
    diffs_target = []
    for other_id, (tx, ty) in targets[1:]:
        if other_id not in cell:
            raise ValueError(f"light {other_id} not in the grid")
        o = cell[other_id]
        diffs_mine.append((o[0] - anchor_cell[0], o[1] - anchor_cell[1]))
        diffs_target.append((tx - anchor_coord[0], ty - anchor_coord[1]))

    valid = []
    for M in dihedral_matrices():
        ok = True
        for (dx, dy), (tx, ty) in zip(diffs_mine, diffs_target):
            rx = M[0][0] * dx + M[0][1] * dy
            ry = M[1][0] * dx + M[1][1] * dy
            if (rx, ry) != (tx, ty):
                ok = False
                break
        if ok:
            valid.append(M)
    if len(valid) != 1:
        raise ValueError(
            f"expected exactly one orientation matching the stated coordinates, "
            f"found {len(valid)}"
        )
    M = valid[0]

    # Translation: where the anchor light lands (exactly (47, 30) etc.).
    t = (
        anchor_coord[0] - (M[0][0] * anchor_cell[0] + M[0][1] * anchor_cell[1]),
        anchor_coord[1] - (M[1][0] * anchor_cell[0] + M[1][1] * anchor_cell[1]),
    )

    out = {}
    for node, (x, y) in cell.items():
        out[node] = (
            M[0][0] * x + M[0][1] * y + t[0],
            M[1][0] * x + M[1][1] * y + t[1],
        )
    return out


def center_light(adj):
    placement = layout(adj)
    n = grid_size(set(adj))
    center = (n // 2, n // 2)
    inv = {c: u for u, c in placement.items()}
    return inv[center]


def part1(adj):
    return center_light(adj)


def part2(adj, targets, light):
    return oriented_placement(adj, targets)[light]


def main():
    try:
        with open("input.txt", encoding="utf-8") as f:
            text = f.read()
        if not text.strip():
            raise OSError("input.txt is empty")
        source = "input.txt"
    except OSError:
        text = SAMPLE_INPUT
        source = "worked example (input.txt missing/empty)"

    adj = parse(text)
    print(f"source: {source} ({len(adj)} lights)")
    print(f"part 1: {part1(adj)}")
    target_pairs = REAL_PART2_TARGETS if source == "input.txt" else SAMPLE_PART2_TARGETS
    target_light = REAL_PART2_LIGHT if source == "input.txt" else SAMPLE_PART2_LIGHT
    print(f"part 2: {part2(adj, target_pairs, target_light)}")


if __name__ == "__main__":
    main()
