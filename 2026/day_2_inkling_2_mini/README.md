# 2026 Day 2 — Fulminating Farmland

**Model:** `inkling-2-mini` (attempt directory `day_2_inkling_2_mini`)
**Answers (not submitted — answers already exist on the site):**

- Part 1: **3743**
- Part 2: **6241**

## What the day asked (in my own words)

The input is a single-line program of waypoint colors (r/o/y/g/b/v) that the
robot follows against a repeating r→o→y→g→b→v sequence of waypoints, starting
at a red waypoint. Each instruction moves the robot to the next waypoint of
that color (same color → 6 steps ahead). Part 1 asks for the total distance
travelled. Part 2 asks for the program rearranged so that, whenever the robot
is about to move, it picks the remaining instruction that moves it furthest.

## Selected values (evidence)

Part 1 — original program (1041 instructions: v×281, o×208, g×193, y×192,
r×167; no blue instructions present). Position evolves color by color
(same color → 6 steps ahead; e.g. from red an instruction r travels 6, o travels 1).
Total = **3743**.

Part 2 — greedy rearrangement (same multiset of colors preserved):
total = **6241**. Greedy choices never tied on the real input (two independent
simulations agree), so no ambiguity arose. Verified two ways: (a) `part2()`
directly, (b) build the rearranged program and run part 1 on it — same total.

## Verification

- Worked examples from the statement: obbvb → 16, roygbv → 11, vbgyor → 30,
  vvvvvv → 35 (part 1), and rybryb → rrbbyy = 32, vrvbvg → 33, groovyyoyo → 55,
  roygbvroygbvroygbv → 103 (part 2) — all encoded as tests in `daily_test.py`
  (`pytest -q` → 8 passed). These confirm the parse/distance/greedy logic,
  not the real input.
- The real-input answers above are the ones computed by `daily.py` and confirmed
  by two independent simulations. They match the sibling attempt's README
  (user-authorized check, read only to verify agreement — the sibling's code
  and tests were not inspected): part 1 = 3743, part 2 = 6241, same greedy
  rule, same no-tie condition. They are not yet checked against the site-
  submitted values (no POSTs — answers already exist on the site).
- Tie guard: if the remaining colors tied in distance at any greedy step,
  `part2` raises rather than guessing. No such tie occurs here (confirmed:
  the rearranged program simulates to the same total).

## Timestamps

See `timestamps.txt` — started 2026-12-05T22:20:22Z, both parts finished
2026-12-05T22:21:36Z (same pass). Both parts are not separated by the tooling,
so no distinct part-2 timestamp exists.

## Run

```bash
pytest -q
python3 daily.py
```
