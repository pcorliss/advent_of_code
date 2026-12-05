# 2026 Day 5 — Rhythmic Factory

Attempt by **qwen3.8-flash-next-iq3_s**.

A weird calculator: the screen starts at 0 and the nine buttons append a digit,
multiply, floor-divide, substitute one digit for another, re-render the value in
octal, or delete the last digit.

- **Part 1** — sum of the distinct values reachable in at most three presses.
- **Part 2** — same question with no press limit, but the screen holds at most
  four digits and any press that would overflow it does nothing at all.

## Answers

| part | answer | submitted |
|---|---|---|
| 1 | **19953** | accepted, 2026-12-05T11:44:12Z |
| 2 | **39567867** | accepted, 2026-12-05T11:57:58Z |

## Values selected

My button list: `[oct] [*7] [4] [0->3] [9] [*6] [1->9] [/3] [bksp]`.

- **Part 1:** 88 distinct values (1 at zero presses, 3 more at one, 14 more at
  two, 70 more at three), summing to 19953. Largest is 999 (`[9][9][9]`).
  `[1->9]` contributes only 29 and 98. The BFS reproduces the statement's
  worked example exactly — the same 22 numbers and the same sum, 4268 — which is
  what pins down the append-from-zero, floor-division and octal re-rendering
  rules.
- **Part 2:** the digit cap makes the state space finite (≤ 10000 values), so
  this is a flood fill to a fixed point rather than a depth-limited BFS.
  8527 distinct values: all of 0–999 (1000 of them), plus 7527 of the 9000
  four-digit numbers; the 1473 unreachable four-digit values start
  1195, 1287, 1595, 1695, …. Sum 39567867. Cross-checked with a second
  implementation written independently from the statement (same count, same sum).

## Notes

The cap is a *refusal*, not a truncation: `[*2]` on 8192 leaves 8192 alone. That
is the only part-two rule that changes the graph shape, and it is what keeps the
answer finite despite unbounded presses.

Run: `python3 daily.py` (falls back to the statement's sample when `input.txt`
is absent), tests with `pytest -q`.

Both parts correct on the first submission: 6m57s to part 1, 20m43s to part 2.
