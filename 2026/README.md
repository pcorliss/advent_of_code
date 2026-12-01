# 2026

Each day's attempt lives in its own directory named `day_<N>_<model>`, so
several attempts at the same day (by different models, or by hand) can sit side
by side without clobbering each other.

This one:

    day_1_qwen_38_flash_next_iq3_s

- **Language:** Python 3
- **Model:** `qwen3.8-flash-next-iq3_s` via the `strata` provider (LLM-generated attempt)
- **Style:** follows the 2024 layout — `daily.py` + `daily_test.py` (pytest) + `input.txt`

Run:

    pytest -q                 # sample data tests
    python daily.py           # needs input.txt (see get_input.sh)
