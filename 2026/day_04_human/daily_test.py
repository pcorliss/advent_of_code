import pytest
from daily import *

@pytest.fixture
def sample_data():
  return """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

@pytest.fixture
def parsed_data(sample_data):
  return parse(sample_data)

def test_parse(sample_data):
  barcodes = parse(sample_data)

  assert len(barcodes) == 6
  assert barcodes[0] == "rgbrgbrgbr"
  assert barcodes[1] == "?rv"
  assert barcodes[5] == "???"

def test_repeated_chars():
  assert repeated_chars("rgbrgbrgbr") == 3
  assert repeated_chars("rv") == 2
  assert repeated_chars("ooyvoooy") == 5
  assert repeated_chars("bgrv") == 4
  assert repeated_chars("b") == 1
  assert repeated_chars("") == 1
  assert repeated_chars("yy") == 1

def test_min_string():
  assert min_string("rgbrgbrgbr") == 3
  assert min_string("?rv") == 2
  assert min_string("o??v???y") == 5
  assert min_string("??bg?v??") == 4
  assert min_string("??b?????") == 1
  assert min_string("???") == 1
  assert min_string("?yy") == 1

def test_part1(sample_data):
  assert part1(sample_data) == 16

def test_part2(sample_data):
  assert part2(sample_data) == 0