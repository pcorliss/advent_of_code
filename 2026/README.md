# 2026

Each day's attempt lives in its own directory named `day_<N>_<model>`, so
several attempts at the same day (by different models, or by hand) can sit side
by side without clobbering each other. `<N>` is not zero-padded; the `<model>`
part of the name is `$PI_MODEL` with non-alphanumerics replaced by underscores.

- **Language:** Python 3
- **Model:** `qwen3.8-flash-next-iq3_s` via the `strata` provider (LLM-generated attempts)
- **Style:** follows the 2024 layout — `daily.py` + `daily_test.py` (pytest) + `input.txt`
- **`template/`** holds the boilerplate to copy into a new attempt (`get_input.sh`,
  `get_puzzle.sh`) — copy from here rather than out of another attempt directory
- **`timestamps.txt`** in each attempt records when it started and when each part
  was submitted (UTC); attempts predating that convention have none

Run, from inside an attempt directory:

    pytest -q                 # sample data tests (bare `pytest`, not `python3 -m pytest`)
    ./get_puzzle.sh 2         # one statement fetch; --refresh after part 1 is submitted
    python daily.py           # needs input.txt (see get_input.sh)
