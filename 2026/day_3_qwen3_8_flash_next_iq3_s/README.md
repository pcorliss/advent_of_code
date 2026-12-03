# 2026 Day 3 — Foggy Forest

Attempt by **`qwen3.8-flash-next-iq3_s`** (strata provider).

## What the puzzle asked

Given a grid of trees (`#`) and ground (`.`), count how many times four trees sit
exactly on the corners of an axis-aligned square. Only the corners matter — the
interior can be anything.

## Answers

| part | answer | submitted at |
|---|---|---|
| 1 | **331** | 2026-12-03T14:32:43Z (accepted; 5m33s after start) |
| 2 | **1369** | 2026-12-03T14:40:14Z (accepted; 13m04s after start) |

## How part 1 was computed

`count_squares` in `daily.py` packs each row into an integer bitmask. For a side
length `s` and a top row `r`, bit `c` is set in

    top & (top >> s) & bot & (bot >> s)

exactly when all four corners `(r, c)`, `(r, c+s)`, `(r+s, c)`, `(r+s, c+s)` are
trees — so each `(side, top row)` pair costs one popcount. Side `s` spans `s+1`
rows and columns, so `s` runs from 1 to `min(H, W) - 1`. Input is 141x141 with
1406 trees, i.e. 925,810 candidate squares; the whole count runs in ~20 ms.

## How part 2 was computed

Part 2 also counts tilted squares. `count_all_squares` builds a square from one
of its **diagonals**: for opposite corners `A=(r1,c1)` and `C=(r2,c2)`, the other
two corners are forced — the midpoint plus/minus the half-diagonal rotated 90°:

    B = ((r1+r2-(c2-c1))/2, (c1+c2+(r2-r1))/2)
    D = ((r1+r2+(c2-c1))/2, (c1+c2-(r2-r1))/2)

Both are lattice points exactly when `r1+r2+c1+c2` is even (the two parity
conditions are the same condition mod 2), which is checked before any arithmetic.
With only 1406 trees there are 987,915 pairs to consider, and every square is
found exactly twice — once per diagonal — so the tally is halved. Runs in ~0.15 s.

## Evidence

Cross-checked with two implementations that share no code with `daily.py` — a
naive four-corner scan and a row-pair/common-column scan. All three report
**331** on the real input.

Every worked example from the statement is asserted with the total the statement
states — part 1: four 1-square maps, four 2-square maps, the 5-square map, the
30-square map; part 2: four 1-square maps, two 6-square maps, the 5-square map,
and the 7x7 map's 196. Part 2 is additionally checked against the edge-based
checker on randomized grids, and against the closed form
`sum_{t=1..n-1} t*(n-t)^2` for fully-planted `n x n` grids (n=7 gives 91
axis-aligned + 105 tilted = 196, which is the statement's number).

Part 2's 1369 squares split into **331 axis-aligned + 1038 tilted** — the 331
exactly reproduces the part 1 total, which is the consistency check that matters
most: part 2 must contain part 1's squares and nothing else in common.

Breakdown by side length, so a wrong total is diagnosable — 331 squares spread
over sides 1-69 plus two large outliers:

    side 1: 1, side 2: 1, side 3: 5, side 4: 5, side 5: 2, side 6: 3, side 7: 5,
    side 8: 2, side 9: 6, side 10: 7, side 11: 2, side 12: 8, side 13: 5,
    side 14: 9, side 15: 6, side 16: 8, side 17: 3, side 18: 2, side 19: 4,
    side 20: 2, side 21: 6, side 22: 7, side 23: 4, side 24: 7, side 25: 5,
    side 26: 3, side 27: 6, side 28: 6, side 29: 5, side 30: 4, side 31: 8,
    side 32: 4, side 33: 5, side 34: 6, side 35: 8, side 36: 4, side 37: 3,
    side 38: 4, side 39: 5, side 40: 8, side 41: 5, side 42: 7, side 43: 2,
    side 44: 2, side 45: 5, side 46: 8, side 47: 6, side 48: 3, side 49: 7,
    side 50: 4, side 51: 2, side 52: 7, side 53: 4, side 54: 4, side 55: 2,
    side 56: 8, side 57: 9, side 58: 5, side 59: 4, side 60: 5, side 61: 4,
    side 62: 4, side 63: 3, side 64: 2, side 65: 1, side 66: 7, side 67: 7,
    side 68: 2, side 69: 6, side 79: 1, side 82: 1

The largest are `(side 82, top row 44, left col 11)` and
`(side 79, top row 48, left col 12)`; the only side-1 square is at
`(row 84, col 25)` and the only side-2 at `(row 62, col 57)`.

## Run it

    pytest -q      # statement's worked examples + differential tests
    python daily.py

19 tests pass.
