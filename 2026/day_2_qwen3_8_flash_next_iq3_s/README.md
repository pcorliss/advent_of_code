# Day 2: Fulminating Farmland (2026)

LLM-generated attempt — model: `qwen3.8-flash-next-iq3_s` (provider: strata).

Waypoints repeat on a six-colour cycle `roygbv`; the robot starts on the red one
(index 0) and each letter of the program sends it *forward* to the next waypoint
of that colour. Part 1 sums the distances for the program as written. Part 2
rearranges the same multiset of letters greedily: every move plays the colour
that is furthest away among the letters still unused.

Distance rule used everywhere: from position `p`, colour `c` is
`(offset(c) - p) % 6` away, and that value is a full lap (6) instead of 0 when
you are standing on `c` already — the robot never travels zero.

Input: 1041 instructions (letters used: `v`×281, `o`×208, `g`×193, `y`×192,
`r`×167 — no `b` in my input).

| part | answer | evidence |
|---|---|---|
| 1 | **3743** ✅ | move histogram `1×160, 2×186, 3×150, 4×172, 5×165, 6×208`; sum = 3743 |
| 2 | **6241** ✅ | greedy move histogram `4×1, 5×3, 6×1037`; 6222+15+4 = 6241 (ceiling is 1041×6 = 6246) |

Part 2's five "short" moves are exactly the colour switches: each group of
identical letters parks the robot on that colour's phase, so leaving it costs
one 5- or 4-step move (v→5, g→4, y→5, o→5) before the 6s resume.

No ambiguity to guard against here: from any position the six colours have six
distinct distances, so the furthest available move is unique; `best_move` still
raises `ValueError` rather than picking a coin-flip winner.

Verified two ways: the modular formula and a literal one-step-at-a-time walk
along a long `roygbv` track both give 3743. The rearranged order for the input
starts `r`×167 then `v`, matching the greedy rule.

Samples from the statement: 16, 11, 30, 35 (part 1); 32, 33, 55, 103 (part 2).
Tests: `pytest -q` (11) — all four part-1 examples, all four part-2 examples
plus the stated rearranged orderings (`rybryb` → `rrbbyy`, `vrvbvg` → `rvvvbg`),
and a randomized check that the part-2 order is a permutation of the input whose
moves sum to the reported total.

## Timings

See `timestamps.txt` (UTC and US Eastern). Started `2026-12-02T13:30:42Z`,
part 1 submitted `13:32:10Z` (1m28s in), part 2 submitted `13:34:49Z`
(4m07s in; 2m39s after part 1).

## Running

```bash
./get_input.sh 2     # one request only; reads AOC_SESSION from repo-root .env
python daily.py      # both parts; falls back to the sample if input.txt is empty
pytest -q
```

`get_input.sh` refuses to re-download a non-empty `input.txt` and uses the
repo's usual User-Agent.
