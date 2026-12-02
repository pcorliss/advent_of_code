import pytest
from daily import *

@pytest.fixture
def sample_data():
  return """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

@pytest.fixture
def parsed_data(sample_data):
  return parse(sample_data)

def test_parse(sample_data):
  nums = parse(sample_data)

  assert nums[0] == 57
  assert nums[-1] == 76
  assert len(nums) == 21

def test_part1(sample_data):
  assert part1(sample_data) == 186276

def test_part2(sample_data):
  assert part2(sample_data) == 193050