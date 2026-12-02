# Advent of Code repo

## Site etiquette — read this first

adventofcode.com asks that you not hammer it. Follow these rules:

- **One `/input` fetch per puzzle, ever.** `get_input.sh` refuses to re-fetch a
  non-empty `input.txt`; use `--force` only when the user explicitly asks.
  Never fetch inputs in a retry loop — AoC rate-limits and may block the account.
- **Always send the User-Agent** from `.github/workflows/gather_stars.yml`:
  `User-Agent: LLM https://github.com/pcorliss/advent_of_code/ - pcorliss@gmail.com`
- **URL day numbers are not zero-padded**: `/day/1/input`, never `/day/01/input` (that's a 404).
- **Don't fetch a day before it unlocks** (midnight US Eastern). A `404` on the day
  page usually means "not released yet" — report that, don't retry.
- **Never POST an answer** to `/answer` unless the user explicitly asks for that submission.
- Budget roughly **two requests per day**: one for the statement, one for the input.
- Keep the session cookie out of output, logs, and committed files.

Credentials live in the repo-root `.env` as `AOC_SESSION=...` (gitignored). Load it
without echoing it; never print its value.

## Layout

One directory per year, one language per year (see README). **2026 is Python 3**, and
each attempt gets its own directory named `day_<N>_<model>` where `<model>` is
`$PI_MODEL` with non-alphanumerics replaced by underscores — this lets attempts from
different models coexist. Leave other years alone unless asked.

Files per attempt (2024 layout, but inside the model-tagged dir):

| file | contents |
|---|---|
| `daily.py` | `parse`, `part1`, `part2`, a `SAMPLE` constant, and a `main()` that falls back to the sample when `input.txt` is missing/empty |
| `daily_test.py` | pytest; run with `pytest -q` from the attempt dir |
| `puzzle.txt` | the statement text, both parts — **local only, never committed** |
| `get_input.sh` | copy from an earlier day; one polite fetch |
| `input.txt` | real input — gitignored |
| `README.md` | the answers, the values selected, and which model made the attempt |

## Solving

- **Don't cheat.** Only two sources count: the statement itself and your own
  input. Do not search the web, GitHub, or Reddit for solutions to a day you are
  working on, and do not open sibling `day_<N>_<other-model>` directories for the
  same day — attempts from different models must stay independent. If you are
  stuck, say where and why; don't go looking for the answer.
- Test-first. Before touching real input, encode the statement's worked example and
  its **stated** answer as a test; that catches misread rules and off-by-one parsing.
- Prefer explicit guards over silent guessing. If a puzzle asks for "the N most
  common" and the Nth and (N+1)th places tie, that answer is a coin flip — raise.
- Part 2 is only released after part 1 is submitted. Don't speculate an implementation
  for an unreleased part.
- When reporting an answer, show the evidence (which items, their counts) so a wrong
  answer is diagnosable.

## Git

- **Never commit the puzzle statement.** AoC's text is theirs, not yours to
  publish; `puzzle.txt` is gitignored. Keep the year's directory free of statement
  text, and don't paraphrase a whole statement into a committed `README.md` either —
  summarize what the task asked in your own words.
- Never commit `input.txt`, `.env`, `__pycache__`, or `.pytest_cache`. Before
  committing, check `git diff --cached --name-only`.
- Commit style: `2026 Day N Complete - <model>`. Commit and push only when asked.
