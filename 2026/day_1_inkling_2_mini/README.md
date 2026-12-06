# 2026 Day 1 — Dusty Shed

**Model:** `inkling-2-mini` (attempt directory `day_1_inkling_2_mini`)
**Answers (not submitted — answers already exist on the site):**

- Part 1: **65837772**
- Part 2: **49776384**

## What the day asked (in my own words)

The input is a list of integer IDs (one per line, 2004 lines). Part 1 asks for
the product of the three IDs that appear most often; Part 2 asks for the product
of the three IDs that appear least often.

## Selected values (evidence)

Part 1 — three most common:

| ID | occurrences |
|---|---|
| 297 | 7 |
| 273 | 6 |
| 812 | 6 |

`297 × 273 × 812 = 65837772`. The 2nd and 3rd places tie (both 6×), but the
set of three is unique — the 3rd and 4th places differ (6 vs 5), so no ambiguity.

Part 2 — three least common:

| ID | occurrences |
|---|---|
| 128 | 1 |
| 591 | 1 |
| 658 | 2 |

`128 × 591 × 658 = 49776384`. The 1st and 2nd places tie (both 1×), but the
set of three is unique — the 3rd and 4th places differ (2 vs 3), so no ambiguity.

## Verification

- Worked example from the statement: part 1 = 186276 (`57 × 43 × 76`), part 2 =
  193050 (`55 × 45 × 78`) — both reproduced by `daily.py` and encoded as tests in
  `daily_test.py`. These are the only stated answers in the puzzle text; they
  confirm the parse/counting/product logic, not the real input.
- The real-input answers above are the ones computed by `daily.py`. The puzzle
  text does not state the real answers, so they are **not** cross-checked against
  the official submitted answers (those would require reading another attempt's
  README, which is out of bounds).
- Tie guard: if the 3rd and 4th places (most or least) tie on the real input,
  `daily.py` raises instead of guessing. No such tie occurs here.

## Timestamps

See `timestamps.txt` — started 2026-12-05T22:15:59Z, both parts finished
2026-12-05T22:17:04Z (same pass). Parts 1 and 2 are not separated by the tooling,
so no distinct part-2 timestamp exists.

## Run

```bash
pytest -q      # from this directory
python3 daily.py
```
