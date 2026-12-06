# 2026 Day 5 — Rhythmic Factory

**Model:** `inkling-2-mini` (attempt directory `day_5_inkling_2_mini`)
**Answers (not submitted — answers already exist on the site):**

- Part 1: **19953**
- Part 2: **39567867**

## What the day asked (in my own words)

The input is a list of buttons for a fancy microwave (append number, multiply,
integer-divide, replace a digit with another, octal-ify, backspace). The
screen starts at 0. Part 1 asks for the sum of every distinct number reachable
with at most three presses. Part 2 asks for the sum of every distinct number
reachable with any number of presses, given that the screen can only display
at most four digits — a button that would push the value past 9999 does
nothing.

## Selected values (evidence)

Part 1: 9 buttons on the real input → sum of distinct numbers reachable in ≤3
presses = **19953**.

Part 2: same 9 buttons, 4-digit cap → 8527 distinct numbers reachable (max
9999), sum = **39567867**.

## Verification

- Statement's worked examples: full example — reachability set is exactly the 22
  numbers listed (0,1,2,4,5,8,9,11,13,36,40,49,81,89,99,119,121,143,729,819,891,999)
  and sums to 4268 (encoded as tests in `daily_test.py` — also pinned button
  semantics: `[A]`/append, `[*A]`/multiply, `[/A]`/integer divide, `[A->B]`/replace,
  `[oct]`/octal digits, `[bksp]`/remove rightmost digit); part 2 example sum
  35332647 (tests: `pytest -q` → 10 passed).
- The real-input answers above are the ones computed by `daily.py`. The puzzle
  text does not state the real answers, so they are not cross-checked against
  official submitted values (and no sibling README was read — not authorized
  for this day).
- Discipline: part 1 was solved and verified before the Part Two statement
  section was read; neither `daily.py` nor the tests touched part 2 beforehand.

## Timestamps

See `timestamps.txt` — started 2026-12-05T22:29:25Z, part 1 finished
2026-12-05T22:30:16Z (~51s), part 2 finished 2026-12-05T22:30:49Z (~33s).

## Run

```bash
pytest -q
python3 daily.py
```
