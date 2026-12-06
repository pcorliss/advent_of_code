import itertools
import sys
import math

def parse(input_text):
  connections = {}
  for line in input_text.splitlines():
    line = line.strip()
    if not line:
      continue
    a, connects = line.split('-')
    a = int(a)
    b = set([int(c) for c in connects.split(',')])
    if a in connections:
      connections[a] = connections[a].union(b)
    else:
      connections[a] = b
    for c in b:
      if c in connections:
        connections[c].add(a)
      else:
        connections[c] = {a}

  return connections

distance_cache = {}

def distance(a, b, connections):
  # BFS search
  if a == b:
    return 0
  if (a, b) in distance_cache:
    return distance_cache[(a, b)]

  visited = set([a])
  queue = [(a, 0)]
  while len(queue) > 0:
    light, dist = queue.pop(0)
    if light == b:
      distance_cache[(a, b)] = dist
      distance_cache[(b, a)] = dist
      return dist
    for c in connections[light]:
      if c not in visited:
        visited.add(c)
        queue.append((c, dist + 1))

  return -1

def corners(connections):
  corners = set()
  for light, conns in connections.items():
    if len(conns) == 2:
      corners.add(light)
  return corners

# Find the light with the same distance to all four corners
# Exclude corner (connection length 2) and edge pieces (connection length 3)
def find_center(connections):
  corns = list(corners(connections))
  for light, conns in connections.items():
    if len(conns) < 4:
      continue
    dist = distance(light, corns[0], connections)
    count = 1
    for corn in corns[1:]:
      dist2 = distance(light, corn, connections)
      if dist2 != dist:
        break
      else:
        count += 1
    if count == 4:
      print(f"Found Light {light} with distance {dist}")
      return light
    


def part1(input_text):
  connections = parse(input_text)
  return find_center(connections)

def print_grid(grid, points):
  min_x = sys.maxsize
  min_y = sys.maxsize
  max_x = -min_x
  max_y = -min_y
  for point in grid.keys():
    x, y = point
    min_x = min(x, min_x)
    min_y = min(y, min_y)
    max_x = max(x, max_x)
    max_y = max(y, max_y)

  for y in range(min_y, max_y + 1):
    for x in range(min_x, max_x + 1):
      if (x, y) in points and (x, y) not in grid:
        print('p', end='')
      if (x, y) in grid:
        print(grid[(x, y)], end='')
      else:
        print('.', end='')
    print()


def triangulate(light, points, connections):
  grid = {}

  dist_points = []
  for p in points:
    dist_points.append((distance(light, p[0], connections), p[1]))

  for p in dist_points:
    dist, point = p
    p_x, p_y = point

    for dx in range(-dist, dist + 1):
      rem = dist - abs(dx)
      dy_values = {rem, -rem} if rem else {0}
      for dy in dy_values:
          x = p_x + dx
          y = p_y + dy
          if (x, y) in grid:
            grid[(x, y)] += 1 
            # if grid[(x, y)] >= 3:
            #   return (x, y)
          else:
            grid[(x, y)] = 1

  # print(f"Grid: {grid}")
  # grid[a[1]] = 'a'
  # grid[b[1]] = 'b'
  # grid[c[1]] = 'c'
  print_grid(grid, points)

  candidate_points = set()

  max_value = max(grid.values())
  for x, y in grid.keys():
    if grid[(x, y)] == max_value:
      candidate_points.add((x,y))

  return candidate_points

def make_a_box(upper_left, corners, size):
  x_dist = {}
  y_dist = {}
  all_points = set()
  for _, points in corners:
    all_points = all_points.union(points)
    for p in points:
      x, y = p
      if x in x_dist:
        x_dist[x] += 1
      else:
        x_dist[x] = 1

      if y in y_dist:
        y_dist[y] += 1
      else:
        y_dist[y] = 1

  print(f"XDist: {x_dist} {max(x_dist.values())}")
  print(f"YDist: {y_dist} {max(y_dist.values())}")

  ul_points = None
  for corn, points in corners:
    if corn == upper_left:
      ul_points = points

  print(f"UL Points {ul_points}")
  print(f"All Points {all_points}")
  print(f"Size: {size}")
  for x, y in ul_points:
    box_x = x + size - 1
    box_y = y + size - 1

    if (
      (x, box_y) in all_points
      and (box_x, box_y) in all_points
      and (box_x, y) in all_points
      ):
      print(f"Found candidate: {(x,y)} {(box_x, box_y)}")
      return (upper_left, (x, y))

  return -1

def part2(input_text, light, a, b, c):
  connections = parse(input_text)
  corns = corners(connections)
  # center = find_center(connections)

  # print(f"Center Distance: {distance(center, light, connections)}")
  # for corn in corns:
  #   print(f"Corner Distance: {distance(light, corn, connections)}")

  # print(f"A (1) {a[1]} Dist: {distance(light, a[0], connections)}")
  # print(f"B (2) {b[1]} Dist: {distance(light, b[0], connections)}")
  # print(f"C (3) {c[1]} Dist: {distance(light, c[0], connections)}")

  corn_map = []
  upper_left_corn = None
  dist = sys.maxsize
  for corn in corns:
    candidates = triangulate(corn, [a,b,c], connections)
    x, y = list(candidates)[0]
    if x + y < dist:
      dist = x+y
      upper_left_corn = corn
    corn_map.append((corn, candidates))
    print(f" Corner: {corn} Num Candidates: {len(candidates)} Candidates: {candidates}")

  size = int(math.sqrt(len(connections)))
  corner_coord = make_a_box(upper_left_corn, corn_map, size)
  print(f"Found Corner: {corner_coord}")
    # with this I at least know a general orientation/quadrant for each corner
    # and their relationship with each other.
    # with some math I think I could exclude candidate values that were too close to one another
    # I do know it's a square though, so I could gen squares I think.
    # would things be better if I had a fourth point?

  # print()
  # print("Center")
  # triangulate(find_center(connections), [a,b,c,(2026, (38,52))], connections)
  # candidates = triangulate(find_center(connections), [a,b,c], connections)
  # print(f"Candidates: {candidates}")
  # print()

  return triangulate(light, [a, b, c, corner_coord], connections) 
  return -1

if __name__ == "__main__":
  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part1(file.read()))

  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:

    # The light with ID 1 goes at coordinates 47,30.
    # The light with ID 2 goes at coordinates 29,59.
    # The light with ID 3 goes at coordinates 56,35.
    # Find coords of Light 2026

    print(part2(file.read(), 2026, (1, (47,30)), (2, (29,59)), (3, (56,35))))
    # print(part2(file.read(), 1676, (1, (47,30)), (2, (29,59)), (3, (56,35))))