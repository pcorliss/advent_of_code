import itertools
import sys

def parse(input_text):
  nums = []

  for line in input_text.strip().split('\n'):
    nums.append(int(line))

  return nums

def num_hash(nums):
  num_hash = {}
  for n in nums:
    if n in num_hash:
      num_hash[n] += 1
    else:
      num_hash[n] = 1

  return num_hash

def part1(input_text):
  nums = parse(input_text)
  n_hash = num_hash(nums)

  sorted_vals = sorted(n_hash.values(), reverse=True)
  top_3_vals = sorted_vals[:3]

  acc = 1
  for k, v in n_hash.items():
    if v in top_3_vals:
      acc *= k

  return acc

def part2(input_text):
  nums = parse(input_text)
  n_hash = num_hash(nums)

  sorted_vals = sorted(n_hash.values())
  bot_3_vals = sorted_vals[:3]

  acc = 1
  for k, v in n_hash.items():
    if v in bot_3_vals:
      acc *= k

  return acc

if __name__ == "__main__":
  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part1(file.read()))

  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part2(file.read()))