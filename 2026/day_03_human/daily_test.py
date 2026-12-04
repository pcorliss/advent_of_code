import pytest
from daily import *

@pytest.fixture
def sample_data():
  return """
#.###
.##.#
##.##
.#.#.
.##.#
"""

@pytest.fixture
def sample_data_2():
  return """
#.#.#
.....
#.#.#
.....
#.#.#
"""

@pytest.fixture
def sample_data_3():
  return """
#####
#####
#####
#####
#####
"""

# These maps each contain 6 squares (four small squares, a medium square, and a large square):

@pytest.fixture
def sample_data_4():
  return """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
"""

@pytest.fixture
def sample_data_5():
  return """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""

# This map contains 5 squares:
@pytest.fixture
def sample_data_6():
  return """
#.###
.##.#
##.##
.#.#.
.##.#
"""

# This map contains 196 squares:
@pytest.fixture
def sample_data_7():
  return """
#######
#######
#######
#######
#######
#######
#######
"""


@pytest.fixture
def parsed_data(sample_data):
  return parse(sample_data)

def test_parse(sample_data):
  grid, sparse_grid = parse(sample_data)

  assert grid[0][0] == True
  assert grid[4][0] == False
  assert grid[4][4] == True
  assert len(grid) == 5
  assert len(grid[0]) == 5

  assert (0, 0) in sparse_grid
  assert (0, 4) not in sparse_grid
  assert (4, 4) in sparse_grid


def test_part1(sample_data, sample_data_2, sample_data_3):
  assert part1(sample_data) == 1
  assert part1(sample_data_2) == 5
  assert part1(sample_data_3) == 30

def test_part2(sample_data_4, sample_data_5, sample_data_6, sample_data_7):
  assert part2(sample_data_4) == 6
  assert part2(sample_data_5) == 6
  assert part2(sample_data_6) == 5
  assert part2(sample_data_7) == 196