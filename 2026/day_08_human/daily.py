import itertools
import sys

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



def part1(input_text):
  parsed = parse(input_text)
  password = generate_password(*parsed)
  return password

def part2(input_text):
  acc = 0
  return acc

if __name__ == "__main__":
  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part1(file.read()))

  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part2(file.read()))