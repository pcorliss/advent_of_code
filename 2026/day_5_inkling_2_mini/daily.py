#!/usr/bin/env python3
"""2026 Day 5 - Rhythmic Factory (Python 3, attempt by inkling-2-mini).

The fancy microwave starts at screen value 0. Buttons: [A] append A, [*A]
multiply by A, [/A] integer-divide by A, [A->B] replace every A with B,
[oct] replace value with the integer of its octal digits, [bksp] remove
the rightmost digit. Find every number reachable in at most three presses
and sum them.

Run: python3 daily.py   (falls back to the statement's worked example when
input.txt is missing or empty; part 2 prints until it is released)
"""

import re

SAMPLE_BUTTONS = ["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"]
SAMPLE_PART1 = 4268  # statement's stated total


def parse(text):
    return re.findall(r"\[[^\]]+\]", text)


def apply_button(btn, value):
    body = btn[1:-1]
    if body == "oct":
        return int(f"{value:o}")
    if body == "bksp":
        s = str(value)
        if len(s) <= 1:
            return 0
        return int(s[:-1])
    if body.startswith("*"):
        return value * int(body[1:])
    if body.startswith("/"):
        return value // int(body[1:])
    if "->" in body:
        a, b = body.split("->")
        return int(str(value).replace(a, b))
    # append A
    return int(str(value) + body)


def part1(buttons):
    reached = {0}
    frontier = {0}
    for _ in range(3):
        frontier = {apply_button(btn, v) for v in frontier for btn in buttons}
        reached |= frontier
    return sum(reached)


def apply_capped(btn, value):
    """Button with the 4-digit screen cap: a push that would exceed 4 digits
    does nothing."""
    t = apply_button(btn, value)
    if len(str(t)) <= 4:
        return t
    return value


def part2(buttons):
    reached = {0}
    changed = True
    while changed:
        changed = False
        new = set()
        for v in list(reached):
            for btn in buttons:
                t = apply_capped(btn, v)
                if t not in reached:
                    new.add(t)
        if new:
            reached |= new
            changed = True
    return sum(reached)


def main():
    try:
        with open("input.txt", encoding="utf-8") as f:
            buttons = parse(f.read())
        source = "input.txt"
    except OSError:
        buttons = list(SAMPLE_BUTTONS)
        source = "worked example (input.txt missing/empty)"

    if not buttons:
        buttons = list(SAMPLE_BUTTONS)
        source = "worked example (input.txt missing/empty)"

    print(f"source: {source} ({len(buttons)} buttons)")
    print(f"part 1: {part1(buttons)}")
    try:
        print(f"part 2: {part2(buttons)}")
    except NotImplementedError as e:
        print(f"part 2: not started yet ({e})")


if __name__ == "__main__":
    main()
