#!/bin/bash
# Fetch the puzzle statement into puzzle.txt (local only — puzzle.txt is gitignored).
#
# Usage:
#   ./get_puzzle.sh <day>              # first fetch of the day (Part One text)
#   ./get_puzzle.sh <day> --refresh    # after submitting part 1: fills in Part Two
#
# Reads AOC_SESSION from the environment, or from the nearest .env walking up
# from this directory (repo root .env is gitignored).
#
# Budget: one statement fetch before you solve part 1, one more after part 1 is
# submitted to get the Part Two text. Do not poll this endpoint.
set -euo pipefail

# AoC URLs are NOT zero-padded: /day/01 is a 404, /day/1 is not.
DAY_NUM="${1:?usage: $0 <day> [--refresh]}"
DAY=$((10#$DAY_NUM))
MODE="${2:-}"

USERAGENT="User-Agent: LLM https://github.com/pcorliss/advent_of_code/ - pcorliss@gmail.com"

if [ -s puzzle.txt ] && [ "$MODE" != "--refresh" ]; then
  echo "puzzle.txt already has content; not re-fetching. Use --refresh to pick up Part Two after submitting part 1."
  exit 0
fi

if [ -z "${AOC_SESSION:-}" ]; then
  dir="$PWD"
  while [ "$dir" != "/" ]; do
    if [ -f "$dir/.env" ]; then
      set -a
      # shellcheck disable=SC1090
      . "$dir/.env"
      set +a
      echo "loaded credentials from $dir/.env"
      break
    fi
    dir=$(dirname "$dir")
  done
fi

if [ -z "${AOC_SESSION:-}" ]; then
  echo "no AOC_SESSION found (env var or .env)" >&2
  exit 1
fi

# Exactly one request. -f is deliberately not used so we can report the code and
# tell a 404 ("not released yet") apart from an auth failure.
http_code=$(curl -sS \
  --cookie "session=$AOC_SESSION" \
  -H "$USERAGENT" \
  -o .puzzle.html.tmp \
  -w "%{http_code}" \
  "https://adventofcode.com/2026/day/$DAY")

if [ "$http_code" != "200" ]; then
  rm -f .puzzle.html.tmp
  echo "GET /2026/day/$DAY -> HTTP $http_code (404 usually means the day has not unlocked yet; do not retry)" >&2
  exit 1
fi

# Each part is its own <article class="day-desc">. There is no nested-article
# trap today, but the extractor does not care: it takes every day-desc article
# in document order, so a Part Two section is picked up wherever it appears.
python3 - "$DAY" <<'PY'
import html, re, sys, os

day = sys.argv[1]
raw = open(".puzzle.html.tmp", encoding="utf-8").read()

def render(fragment):
    fragment = re.sub(r"<br\s*/?>", "\n", fragment)
    fragment = re.sub(r"</(p|pre|h2|h3|li|blockquote)>", "\n\n", fragment)
    fragment = re.sub(r"<pre>", "\n", fragment)
    fragment = re.sub(r"<[^>]+>", "", fragment)
    fragment = html.unescape(fragment)
    text = "\n".join(line.rstrip() for line in fragment.splitlines())
    return re.sub(r"\n{3,}", "\n\n", text).strip()

title = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
header = render(title.group(1)) if title else f"--- Day {day} ---"

blocks = re.findall(r'<article class="day-desc"[^>]*>(.*?)</article>', raw, re.S)
if not blocks:
    # Fall back to anything under <main> so a markup change never loses text.
    main = re.search(r"<main[^>]*>(.*?)</main>", raw, re.S)
    blocks = [main.group(1)] if main else []
parts = [render(b) for b in blocks]
parts = [p for p in parts if p]

new = header + "\n\n" + "\n\n".join(parts).strip() + "\n"

# Never lose text we already have: a stale/cached page can serve only Part One
# even after part 1 was answered correctly.
old = open("puzzle.txt", encoding="utf-8").read() if os.path.exists("puzzle.txt") else ""
if old and ("Part Two" in old) and not any("Part Two" in p for p in parts):
    print("warning: this page has no Part Two section, but puzzle.txt already had one; keeping the existing text", file=sys.stderr)
    new = old

if old and len(new) < len(old) and "Part Two" not in old:
    # Part 2 was not released yet and the page looks shorter than what we have.
    print("note: fetched text is shorter than the existing puzzle.txt; keeping the longer copy", file=sys.stderr)
    new = old

open("puzzle.txt", "w", encoding="utf-8").write(new)
rm = os.remove(".puzzle.html.tmp")  # noqa: F841
print(f"wrote puzzle.txt ({len(new)} chars, {len(parts)} part section(s))")
if len(parts) == 1:
    print("only Part One present — run again with --refresh after submitting part 1")
PY
