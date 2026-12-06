from daily import SAMPLE, parse, part1, part2, shortest_instructions


def test_parse_skips_blank_lines():
    assert parse("rgbrgbrgbr\n\n?rv\n") == ["rgbrgbrgbr", "?rv"]


def test_statement_example_barcodes():
    expected = [3, 2, 5, 4, 1, 1]
    assert [shortest_instructions(b) for b in SAMPLE] == expected


def test_statement_example_total():
    assert part1(list(SAMPLE)) == 16


def test_barcode_with_all_unknowns():
    assert shortest_instructions("?????") == 1


def test_barcode_with_known_colors():
    assert shortest_instructions("g?g") == 1


def test_part2_statement_example():
    document = ["rro??", "?g", "?g???", "??r?????", "??g?", "??", "yy?v?o",
                "???v", "b?g??", "?y??v?or", "????r?o", "??", "?????", "?r??v?r"]
    assert part2(document) == 16
