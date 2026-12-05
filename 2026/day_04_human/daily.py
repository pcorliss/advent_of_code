import itertools
import sys

def parse(input_text):
  return input_text.strip().splitlines()

# Ideas for part 2:
# Could we reduce the space by calculating minimum sizes?
# Chunk it up and check for collisions?
# For each valid size we could check the veritcal slices to see if all the chars match
# And if they don't we drop it.
# Once we find one that works, we don't even have to produce the chars, we just return the length
# We'll still trim it

def valid_chunking(s, n):
  chunks = [s[i:i + n] for i in range(0, len(s), n)]
  # print(f"  Chunks: {chunks}")
  for chunk_idx in range(0, len(chunks[0])):
    # This could be more efficient if we short-circuited
    char_set = set(chunk[chunk_idx] for chunk in chunks if len(chunk) > chunk_idx and chunk[chunk_idx] != '?')
    # print(f"    char_set: {char_set}")
    if len(char_set) > 1:
      return False

  return True

def fast_solver(s):
  trimmed = s.strip('?')

  if len(trimmed) <= 1:
    return 1

  # print("fast_solver:", s)
  for n in range(1, len(trimmed)):
    if valid_chunking(trimmed, n):
      return n

  return len(trimmed)

def part1(input_text):
  barcodes = parse(input_text)
  return sum(fast_solver(barcode) for barcode in barcodes)

def part2(input_text):
  barcode = ''.join(parse(input_text))
  return fast_solver(barcode)


if __name__ == "__main__":
  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part1(file.read()))

  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part2(file.read()))