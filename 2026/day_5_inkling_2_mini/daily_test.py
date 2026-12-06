from daily import SAMPLE_BUTTONS, parse, apply_button, part1, part2


def test_parse_extracts_buttons():
    assert parse("[oct] [*7] [4]") == ["[oct]", "[*7]", "[4]"]


def test_append_button():
    assert apply_button("[3]", 0) == 3
    assert apply_button("[3]", 3) == 33


def test_multiply_button():
    assert apply_button("[*11]", 0) == 0
    assert apply_button("[*11]", 123) == 1353


def test_divide_button():
    assert apply_button("[/7]", 118) == 16
    assert apply_button("[/7]", 16) == 2


def test_replace_button():
    assert apply_button("[1->9]", 101) == 909
    assert apply_button("[0->8]", 0) == 8


def test_oct_button():
    assert apply_button("[oct]", 123) == 173
    assert apply_button("[oct]", 173) == 255


def test_bksp_button():
    assert apply_button("[bksp]", 26) == 2
    assert apply_button("[bksp]", 2) == 0
    assert apply_button("[bksp]", 0) == 0


def test_statement_example_total():
    assert part1(list(SAMPLE_BUTTONS)) == 4268


def test_part2_statement_example_total():
    from daily import apply_capped, part2
    assert part2(list(SAMPLE_BUTTONS)) == 35332647


def test_part2_cap_rule_blocks_expansion():
    from daily import apply_capped
    # 8192 * 2 would exceed 4 digits: button does nothing
    assert apply_capped("[*2]", 8192) == 8192
    assert apply_capped("[*2]", 4096) == 8192
