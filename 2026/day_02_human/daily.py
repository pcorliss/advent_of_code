import itertools
import sys

def parse(input_text):
  return list(input_text.strip())

CHARS = list("roygbv")
distance = {
  "r": {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
  "o": {"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
  "y": {"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
  "g": {"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
  "b": {"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
  "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
}

def travel(start_char, destination_char):
  return distance[start_char][destination_char]

def part1(input_text):
  acc = 0
  chars = parse(input_text)
  cur_pos = "r"
  for c in chars:
    acc += travel(cur_pos, c)
    cur_pos = c

  return acc

def part2(input_text):
  return 0

if __name__ == "__main__":
  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part1(file.read()))

  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part2(file.read()))