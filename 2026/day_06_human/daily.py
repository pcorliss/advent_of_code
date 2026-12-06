import itertools
import sys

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

def part2(input_text):
  return 0

if __name__ == "__main__":
  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part1(file.read()))

  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part2(file.read()))