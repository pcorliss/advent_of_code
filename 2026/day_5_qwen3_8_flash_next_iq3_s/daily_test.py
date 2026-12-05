"""Tests for 2026 Day 5: Rhythmic Factory.

The sample button set and its stated answer (4268) come straight from the
statement; the explicit reachable-set check catches misread button semantics
that a sum-only test would hide.
"""

import pytest

from daily import (
    SAMPLE,
    parse,
    part1,
    part2,
    press,
    press_capped,
    reachable,
    reachable_all,
)


def test_parse_sample_buttons():
    ops = parse(SAMPLE)
    assert len(ops) == 6
    assert ("append", "9") in ops
    assert ("mul", 9) in ops
    assert ("div", 2) in ops
    assert ("repl", "1", "9") in ops
    assert ("oct",) in ops
    assert ("bksp",) in ops


def test_append_button():
    assert press(("append", "3"), 0) == 3
    assert press(("append", "3"), 3) == 33
    assert press(("append", "9"), 12) == 129


def test_multiply_button():
    assert press(("mul", 11), 0) == 0
    assert press(("mul", 11), 123) == 1353


def test_divide_button_floors():
    assert press(("div", 7), 118) == 16
    assert press(("div", 7), 16) == 2
    assert press(("div", 2), 9) == 4


def test_replace_button():
    assert press(("repl", "1", "8"), 101) == 808
    assert press(("repl", "0", "8"), 0) == 8


def test_oct_button():
    assert press(("oct",), 123) == 173
    assert press(("oct",), 173) == 255


def test_backspace_button():
    assert press(("bksp",), 26) == 2
    assert press(("bksp",), 2) == 0
    assert press(("bksp",), 0) == 0


def test_divide_by_zero_is_a_guard_not_a_crash():
    with pytest.raises(ValueError):
        parse("[/0]")


def test_sample_reachable_set_matches_statement_exactly():
    # The statement enumerates every number reachable in at most 3 presses.
    expected = {
        0, 1, 2, 4, 5, 8, 9, 11, 13, 36, 40, 49, 81, 89, 99,
        119, 121, 143, 729, 819, 891, 999,
    }
    assert reachable(parse(SAMPLE), 3) == expected


def test_sample_part1_answer():
    assert part1(SAMPLE) == 4268


def test_zero_presses_only_reach_zero():
    assert reachable(parse(SAMPLE), 0) == {0}


# --- part two: the four-digit screen ---

def test_capped_press_allows_exactly_four_digits():
    # The statement's own example: 4096 -> 8192 is fine.
    assert press_capped(("mul", 2), 4096) == 8192


def test_capped_press_that_overflows_does_nothing():
    # ...but 8192 -> 16384 is refused outright, not truncated.
    assert press_capped(("mul", 2), 8192) == 8192


def test_capped_press_guards_every_button_kind():
    assert press_capped(("append", "9"), 9999) == 9999  # 99999 refused
    assert press_capped(("append", "9"), 999) == 9999   # 9999 allowed
    assert press_capped(("oct",), 9999) == 9999         # oct 9999 = 23507
    assert press_capped(("oct",), 511) == 777           # 3 digits, fine
    assert press_capped(("repl", "1", "11"), 11) == 1111  # exactly four
    assert press_capped(("repl", "1", "11"), 111) == 111  # would be six
    assert press_capped(("bksp",), 5) == 0              # shrinking never overflows


def test_part2_sample_answer():
    assert part2(SAMPLE) == 35332647


def test_part2_sample_reachable_set_is_closed_under_all_buttons():
    # A fixed point: pressing any button from any reached value stays inside the set.
    ops = parse(SAMPLE)
    reached = reachable_all(ops, 4)
    assert all(press_capped(op, v, 4) in reached for v in reached for op in ops)
    assert 0 in reached
