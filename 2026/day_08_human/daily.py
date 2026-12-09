import itertools
import sys
import math

def parse(input_text):
  seed_inp, start_inp, length_inp = input_text.strip().splitlines()
  _, seed = seed_inp.split(': ')
  _, start = start_inp.split(': ')
  _, length = length_inp.split(': ')
  return seed, int(start), int(length)

def generate_password(seed, start, length):
  s = seed
  i = 0
  while len(s) < start + length:
    to_append = s[i:i+i+1][::-1]
    # print(f"s[{i}:{i+i+1}][::-1] Append: {to_append}")
    s += to_append
    i += 1
    # print(f"{s} {i}")

  return s[start-1:start-1+length]


def fast_char(seed, idx):
  # Shamelessly stolen from this helpful reddit pose
  # https://www.reddit.com/r/adventofcode/comments/1yfzghu/2026_day_8_word_pass/
  # SL = seed length
  # a password letter is at index i of the long string
  # at step n, the string was extended by a group of letters
  # the password letter was at position k in this group
  # it was copied over from earlier index j
  # n = (1 + isqrt(8(i - SL) + 1)) // 2
  # k = i - SL - n(n - 1)/2
  # J= 2n - 2 - k
  sl = len(seed)
  i = idx
  while i >= sl:
    n = (1 + math.isqrt(8 * (i - sl) + 1)) // 2
    k = i - sl - n * (n - 1) // 2
    j = 2 * n - 2 - k
    # print(f"SL: {sl} i: {i} N: {n} K: {k} J: {j}")
    i = j

  return seed[i]

def fast_gen_pass(seed, start, length):
  acc = ""
  for i in range(start, start + length):
    char = fast_char(seed, i - 1)
    # print(f"i: {i} char: {char}")
    acc += char

  return acc

def part1(input_text):
  parsed = parse(input_text)
  password = generate_password(*parsed)
  return password

def part2(input_text):
  seed, start, length = parse(input_text)
  start += 100000000000000
  password = fast_gen_pass(seed, start, length)
  return password

if __name__ == "__main__":
  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part1(file.read()))

  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part2(file.read()))