"""2026 Day 5: Rhythmic Factory.

A "fancy microwave" screen starts at 0. Each button is one of six kinds; we want
every number reachable in at most N presses (N = 3 for part one), summed once per
distinct value.

The screen is always a non-negative integer rendered in decimal, so the
string-oriented buttons (append, replace, backspace) operate on that rendering.
"""

import sys

SAMPLE = "[9] [*9] [/2] [1->9] [oct] [bksp]"

# Part two's screen "can only display at most four digits".
MAX_DIGITS = 4


def parse(text):
    """Turn a button list like '[9] [*9]' into op tuples."""
    ops = []
    for token in text.replace("[", " ").replace("]", " ").split():
        if token == "oct":
            ops.append(("oct",))
        elif token == "bksp":
            ops.append(("bksp",))
        elif "->" in token:
            old, new = token.split("->", 1)
            _digits(old, token)
            _digits(new, token)
            ops.append(("repl", old, new))
        elif token.startswith("*"):
            ops.append(("mul", _positive_int(token[1:], token)))
        elif token.startswith("/"):
            divisor = _positive_int(token[1:], token)
            if divisor == 0:
                raise ValueError(f"button {token!r} divides by zero")
            ops.append(("div", divisor))
        else:
            _digits(token, token)
            ops.append(("append", token))
    return ops


def _digits(s, token):
    if not s.isdigit():
        raise ValueError(f"button {token!r} has a non-numeric part {s!r}")


def _positive_int(s, token):
    if not s.isdigit():
        raise ValueError(f"button {token!r} has a non-numeric part {s!r}")
    return int(s)


def render(op, value):
    """The display text produced by one button, as the screen would show it.

    Kept as text because the digit-count limit in part two is about the display,
    and because the append/replace/backspace buttons are defined on the display.
    """
    kind = op[0]
    if kind == "append":
        return op[1] if value == 0 else str(value) + op[1]
    if kind == "mul":
        return str(value * op[1])
    if kind == "div":
        return str(value // op[1])
    if kind == "repl":
        return str(value).replace(op[1], op[2])
    if kind == "oct":
        return oct(value)[2:]
    if kind == "bksp":
        return str(value)[:-1] if len(str(value)) > 1 else "0"
    raise ValueError(f"unknown button {op!r}")


def press(op, value):
    """Apply one button to the displayed value (no screen-size limit)."""
    return int(render(op, value))


def press_capped(op, value, max_digits=4):
    """Apply one button on a screen limited to max_digits digits.

    A press that would overflow the screen does nothing at all, so the value is
    returned unchanged rather than truncated.
    """
    text = render(op, value)
    if len(text) > max_digits:
        return value
    return int(text)


def reachable(ops, max_presses):
    """Every distinct value reachable from 0 in at most max_presses presses."""
    seen = {0}
    frontier = {0}
    for _ in range(max_presses):
        frontier = {
            new
            for value in frontier
            for op in ops
            if (new := press(op, value)) not in seen
        }
        seen |= frontier
    return seen


def part1(buttons_text, max_presses=3):
    return sum(reachable(parse(buttons_text), max_presses))


def reachable_all(ops, max_digits=4):
    """Every value reachable from 0 with any number of presses on a small screen.

    The digit cap makes the state space finite (at most 10**max_digits values), so
    this is a plain flood fill to a fixed point rather than a depth-limited BFS.
    """
    seen = {0}
    stack = [0]
    while stack:
        value = stack.pop()
        for op in ops:
            new = press_capped(op, value, max_digits)
            if new not in seen:
                seen.add(new)
                stack.append(new)
    return seen


def part2(buttons_text):
    return sum(reachable_all(parse(buttons_text), MAX_DIGITS))


def main():
    try:
        with open("input.txt", encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        text = SAMPLE
        print("(input.txt missing; using sample)", file=sys.stderr)
    if not text.strip():
        text = SAMPLE
        print("(input.txt empty; using sample)", file=sys.stderr)
    print("part 1:", part1(text))
    try:
        print("part 2:", part2(text))
    except NotImplementedError as exc:
        print("part 2:", exc)


if __name__ == "__main__":
    main()
