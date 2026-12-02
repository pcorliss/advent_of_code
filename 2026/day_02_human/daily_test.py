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

def test_part2():
  assert part2("rybryb") == 32
  assert part2("vrvbvg") == 33
  assert part2("groovyyoyo") == 55
  assert part2("roygbvroygbvroygbv") == 103