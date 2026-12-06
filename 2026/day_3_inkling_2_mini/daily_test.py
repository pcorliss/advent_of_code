from daily import SAMPLE, parse, part1, part2


def test_parse_keeps_lines_only():
    assert parse("#.#\n\n...\n") == ["#.#", "..."]


def test_one_square_examples():
    maps = [
        "#...#\n.....\n.....\n.....\n#...#",
        ".#..#\n.....\n.....\n.#..#\n.....",
        ".....\n.....\n.##..\n.##..\n.....",
        "#.###\n.##.#\n##.##\n.#.#.\n.##.#",
    ]
    for m in maps:
        assert part1(parse(m)) == 1, m


def test_two_square_examples():
    maps = [
        "#..#\n.##.\n.##.\n#..#",
        "#...#\n.....\n..#.#\n.....\n#.#.#",
        "#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#",
        ".##..\n.##.#\n.....\n#.##.\n..##.",
    ]
    for m in maps:
        assert part1(parse(m)) == 2, m


def test_five_square_example():
    assert part1(parse(SAMPLE)) == 5


def test_thirty_square_example():
    big = "\n".join(["#####"] * 5)
    assert part1(parse(big)) == 30


def test_part2_one_square_examples_including_rotations():
    maps = [
        "#...#\n.....\n.....\n.....\n#...#",
        ".#...\n....#\n.....\n#....\n...#.",
        "..#..\n.....\n#...#\n.....\n..#..",
        "....#..\n.......\n#......\n.......\n......#\n.......\n..#....",
    ]
    for m in maps:
        assert part2(parse(m)) == 1, m


def test_part2_six_square_examples():
    maps = [
        "#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#",
        "..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..",
    ]
    for m in maps:
        assert part2(parse(m)) == 6, m


def test_part2_five_square_example():
    m = "#.###\n.##.#\n##.##\n.#.#.\n.##.#"
    assert part2(parse(m)) == 5


def test_part2_196_square_example():
    big = "\n".join(["#######"] * 7)
    assert part2(parse(big)) == 196
