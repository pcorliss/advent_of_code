import pytest
from daily import *

@pytest.fixture
def sample_data():
  return "roygbv"

@pytest.fixture
def sample_data_2():
  return "vbgyor"

@pytest.fixture
def sample_data_3():
  return "vvvvvv"

@pytest.fixture
def parsed_data(sample_data):
  return parse(sample_data)

def test_parse(sample_data):
  chars = parse(sample_data)

  assert chars[0] == "r"
  assert chars[-1] == "v"
  assert len(chars) == 6

def test_part1(sample_data, sample_data_2, sample_data_3):
  assert part1(sample_data) == 11
  assert part1(sample_data_2) == 30
  assert part1(sample_data_3) == 35

# def test_part2(sample_data):
#   assert part2(sample_data) == 193050