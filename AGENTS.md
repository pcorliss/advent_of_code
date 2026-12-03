# Advent of Code repo

## Site etiquette — read this first

adventofcode.com asks that you not hammer it. Follow these rules:

- **Budget four requests per puzzle day:** `GET /day/N` (statement),
  `GET /day/N/input`, `POST /answer` (part 1), then one more `GET /day/N` for
  the Part Two text. Use `get_puzzle.sh` and `get_input.sh` — they make exactly
  one request each and say what they did.
  Answer POSTs are cheap and are not subject to the `/input` rate limit.
- **One `/input` fetch per puzzle, ever.** `get_input.sh` refuses to re-fetch a
  non-empty `input.txt`; use `--force` only when the user explicitly asks.
  Never fetch inputs in a retry loop — AoC rate-limits and may block the account.
- **Always send a User-Agent that identifies this repo.** The scripts use
  `User-Agent: LLM https://github.com/pcorliss/advent_of_code/ - pcorliss@gmail.com`
  and that is the string to use anywhere you hand-roll a request. (Note:
  `.github/workflows/gather_stars.yml` currently sends an `HTTPie` variant — if
  you want one canonical string, change the workflow, not the doc.)
- **URL day numbers are not zero-padded**: `/day/1/input`, never `/day/01/input` (that's a 404).
- **Don't fetch a day before it unlocks** (midnight US Eastern). A `404` on the day
  page usually means "not released yet" — report that, don't retry.
- **Never POST an answer** to `/answer` unless the user explicitly asks for that submission.
- Keep the session cookie out of output, logs, and committed files.

### Fetching the statement

Use `get_puzzle.sh <day>` (copied from `2026/template/`). It writes `puzzle.txt`
and does not print the statement to stdout — read the file.

```bash
./get_puzzle.sh 2              # before solving part 1
./get_puzzle.sh 2 --refresh    # after part 1 is submitted, for the Part Two text
```

Two things go wrong here, and the script already handles both — do not work
around them by hand:

- **The day page is cached.** Right after a correct part-1 submission, a fresh
  `GET /day/N` may still return a page with no Part Two. That is not "not
  released yet". Wait a few seconds and retry **once**; if it is still missing,
  say so. `--refresh` refuses to throw away a `puzzle.txt` that already has
  Part Two.
- **Part Two is a separate `<article class="day-desc">`**, not part of the Part
  One article. A hand-rolled `<article>(.*?)</article>` scrape silently returns
  Part One only and looks like the part is missing. Extract every `day-desc`
  article in document order.

A `404` on the day page means the day has not unlocked (midnight US Eastern) —
report it, don't retry.

Credentials live in the repo-root `.env` as `AOC_SESSION=...` (gitignored). Load it
without echoing it; never print its value.

## Layout

One directory per year, one language per year (see README). **2026 is Python 3**, and
each attempt gets its own directory named `day_<N>_<model>` where `<model>` is
`$PI_MODEL` with non-alphanumerics replaced by underscores — this lets attempts from
different models coexist. Leave other years alone unless asked.

Boilerplate comes from **`2026/template/`** (`get_input.sh`, `get_puzzle.sh`) —
copy from there, never out of another attempt directory.

Naming, exactly:

- `<N>` is **not** zero-padded: `day_2_qwen3_8_flash_next_iq3_s`. Some existing
  directories predate this rule — leave them alone, do not rename them.
- Replace non-alphanumerics with a single underscore **in the model portion
  only**: `qwen3.8-flash-next-iq3_s` → `qwen3_8_flash_next_iq3_s`.
- Human attempts are `day_<N>_human`.
- If `$PI_MODEL` is unset, or you are a subagent rather than the top-level
  model, ask what to call the directory instead of inventing a name.

Files per attempt (2024 layout, but inside the model-tagged dir):

| file | contents |
|---|---|
| `daily.py` | `parse`, `part1`, `part2`, a `SAMPLE` constant, and a `main()` that falls back to the sample when `input.txt` is missing/empty |
| `daily_test.py` | pytest; run with `pytest -q` from the attempt dir |
| `puzzle.txt` | the statement text, both parts — **local only, never committed** |
| `get_input.sh` | copy from `2026/template/`; one polite fetch |
| `get_puzzle.sh` | copy from `2026/template/`; one polite statement fetch |
| `input.txt` | real input — gitignored |
| `timestamps.txt` | `started`, `part1_submitted_at`, `part2_submitted_at` as ISO-8601 UTC (US Eastern alongside is welcome), plus elapsed time to each. **Commit it** — this is the cross-model comparison data. Stamp the times as they happen; older attempts simply have no `timestamps.txt`, and back-filling one from commit dates is worse than leaving it missing. |
| `README.md` | the answers, the values selected, and which model made the attempt |

## Solving

- **Don't cheat.** Only two sources count: the statement itself and your own
  input. Do not search the web, GitHub, or Reddit for solutions to a day you are
  working on, and do not open sibling `day_<N>_<other-model>` directories for the
  same day — attempts from different models must stay independent. This covers
  **reading** as much as copying: never `cat`, `grep`, `ls`, or open a same-day
  sibling, because its `README.md` states that attempt's answers and even a
  glance leaks them. Boilerplate is never a reason to open a same-day sibling —
  copy from `2026/template/` instead. If you are stuck, say where and why; don't
  go looking for the answer.
- Test-first. Before touching real input, encode the statement's worked example and
  its **stated** answer as a test; that catches misread rules and off-by-one parsing.
- Prefer explicit guards over silent guessing. If a puzzle asks for "the N most
  common" and the Nth and (N+1)th places tie, that answer is a coin flip — raise.
- Part 2 is only released after part 1 is submitted. Don't speculate an implementation
  for an unreleased part. Until it is released, `daily.py` must still define
  `part2()`, but only as `raise NotImplementedError("part 2 is not released
  yet")`, and `daily_test.py` must not call it. Don't commit while `part2` is a
  stub.
- When reporting an answer, show the evidence (which items, their counts) so a wrong
  answer is diagnosable.
- Tests: `pytest -q` from the attempt directory, using the bare `pytest` shim —
  `python3 -m pytest` fails because the active Python has no pytest module.

## Git

- **Never commit the puzzle statement.** AoC's text is theirs, not yours to
  publish; `puzzle.txt` is gitignored. Keep the year's directory free of statement
  text, and don't paraphrase a whole statement into a committed `README.md` either —
  summarize what the task asked in your own words.
- Never commit `input.txt`, `.env`, `__pycache__`, or `.pytest_cache`. Before
  committing, check `git diff --cached --name-only`.
- Commit style: `2026 Day N Complete - <model>`. Commit and push only when asked.

## Submitting an answer

Only when the user has explicitly asked. One POST per answer:

```bash
curl -sS --cookie "session=$AOC_SESSION" \
  -H "User-Agent: LLM https://github.com/pcorliss/advent_of_code/ - pcorliss@gmail.com" \
  -d "answer=<value>" -d "level=<1|2>" \
  https://adventofcode.com/2026/day/<N>/answer
```

Check the response body for `That's the right answer!` rather than trusting the
HTTP status. A rejected answer is not an emergency: record it in `README.md`,
re-derive, then resubmit. "You gave an answer too recently" means wait — never
retry a POST in a loop.
