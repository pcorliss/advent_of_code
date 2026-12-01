import pytest
from daily import SAMPLE, bottom_ids, parse, part1, part2, top_ids


def test_parse_reads_every_id():
    assert parse(SAMPLE) == [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76,
                             43, 78, 57, 45, 57, 76, 43, 43, 76]


def test_parse_handles_blank_lines_and_trailing_newline():
    assert parse("1\n\n2\n\n") == [1, 2]
    assert parse("") == []


def test_top_ids_picks_the_three_most_frequent():
    assert sorted(top_ids(parse(SAMPLE))) == [43, 57, 76]


def test_top_ids_sorts_by_count_not_by_value():
    # 9 appears 3 times, 100 and 2 appear once each -> 9 is first.
    assert top_ids([9, 9, 9, 100, 2], n=1) == [9]


def test_top_ids_allows_ties_inside_the_top_n():
    # 1 and 2 both appear twice, 3 once: the top 2 set is still well defined.
    assert sorted(top_ids([1, 1, 2, 2, 3], n=2)) == [1, 2]


def test_top_ids_rejects_a_tie_at_the_cut_line():
    with pytest.raises(ValueError, match="ambiguous at rank 2"):
        top_ids([9, 9, 9, 100, 2], n=2)

    with pytest.raises(ValueError, match="ambiguous at rank 3"):
        part1("1 1 2 2 3 4")


def test_part1_sample():
    assert part1(SAMPLE) == 186276


def test_part1_multiline_whitespace_tolerant():
    # counts: 1->3, 2->3, 3->3, 4->1; three clear winners.
    assert part1("  1 2\n3 4 1 2 1 2 3 3 ") == 6


def test_part1_needs_three_distinct_ids():
    with pytest.raises(ValueError):
        part1("7\n7\n7\n")

    with pytest.raises(ValueError):
        part1("7\n7\n8\n")


def test_bottom_ids_picks_the_three_least_frequent():
    assert sorted(bottom_ids(parse(SAMPLE))) == [45, 55, 78]


def test_part2_sample():
    assert part2(SAMPLE) == 193050


def test_part2_needs_three_distinct_ids():
    with pytest.raises(ValueError):
        part2("7\n7\n7\n")


def test_part2_rejects_a_tie_at_the_cut_line():
    # counts: 1->1, 2->1, 3->2, 4->2: third-least-common could be 3 or 4.
    with pytest.raises(ValueError, match="ambiguous at rank 3"):
        part2("1 2 3 3 4 4")


def test_part2_ties_inside_the_bottom_three_are_allowed():
    # counts: 1->1, 2->1, 3->2, 4->3 -> bottom three set is well defined.
    assert part2("1 2 3 3 4 4 4") == 1 * 2 * 3


def test_exactly_n_distinct_ids_needs_no_cut_line_check():
    # Every ID is selected, so there is no boundary to be ambiguous about.
    assert part2("1 1 2 2 3") == 6
    assert top_ids([1, 1, 2, 2, 3], n=3) == [1, 2, 3]


def test_part1_and_part2_use_disjoint_ends_of_a_uniform_list():
    # 500 distinct IDs like my real input: counts 1,2,6,7 are outliers, the
    # rest sit at 3-5, so neither end of the ranking is tied at the cut line.
    ids = [1] * 7 + [2] * 6 + [3] * 6 + [4] * 5 + [5] * 2 + [6]
    assert part1(" ".join(map(str, ids))) == 1 * 2 * 3
    assert part2(" ".join(map(str, ids))) == 6 * 5 * 4
