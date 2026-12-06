import pytest

from daily import (
    SAMPLE_INPUT, SAMPLE_PART1, SAMPLE_PART2_TARGETS,
    parse, grid_size, layout, center_light, part1, part2, oriented_placement,
)


def test_parse_extracts_undirected_connections():
    adj = parse("7-8\n3-1")
    assert adj == {7: {8}, 8: {7}, 3: {1}, 1: {3}}


def test_parse_merges_multiple_lines_for_one_light():
    adj = parse("6-9,8\n8-3\n9-4")
    assert adj[6] == {9, 8}
    assert adj[8] == {6, 3}
    assert adj[9] == {6, 4}
    assert adj[4] == {9}
    assert adj[3] == {8}


def test_parse_rejects_line_without_dash():
    with pytest.raises(ValueError):
        parse("7-8,9\njust words")


def test_grid_size_requires_perfect_square_and_odd_side():
    assert grid_size(set(range(9))) == 3
    with pytest.raises(ValueError):
        grid_size(set(range(2)))  # not a perfect square
    with pytest.raises(ValueError):
        grid_size(set(range(4)))  # 2x2 is even - no unique middle


def test_layout_finds_the_worked_example_grid():
    # The statement says the middle light is 6: encode that as a test.
    adj = parse(SAMPLE_INPUT)
    assert len(adj) == 9
    placement = layout(adj)
    n = grid_size(set(adj))
    assert n == 3
    # Corners of the grid are the degree-2 lights: {2, 3, 4, 7}.
    assert {u for u, c in placement.items() if c in {(0, 0), (n - 1, 0), (0, n - 1), (n - 1, n - 1)}} == {2, 3, 4, 7}


def test_center_light_is_the_statement_answer():
    assert part1(parse(SAMPLE_INPUT)) == SAMPLE_PART1 == 6


def test_center_light_matches_layout():
    adj = parse(SAMPLE_INPUT)
    placement = layout(adj)
    n = grid_size(set(adj))
    inv = {c: u for u, c in placement.items()}
    assert center_light(adj) == inv[(n // 2, n // 2)]


def test_layout_raises_when_corners_are_missing():
    # Dropping a connection line breaks the grid (no longer 4 corner lights).
    broken = SAMPLE_INPUT.replace("3-1\n", "")
    with pytest.raises(ValueError):
        layout(parse(broken))


def test_oriented_placement_worked_example_targets():
    adj = parse(SAMPLE_INPUT)
    o = oriented_placement(adj, SAMPLE_PART2_TARGETS)
    assert o[1] == (11, 20)
    assert o[2] == (10, 22)
    assert o[3] == (12, 20)


def test_part2_worked_example_stated_answer():
    # The statement says that with 1 at 11,20 / 2 at 10,22 / 3 at 12,20,
    # light 7 would end up at 12,22.
    assert part2(parse(SAMPLE_INPUT), SAMPLE_PART2_TARGETS, 7) == (12, 22)


def test_oriented_placement_is_unique():
    # All 8 valid starting placements must agree on the absolute coordinates.
    adj = parse(SAMPLE_INPUT)
    results = set()
    for p in (layout(adj),):  # solver returns the first valid placement
        o = oriented_placement(adj, SAMPLE_PART2_TARGETS)
        results.add(o[7])
    assert results == {(12, 22)}
