import random

import pytest

from daily import SAMPLE, SAMPLE2, join, min_instructions, parse, part1, part2, solve_line


def test_statement_examples_each_have_their_stated_cost():
    assert solve_line("rgbrgbrgbr") == 3
    assert solve_line("?rv") == 2
    assert solve_line("o??v???y") == 5
    assert solve_line("??bg?v??") == 4
    assert solve_line("??b?????") == 1
    assert solve_line("???") == 1


def test_statement_sample_totals_sixteen():
    assert part1(parse(SAMPLE)) == 16


def test_all_unknown_still_needs_one_instruction():
    # "any instructions" -- the minimum is one, never zero.
    assert solve_line("?") == 1
    assert solve_line("??????") == 1


def test_fully_periodic_barcode_finds_its_period():
    assert solve_line("royroyroy") == 3
    assert solve_line("rrrrrr") == 1


def test_wildcard_does_not_hide_a_conflict_inside_a_residue_class():
    # pos 2 = b and pos 5 = v are both 2 mod 3, so k=3 is impossible.
    assert solve_line("??bg?v??") == 4


def test_a_barcode_with_no_repeat_always_falls_back_to_its_own_length():
    assert solve_line("roygbv") == 6


def test_empty_input_costs_nothing():
    assert part1(parse("")) == 0


def test_part2_example_needs_sixteen():
    joined = join(parse(SAMPLE2))
    assert joined == (
        "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
    )
    assert len(joined) == 70
    assert part2(SAMPLE2) == 16


def test_part2_join_eats_every_newline():
    assert join(parse("ab\ncd\n")) == "abcd"


@pytest.mark.parametrize("seed", range(40))
def test_fast_scan_agrees_with_the_direct_residue_scan(seed):
    """The two implementations must agree, not just look plausible."""
    rng = random.Random(seed)
    alphabet = "roygbv?????"  # '?' is deliberately over-represented
    for _ in range(5):
        barcode = "".join(rng.choice(alphabet) for _ in range(rng.randint(1, 40)))
        assert min_instructions(barcode) == solve_line(barcode), barcode


def test_single_known_color_needs_one_instruction():
    assert min_instructions("?r???r???") == 1
    assert min_instructions("??????") == 1
    assert min_instructions("r") == 1
