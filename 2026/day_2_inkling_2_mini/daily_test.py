import pytest

from daily import SAMPLE, parse, distance, part1, part2


def test_parse_strips_whitespace_and_newlines():
    assert parse("  obbv\n\nb\n") == "obbvb"


def test_distance_same_color_is_six():
    assert distance("r", 0) == 6


def test_distance_from_orange():
    # From orange (position 1): r -> 5, o -> 6
    assert distance("r", 1) == 5
    assert distance("o", 1) == 6


def test_part1_statement_example_obbvb():
    # Statement's worked example: obbvb -> 16
    assert part1("obbvb") == 16


def test_part1_statement_examples():
    assert part1("roygbv") == 11
    assert part1("vbgyor") == 30
    assert part1("vvvvvv") == 35


def test_part2_statement_example_rybryb():
    # Statement's worked example: rybryb -> rrbbyy, total 32
    assert part2("rybryb") == 32


def test_part2_statement_examples():
    assert part2("vrvbvg") == 33
    assert part2("groovyyoyo") == 55
    assert part2("roygbvroygbvroygbv") == 103


def test_part2_raises_on_tie():
    # Two distinct colors at equal distance from the current position: the
    # greedy choice is ambiguous, so it must raise rather than guess.
    import daily

    orig = daily.distance
    try:
        daily.distance = lambda ch, pos: 5
        with pytest.raises(ValueError):
            part2("rv")
    finally:
        daily.distance = orig
