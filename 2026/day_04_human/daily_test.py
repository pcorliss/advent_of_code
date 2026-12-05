import pytest
import time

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
def sameple_data_2():
  return """
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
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

def test_part1(sample_data):
  assert part1(sample_data) == 16

def test_fast_solver():
  assert fast_solver("rgbrgbrgbr") == 3
  assert fast_solver("?rv") == 2
  assert fast_solver("o??v???y") == 5
  assert fast_solver("??bg?v??") == 4
  assert fast_solver("??b?????") == 1
  assert fast_solver("???") == 1
  assert fast_solver("?yy") == 1

@pytest.mark.timeout(2)
def test_part2(sameple_data_2):
  assert part2(sameple_data_2) == 16