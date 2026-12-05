import pytest
import time

from daily import *

@pytest.fixture
def sample_data():
  return """
[9] [*9] [/2] [1->9] [oct] [bksp]
"""

@pytest.fixture
def parsed_data(sample_data):
  return parse(sample_data)

def test_parse(sample_data):
  buttons = parse(sample_data)

  assert len(buttons) == 6
  assert buttons[0] == [9]
  assert buttons[1] == ["*", 9]
  assert buttons[2] == ["/", 2]
  assert buttons[3] == ["->", 1, 9]
  assert buttons[4] == ["oct"]
  assert buttons[5] == ["bksp"]

def test_backspace():
  assert backspace(0) == 0
  assert backspace(1) == 0
  assert backspace(21) == 2
  assert backspace(321) == 32

def test_octal():
  assert octal(0) == 0
  assert octal(123) == 173
  assert octal(173) == 255

def test_replace_digit():
  assert replace_digit(0, 0, 0) == 0
  assert replace_digit(101, 1, 8) == 808
  assert replace_digit(0, 0, 8) == 8

def test_append_digit():
  assert append_digit(0, 0) == 0
  assert append_digit(0, 3) == 3
  assert append_digit(3, 3) == 33

def test_apply_op():
  assert apply_op(0, [9]) == 9
  assert apply_op(9, [9]) == 99
  assert apply_op(9, ["*", 9]) == 81
  assert apply_op(81, ["/", 2]) == 40
  assert apply_op(101, ["->", 1, 9]) == 909
  assert apply_op(173, ["oct"]) == 255
  assert apply_op(255, ["bksp"]) == 25

def test_apply_op_four_digit_limit():
  assert apply_op(999, [9]) == 9999
  assert apply_op(9999, [9]) == 9999

def test_part1(sample_data):
  assert part1(sample_data) == 4268

def test_part2(sample_data):
  assert part2(sample_data) == 35332647