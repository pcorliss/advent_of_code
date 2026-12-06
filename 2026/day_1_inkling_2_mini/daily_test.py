import pytest

from daily import SAMPLE, parse, part1, part2


def test_parse_sample():
    assert parse("57\n57\n55\n") == [57, 57, 55]


def test_sample_part1_matches_statement():
    # Stated answer for the worked example in the statement: 186276.
    assert part1(SAMPLE) == 186276


def test_sample_part2_matches_statement():
    # Stated answer for the worked example in the statement: 193050.
    assert part2(SAMPLE) == 193050


def test_part1_raises_on_boundary_tie():
    # 3rd and 4th most common have equal counts: which three make the cut
    # is ambiguous, so this must raise rather than guess.
    ids = [1] * 10 + [2] * 8 + [3] * 7 + [4] * 7
    with pytest.raises(ValueError):
        part1(ids)


def test_part2_raises_on_boundary_tie():
    ids = [1] * 1 + [2] * 1 + [3] * 2 + [4] * 2
    with pytest.raises(ValueError):
        part2(ids)


def test_internal_ties_within_top_three_are_fine():
    # 1st and 2nd tied, but the 3rd and 4th differ: the set of three is
    # unique (and the product is well-defined).
    ids = [1] * 5 + [2] * 5 + [3] * 4 + [4] * 3
    assert part1(ids) == 1 * 2 * 3
