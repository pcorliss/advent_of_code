import itertools
import sys

def parse(input_text):
  buttons_str = input_text.strip().split(" ")
  buttons = []
  for b in buttons_str:
    b = b.strip("[]")
    if b == "oct":
      buttons.append(["oct"])
    elif b == "bksp":
      buttons.append(["bksp"])
    elif b.startswith("*"):
      buttons.append(["*",int(b[1:])])
    elif b.startswith("/"):
      buttons.append(["/",int(b[1:])])
    elif "->" in b:
      d1, d2 = b.split("->")
      buttons.append(["->", int(d1), int(d2)])
    else:
      buttons.append([int(b)])

  return buttons

def backspace(n):
  return n // 10

def octal(n):
  return int(format(n, "o"))

def replace_digit(n, a, b):
  return int(str(n).replace(str(a), str(b)))

def append_digit(n, d):
  return n * 10 + d

def apply_op(n, op):
  new_num = 0
  match op[0]:
    case "*":
      new_num = n * op[1]
    case "/":
      new_num = n // op[1]
    case "->":
      new_num = replace_digit(n, op[1], op[2])
    case "oct":
      new_num = octal(n)
    case "bksp":
      new_num = backspace(n)
    case _:
      new_num = append_digit(n, op[0])

  if new_num > 9999:
    return n

  return new_num

def button_press(buttons, nums):
  new_nums = set(nums)
  for button in buttons:
    for n in nums:
      new_nums.add(apply_op(n, button))

  return new_nums

def part1(input_text):
  buttons = parse(input_text)
  nums = set([0])
  for i in range(3):
    nums = button_press(buttons, nums)

  return sum(nums)


def part2(input_text):
  buttons = parse(input_text)
  nums = set([0])
  for i in range(100):
    new_nums = button_press(buttons, nums)
    if len(new_nums) == len(nums):
      print(f"Breaking after {i} iterations")
      return sum(new_nums)
    nums = new_nums

  return sum(nums)

if __name__ == "__main__":
  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part1(file.read()))

  with open(__file__.rsplit('/', 1)[0] + "/input.txt", 'r') as file:
    print(part2(file.read()))