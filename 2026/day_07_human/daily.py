import itertools
import sys
import math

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

def part1(input_text):
  return find_position('SHOVEL', parse(input_text))

def part2(input_text):
  return -1

if __name__ == "__main__":
  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part1(file.read()))

  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part2(file.read()))