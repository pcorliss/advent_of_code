import pytest
import time

from daily import *

@pytest.fixture
def sample_data():
  return """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

@pytest.fixture
def parsed_data(sample_data):
  return parse(sample_data)

def test_parse(sample_data):
  connections = parse(sample_data)
  print(f"Connections: {connections}")
  assert len(connections) == 9
  assert connections[6] == set([1,5,8,9])

# def test_build_grid(parsed_data):
#   grid = build_grid(parsed_data)
#   assert len(grid) == 3
#   assert len(grid[0]) == 3
#   assert grid[1][1] == 6

def test_distance(parsed_data):
  assert distance(3, 4, parsed_data) == 2
  assert distance(3, 1, parsed_data) == 1
  assert distance(3, 2, parsed_data) == 4

def test_corners(parsed_data):
  assert corners(parsed_data) == set([4,2,3,7])

def test_find_center(parsed_data):
  assert find_center(parsed_data) == 6

def test_part1(sample_data):
  assert part1(sample_data) == 6

# def test_part2(sample_data):
#   # In the above example, if you were to instead place
#   # the light with ID 1 at 11,20,
#   # place the light with ID 2 at 10,22,
#   # and place the light with ID 3 at 12,20,
#   # then the light with ID 7 would end up at coordinates 12,22.
#   assert part2(sample_data, 7, (1,(11,20)),(2,(10,22)),(3,(12,20))) == (12,22)