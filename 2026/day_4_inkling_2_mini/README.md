# 2026 Day 4 — Perilous Pier

**Model:** `inkling-2-mini` (attempt directory `day_4_inkling_2_mini`)
**Answers (not submitted — answers already exist on the site):**

- Part 1: **8019**
- Part 2: **1561**

## What the day asked (in my own words)

The input is a list of barcodes of known colors (`r o y g b v`) with `?` for
unreadable positions. For each barcode, find the shortest sequence of
instructions that the printer repeats (and truncates to the barcode's length)
so the printed barcode matches every known color position. Part 1 sums the
required instructions over the list. Part 2 removes the newlines — the list
is one long barcode — and asks for the shortest instruction sequence.

## Selected values (evidence)

Part 1: 4041 barcodes (lengths 2–8) → sum of shortest sequences = **8019**.

Part 2: the 20000-character giant barcode (newlines removed) → shortest
sequence length **1561**.

## Verification

- Statement's worked examples: rgbrgbrgbr → 3, ?rv → 2, o??v???y → 5,
  ??bg?v?? → 4, ??b????? → 1, ??? → 1 (total 16); part-2 example → 16. All
  encoded as tests in `daily_test.py` (`pytest -q` → 6 passed).
- The real-input answers above are the ones computed by `daily.py`, confirmed
  on the 20000-character giant barcode directly. The puzzle text does not
  state the real answers, so they are not cross-checked against official
  submitted values (and no sibling README was read — not authorized for this
  day).
- Discipline: part 1 was solved and verified before the Part Two statement
  section was read; the tests and `daily.py` did not touch part 2 beforehand.

## Timestamps

See `timestamps.txt` — started 2026-12-05T22:27:28Z, part 1 finished
2026-12-05T22:28:37Z (~1m09s), part 2 finished 2026-12-05T22:29:12Z (~35s).

## Run

```bash
pytest -q
python3 daily.py
```
