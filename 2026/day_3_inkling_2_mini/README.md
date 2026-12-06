# 2026 Day 3 — Foggy Forest

**Model:** `inkling-2-mini` (attempt directory `day_3_inkling_2_mini`)
**Answers (not submitted — answers already exist on the site):**

- Part 1: **331**
- Part 2: **1369**

## What the day asked (in my own words)

The input is a grid of `#` trees and `.` ground. Part 1 asks for the number of
grid-aligned squares whose four corners are all trees. Part 2 asks for the
same count, but allowing squares of any rotation.

## Selected values (evidence)

Part 1 (grid-aligned): the 141×141 grid (1406 trees) contains **331** squares.

Part 2 (any rotation): same grid, **1369** squares (331 grid-aligned + 1038
rotated). Verified by checking every unordered pair of tree positions as a
diagonal: integer-corner check, bounds + tree-corner check, deduplicated via the
sorted corner set.

## Verification

- Statement's worked examples (stated answers): four 1-square maps, four
  2-square maps, the 5-square map (`#.#.#` pattern), and the 30-square 5×5 map
  (part 1); four 1-square rotated maps, two 6-square maps, the 5-square
  rotated map, and the 196-square 7×7 map (part 2) — all encoded as tests in
  `daily_test.py` (`pytest -q` → 9 passed). These confirm the logic, not the
  real input.
- The real-input answers above are the ones computed by `daily.py`. The puzzle
  text does not state the real answers, so they are not cross-checked against
  official submitted values (and no sibling README was read — not authorized
  for this day).
- Discipline: part 1 was solved and verified before the Part Two statement
  section was read; neither `daily.py` nor the tests called out part 2 before
  then.

## Timestamps

See `timestamps.txt` — started 2026-12-05T22:24:53Z, part 1 finished
2026-12-05T22:25:37Z (~44s), part 2 finished 2026-12-05T22:27:18Z (~1m41s).

## Run

```bash
pytest -q
python3 daily.py
```
