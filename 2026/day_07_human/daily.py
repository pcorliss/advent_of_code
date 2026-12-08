from z3 import *

def parse(input_text):
  connections = {}
  for line in input_text.strip().splitlines():
    target, instructions = line.split(' is ')
    if instructions.startswith('at '):
      a, b = instructions[3:].split(',')
      connections[target] = ('pos', *map(int, (a, b)))
    elif instructions.startswith('between '):
      instructions = instructions[8:]
      connections[target] = ('between', *instructions.split(' and '))
    elif ' from ' in instructions:
      pos, ancestor = instructions.split(' from ')
      a, b = pos.split(',')
      connections[target] = ('from', ancestor, *map(int, (a, b)))
    else:
      raise Exception(f"Unknown instruction: {instructions}")

  return connections

def parse_2(input_text):
  connections = {}

  for line in input_text.strip().splitlines():
    target, instructions = line.split(' is ')
    if target not in connections:
      connections[target] = []

    if instructions.startswith('at '):
      a, b = instructions[3:].split(',')
      connections[target].append(('pos', *map(int, (a, b))))
    elif instructions.startswith('between '):
      instructions = instructions[8:]
      relations = instructions.split(' and ')
      connections[target].append(('between', *relations))
    elif ' from ' in instructions:
      pos, ancestor = instructions.split(' from ')
      a, b = pos.split(',')
      a, b = map(int, (a, b))
      connections[target].append(('from', ancestor, a, b))
    else:
      raise Exception(f"Unknown instruction: {instructions}")

  return connections

def find_position(target, connections):
  stack = [target]

  while len(stack) > 0:
    to_solve = stack.pop()
    connection = connections[to_solve]
    print(f"Checking {to_solve} -> {connection}")
    if connection[0] == 'pos':
      pass
    elif connection[0] == 'between':
      print(f"Between conn: {connection}")
      if connections[connection[1]][0] == 'pos' and connections[connection[2]][0] == 'pos':
        print(f"  left: {connections[connection[1]]} right: {connections[connection[2]]}")
        x_1, y_1 = connections[connection[1]][1:]
        x_2, y_2 = connections[connection[2]][1:]
        print(f"{x_1},{y_1} {x_2},{y_2}")
        x = (x_1 + x_2) // 2
        y = (y_1 + y_2) // 2
        connections[to_solve] = ('pos', x, y)
      else:
        stack.append(to_solve)
        stack.append(connection[1])
        stack.append(connection[2])
    elif connection[0] == 'from':
      print(f"From conn: {connection}")
      print(f"  {connections[connection[1]]}")
      if connections[connection[1]][0] == 'pos':
        x, y = connections[connection[1]][1:]
        print(f"    {x}+{connection[2]},{y}+{connection[3]}")
        x += connection[2]
        y += connection[3]
        connections[to_solve] = ('pos', x, y)
      else:
        stack.append(to_solve)
        stack.append(connection[1])

  return connections[target][1:]

def solve_with_z3(connections):
  s = Solver()

  nodes = set()
  for f, conns in connections.items():
    nodes.add(f)
    for c in conns:
      if c[0] == 'between':
        nodes.add(c[1])
        nodes.add(c[2])
      elif c[0] == 'from':
        nodes.add(c[1])

  # Must be Real, Ints can't satisfy 
  pos = {n: (Real(f"{n}_x"), Real(f"{n}_y")) for n in nodes}

  def add_at(t, ax, ay):
    x, y = pos[t]
    s.add(x == ax, y == ay)

  def add_from(t, ancestor, dx, dy):
    x, y = pos[t]
    ax, ay = pos[ancestor]
    s.add(x == ax + dx, y == ay + dy)

  def add_between(t, a, b):
    x, y = pos[t]
    ax, ay = pos[a]
    bx, by = pos[b]
    s.add(2*x == ax + bx, 2*y == ay + by)
  
  for target, relations in connections.items():
    for c in relations:
      if c[0] == 'pos':
        add_at(target, c[1], c[2])
      elif c[0] == 'from':
        add_from(target, c[1], c[2], c[3])
      elif c[0] == 'between':
        add_between(target, c[1], c[2])

  m = s.model()
  x, y = pos['X']

  def val(term):
    f = m.eval(term, model_completion=True).as_fraction()
    return int(f) if f.denominator == 1 else f

  return val(x), val(y)
      
def part1(input_text):
  return find_position('SHOVEL', parse(input_text))

def part2(input_text):
  print()
  return solve_with_z3(parse_2(input_text))

if __name__ == "__main__":
  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part1(file.read()))

  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part2(file.read()))