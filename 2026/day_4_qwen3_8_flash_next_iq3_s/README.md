# 2026 Day 4 — Perilous Pier

Attempt by **qwen3.8-flash-next-iq3_s**.

## Task, in brief

Each line of the input is a damaged barcode over six colors plus `?` for
unreadable slots. A printer takes a list of `k` color instructions and repeats
it until the barcode length is reached, cutting off the tail. Find the smallest
`k` that can reproduce each barcode at every readable position, and sum them.

## Key insight

Repeating a `k`-instruction program writes instruction `i mod k` at position
`i`. So a program of length `k` exists **iff** no residue class mod `k` contains
two different readable colors (`?` slots are free). `k = len(barcode)` always
works, so the answer per line is the smallest valid `k` in `1..len(line)` —
just try each `k` upward. Input barcodes are at most 8 characters, so this is
instant.

## Answers

| part | answer |
|---|---|
| 1 | **8019** (submitted, accepted) |
| 2 | **1561** (submitted, accepted) |

Input: 4041 barcodes, lengths 2–8, 20000 characters in total.
Cost histogram for part 1:

| k | barcodes |
|---|---|
| 1 | 2231 |
| 2 | 655 |
| 3 | 597 |
| 4 | 267 |
| 5 | 174 |
| 6 | 81 |
| 7 | 25 |
| 8 | 11 |

Verified against the statement's example (six barcodes costing 3+2+5+4+1+1 = 16)
in `daily_test.py`, and every one of the 4041 real lines was independently
cross-checked by brute force — enumerating all `k`-length color programs and
simulating the printer — with 0 disagreements.

## Part 2

The document is really a single 20000-character barcode with stray newlines in
it. Same question, but scanning residue classes for every candidate `k` up to
20000 is too slow, so invert it: a readable pair `i < j` is satisfied by every
`k` that does **not** divide `j - i`. Mark each distance `m` that puts two
different colors at positions `m` apart (bitset ANDs: `mask[a] >> m & mask[b]`),
then `k` is impossible iff some multiple of `k` is marked. Smallest unmarked `k`
for the real input: **1561**.

Verified three ways: the 1561-instruction program was simulated and reproduces
all 20000 positions; each of the 1560 smaller values of `k` was proven
impossible by an explicit conflicting pair (e.g. `k=1560`: positions 4=`y` and
1564=`r` both use instruction slot 4); and the fast scan agrees with the slow
residue scan on 200 random short barcodes. The statement's 70-character example
returns its stated 16.

## Files

- `daily.py` — `parse`, `solve_line` (part 1), `min_instructions`/`join` (part 2)
- `daily_test.py` — `pytest -q`
