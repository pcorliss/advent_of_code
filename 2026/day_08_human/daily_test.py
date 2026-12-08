import pytest
from daily import *

@pytest.fixture
def sample_data():
  return """
Seed: abcde
Password start: 60
Password length: 8
"""

@pytest.fixture
def parsed_data(sample_data):
  return parse(sample_data)

def test_parse(sample_data):
  seed, start, length = parse(sample_data)

  assert seed == "abcde"
  assert start == 60
  assert length == 8

def test_generate_password(parsed_data):
  password = generate_password(*parsed_data)
  assert password == "dceacbed"

def test_part1(sample_data):
  assert part1(sample_data) == "dceacbed"

# def test_part2():