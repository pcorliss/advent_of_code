# Day 1: Dusty Shed (2026)

LLM-generated attempt — model: `qwen3.8-flash-next-iq3_s` (provider: strata).

Multiply together the three most common IDs (part 1) and the three least common
IDs (part 2).

Input: 2004 IDs, 500 distinct. Count histogram: `1×2 ids, 2×1, 3×164, 4×161, 5×169, 6×2, 7×1`.

| part | selected | product |
|---|---|---|
| 1 | most common: `297`(7), `273`(6), `812`(6) | **65837772** ✅ |
| 2 | least common: `128`(1), `591`(1), `658`(2) | **49776384** |

Both parts have a tie *inside* the chosen three (273/812 at count 6, and 128/591
at count 1) but a clean cut line just past it (6 vs 5, and 2 vs 3), so each
answer is well defined. `pick_ids` raises `ValueError: ambiguous at rank 3` if
the n-th and (n+1)-th places share a count instead of guessing.

Samples: `186276` and `193050`. Tests: `pytest -q` (16).

## Running

```bash
./get_input.sh 1     # one request only; reads AOC_SESSION from repo-root .env
python daily.py      # both parts; falls back to the sample if input.txt is empty
pytest -q
```

`get_input.sh` refuses to re-download a non-empty `input.txt` (AoC asks for no
more than one `/input` hit per 15 minutes) and uses the same User-Agent as the
GitHub workflow.
