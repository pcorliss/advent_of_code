import daily


def test_step_forward_only():
    # from a red waypoint, 'o' is one step ahead, 'r' is a whole lap
    assert daily.step(0, "o") == 1
    assert daily.step(0, "r") == 6
    # same colour is always a full period, never 0
    assert daily.step(5, "v") == 6


def test_stated_examples():
    for program, expected in daily.SAMPLE_ANSWERS.items():
        assert daily.part1(program) == expected, program


def test_sample_constant():
    assert daily.SAMPLE == "obbvb"
    assert daily.part1(daily.SAMPLE) == 16


def test_example_positions():
    # the diagram's marked positions: 0 -> 1 -> 4 -> 10 -> 11 -> 16
    pos, seen = 0, [0]
    for c in "obbvb":
        pos += daily.step(pos, c)
        seen.append(pos)
    assert seen == [0, 1, 4, 10, 11, 16]


def test_parse_strips_newlines():
    assert daily.parse("ob\nbvb\n") == "obbvb"


def test_parse_rejects_empty():
    try:
        daily.parse("\n\n")
    except ValueError:
        return
    raise AssertionError("expected ValueError")


def test_part2_stated_examples():
    for program, expected in daily.SAMPLE_ANSWERS_P2.items():
        assert daily.part2(program) == expected, program


def test_part2_rearrangement_matches_stated_order():
    order, total = daily.rearrange("rybryb")
    assert order == "rrbbyy"
    assert total == 32
    order, _ = daily.rearrange("vrvbvg")
    assert order == "rvvvbg"


def test_part2_is_a_permutation_and_never_worse_than_part1():
    import random

    random.seed(1)
    for _ in range(200):
        prog = "".join(
            random.choice("roygbv") for _ in range(random.randint(1, 60))
        )
        order, total = daily.rearrange(prog)
        assert sorted(order) == sorted(prog)  # same multiset of instructions
        # each emitted move really is 1..6 and sums to total
        pos = 0
        for c in order:
            pos += daily.step(pos, c)
        assert pos == total
        assert total >= daily.part1(prog)  # greedy is never worse than as-written


def test_part2_single_color_same_as_part1():
    # only v's available: 5 then five 6's, exactly what part 1 computed
    assert daily.part2("vvvvvv") == daily.part1("vvvvvv") == 35


def test_unknown_color_raises():
    try:
        daily.part1("obx")
    except ValueError:
        return
    raise AssertionError("expected ValueError")
