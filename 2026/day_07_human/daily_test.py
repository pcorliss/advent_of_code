import pytest
import time

from daily import *

@pytest.fixture
def sample_data():
  return """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

@pytest.fixture
def sample_data_2():
  return """
A is at 0,0
B is +1,+1 from C
B is +2,+2 from D
C is +3,+7 from E
F is between G and H
"""

@pytest.fixture
def parsed_data(sample_data):
  return parse(sample_data)

def test_parse(sample_data):
  items = parse(sample_data)
  assert len(items) == 8
  assert items['A'] == ('pos', 10606, 13707)
  assert items['B'] == ('from', 'A', 17, -161)
  assert items['SHOVEL'] == ('between', 'F', 'C')

def test_parse_2_handles_dupes(sample_data_2):
  items = parse_2(sample_data_2)
  assert items['B'] == [('from', 'C', 1, 1), ('from', 'D', 2, 2)]

def test_find_position(parsed_data):
  assert find_position('A', parsed_data) == (10606, 13707)
  assert find_position('B', parsed_data) == (10623, 13546)
  assert find_position('SHOVEL', parsed_data) == (10185,13797)

def test_part1(sample_data):
  assert part1(sample_data) == (10185,13797)

# def test_part2(sample_data):
#   assert part2(sample_data) == 0