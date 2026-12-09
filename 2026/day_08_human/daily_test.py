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

def test_fash_char(parsed_data):
  seed, start, _ = parsed_data
  assert fast_char(seed, start - 1 + 0) == "d"
  assert fast_char(seed, start - 1 + 1) == "c"
  assert fast_char(seed, start - 1 + 2) == "e"

  jump = 100000000000000
  assert fast_char(seed, start + jump - 1 + 0) == "e"
  assert fast_char(seed, start + jump - 1 + 1) == "d"
  assert fast_char(seed, start + jump - 1 + 2) == "e"

def test_fast_gen_pass(parsed_data):
  seed, start, length = parsed_data
  password = fast_gen_pass(seed, start, length)
  assert password == "dceacbed"

  jump = 100000000000000
  password = fast_gen_pass(seed, start + jump, length)
  assert password == "edebcaac"

@pytest.mark.timeout(2)
def test_part2(sample_data):
  assert part2(sample_data) == "edebcaac"