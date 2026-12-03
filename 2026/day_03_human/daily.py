import itertools
import sys

def parse(input_text):
  grid = []
  sparse_grid = set()

  y = 0
  for line in input_text.strip().splitlines():
    x = 0
    grid_line = []
    for char in list(line.strip()):
      if char == "#":
        sparse_grid.add((x, y))
      grid_line.append(char == "#")
      x += 1

    grid.append(grid_line)
    y += 1

  return grid, sparse_grid

def square(point, dim, sparse_grid):
  x, y = point
  return ((x, y) in sparse_grid
          and (x + dim, y) in sparse_grid
          and (x, y + dim) in sparse_grid
          and (x + dim, y + dim) in sparse_grid)

def count_point_sqaure(point, sparse_grid, box_dim):
  x, y = point
  max_x, max_y = box_dim
  max_dim = min((max_x - x), (max_y - y))
  if max_dim < 1:
    return False

  acc = 0
  for dim in range(1, max_dim):
    if square(point, dim, sparse_grid):
      acc += 1

  return acc
  

def part1(input_text):
  grid, sparse_grid = parse(input_text)
  box_dim = (len(grid[0]), len(grid))

  acc = 0
  for point in sparse_grid:
    acc += count_point_sqaure(point, sparse_grid, box_dim)

  return acc

def part2(input_text):
  acc = 0
  return acc

if __name__ == "__main__":
  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part1(file.read()))

  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part2(file.read()))