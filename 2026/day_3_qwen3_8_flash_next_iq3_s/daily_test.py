"""Tests for 2026 Day 3. Run with `pytest -q` from this directory.

Both parts are checked against the statement's worked examples and against an
independent brute-force implementation that uses a different construction.
"""

import pytest

import daily


def brute_force(rows):
    """Independent O(R*C*S) checker: literally test the four corners.

    Deliberately dumb, so it can validate the bitmask formulation in
    daily.count_squares rather than share its assumptions.
    """
    height, width = len(rows), len(rows[0])
    trees = {(r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "#"}
    n = 0
    for s in range(1, min(height, width)):
        for r in range(height - s):
            for c in range(width - s):
                if (
                    (r, c) in trees
                    and (r, c + s) in trees
                    and (r + s, c) in trees
                    and (r + s, c + s) in trees
                ):
                    n += 1
    return n


def brute_force_rot(rows):
    """Independent rotated-square checker, deliberately a different derivation.

    daily.count_all_squares builds a square from a DIAGONAL pair. This one
    builds it from an EDGE pair: walk every ordered pair of trees as adjacent
    corners, rotate that edge 90 degrees for the other two corners, and dedupe
    whole squares with a frozenset so the overcount doesn't matter.
    """
    trees = {(r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "#"}
    seen = set()
    pts = sorted(trees)
    for (r1, c1) in pts:
        for (r2, c2) in pts:
            if (r1, c1) == (r2, c2):
                continue
            pr, pc = -(c2 - c1), r2 - r1  # the edge rotated 90 degrees
            q = (r1 + pr, c1 + pc)
            s = (r2 + pr, c2 + pc)
            if q in trees and s in trees:
                seen.add(frozenset([(r1, c1), (r2, c2), q, s]))
    return len(seen)


def test_stated_examples():
    """Every worked example in the statement, with the total it states."""
    for text, expected in daily.SAMPLE_ANSWERS.items():
        assert daily.part1(text) == expected, text


def test_stated_examples_match_brute_force():
    for text in daily.SAMPLE_ANSWERS:
        rows = daily.parse(text)
        assert daily.count_squares(rows) == brute_force(rows), text


def test_sample_constant_is_one_of_the_examples():
    assert daily.part1(daily.SAMPLE) == 30


def test_single_square_minimal():
    assert daily.part1("##\n##") == 1


def test_three_corners_is_not_a_square():
    assert daily.part1("##\n#.") == 0
    assert daily.part1("#\n#") == 0  # one column can't close a square
    assert daily.part1("##") == 0  # one row can't either


def test_side_length_is_not_limited_to_two():
    # only the outer corners matter; the inside is all ground
    assert daily.part1("#...#\n.....\n.....\n.....\n#...#") == 1
    # an interior tree must not create an extra square
    assert daily.part1("#.#\n...\n#.#") == 1
    assert daily.part1("#.#\n.#.\n#.#") == 1


def test_interior_trees_are_what_make_the_larger_squares():
    # 3x3 ring: every 1x1 needs the centre, which is ground, so only the 2x2
    assert daily.part1("###\n#.#\n###") == 1
    # filling the centre gives four 1x1 plus the same 2x2
    assert daily.part1("###\n###\n###") == 5


def test_full_grid_formula():
    # an n x n fully-planted grid holds sum_{s=1..n-1} (n-s)^2
    for n in (1, 2, 3, 4, 5, 8):
        grid = "\n".join("#" * n for _ in range(n))
        expected = sum((n - s) ** 2 for s in range(1, n))
        assert daily.part1(grid) == expected, n


def test_shifted_columns_use_the_right_offsets():
    # side s spans s+1 columns, so a 2-row grid only ever holds 1x1 squares
    assert daily.part1("###\n###") == 2
    assert daily.part1("##\n##\n##") == 2
    # 3x3 planted: four 1x1 plus one side-2
    assert daily.part1("###\n###\n###") == 5


def test_parse_roundtrip_and_guards():
    assert daily.parse("#.\n.#") == ["#.", ".#"]
    assert daily.parse("\n\n#.\n.#\n\n") == ["#.", ".#"]
    with pytest.raises(ValueError):
        daily.parse("#-\n.#")
    with pytest.raises(ValueError):
        daily.parse("#..\n.#")
    with pytest.raises(ValueError):
        daily.parse("\n \n")


def test_random_grids_agree_with_brute_force():
    # deterministic pseudo-random grids, including dense and sparse extremes
    seed = 12345
    for trial, density in enumerate([0.0, 0.05, 0.3, 0.7, 1.0]):
        for _ in range(6):
            h = 3 + (trial % 4)
            w = 2 + ((trial * 3) % 5)
            rows = []
            for _r in range(h):
                row = []
                for _c in range(w):
                    seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
                    row.append("#" if (seed >> 8) % 100 < density * 100 else ".")
                rows.append("".join(row))
            grid = "\n".join(rows)
            assert daily.part1(grid) == brute_force(rows), grid


def test_part2_stated_examples():
    """Every Part Two worked example, with the total the statement states."""
    for text, expected in daily.SAMPLE_ANSWERS_P2.items():
        assert daily.part2(text) == expected, text


def test_part2_examples_match_edge_based_brute_force():
    for text in daily.SAMPLE_ANSWERS_P2:
        rows = daily.parse(text)
        assert daily.count_all_squares(rows) == brute_force_rot(rows), text


def test_part2_at_least_part1():
    # every axis-aligned square is also a square, so part 2 >= part 1
    for text in daily.SAMPLE_ANSWERS_P2:
        assert daily.part2(text) >= daily.part1(text), text


def test_part2_full_grid_closed_form():
    """An n x n planted grid holds sum_{t=1..n-1} t*(n-t)^2 squares.

    t = |dr| + |dc| of the side vector; t choices of (a, b) with a >= 1,
    b >= 0 sum to t, each fitting (n-t)^2 ways. For n=7 that is 91 axis-aligned
    plus 105 tilted = 196, exactly the statement's total.
    """
    for n in (1, 2, 3, 4, 5, 6, 7):
        grid = "\n".join("#" * n for _ in range(n))
        assert daily.part2(grid) == sum(t * (n - t) ** 2 for t in range(1, n)), n


def test_part2_tilted_squares_found():
    # a diamond: the four edge-midpoints of a square, nothing axis-aligned
    assert daily.part2("..#..\n.....\n#...#\n.....\n..#..") == 1
    assert daily.part1("..#..\n.....\n#...#\n.....\n..#..") == 0
    # the 1x1 corners of a 3x3 grid are axis-aligned; the inner diamond is tilted
    assert daily.part2("###\n#.#\n###") == 2


def test_part2_random_grids_agree_with_brute_force():
    seed = 67891
    for trial, density in enumerate([0.0, 0.1, 0.25, 0.5, 0.9, 1.0]):
        for _ in range(5):
            h = 2 + (trial % 5)
            w = 2 + ((trial * 7) % 5)
            rows = []
            for _r in range(h):
                row = []
                for _c in range(w):
                    seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
                    row.append("#" if (seed >> 9) % 100 < density * 100 else ".")
                rows.append("".join(row))
            assert daily.part2("\n".join(rows)) == brute_force_rot(rows), rows


def test_part1_and_part2_agree_when_no_tilted_squares_exist():
    # maps with no possible tilted square: the totals must match
    for text in (
        "#...#\n.....\n.....\n.....\n#...#",  # 1, the corners only
        "#.#\n...\n#.#",  # 1, side-2 with no midpoints planted
        "##\n##",  # 1, too small to tilt anything
    ):
        assert daily.part1(text) == daily.part2(text) == 1, text


def test_full_grid_tilted_squares_are_the_difference():
    # 5x5 planted: 30 axis-aligned, 50 allowing rotation -> 20 tilted
    grid = "#####\n#####\n#####\n#####\n#####"
    assert daily.part1(grid) == 30
    assert daily.part2(grid) == 50
    assert daily.part2(grid) - daily.part1(grid) == 20
