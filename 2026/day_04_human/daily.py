import itertools
import sys

def parse(input_text):
  return input_text.strip().splitlines()

def repeated_chars(s):
  if len(s) <= 1:
    return 1

  # print(f"repeated_chars: {s}")
  for n in range(1, len(s)):
    chunks = [s[i:i + n] for i in range(0, len(s), n)]
    # print(f"  n={n}, chunks={chunks}")
    if all(chunks[0].startswith(chunk) for chunk in chunks):
      # print(f"  Found repeated pattern of length {n}: {chunks[0]}")
      return n

  # print(f"  No repeated pattern found, returning length of string: {len(s)}")
  return len(s)

def recurse(s, potential_chars):
  if '?' in s:
    # Replace each '?' with each potential character and recursively call
    min_len = len(s)
    for char in potential_chars:
      new_s = s.replace('?', char, 1)
      min_len = min(min_len, recurse(new_s, potential_chars))
    return min_len

  return repeated_chars(s)

def min_string(s):
  trimmed = s.strip('?')
  chars = set(c for c in trimmed if c != '?')
  return recurse(trimmed, chars)

def part1(input_text):
  barcodes = parse(input_text)
  return sum(min_string(barcode) for barcode in barcodes)

def part2(input_text):
  return 0

if __name__ == "__main__":
  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part1(file.read()))

  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part2(file.read()))