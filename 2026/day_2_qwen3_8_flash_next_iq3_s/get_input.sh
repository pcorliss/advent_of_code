#!/bin/bash
# Fetch this year's puzzle input.
# Usage: ./get_input.sh <day> [--force]
#
# Reads AOC_SESSION from the environment, or from the nearest .env walking up
# from this directory (repo root .env is gitignored).
#
# AoC asks that you hit /input no more than once every 15 minutes, so this
# refuses to re-download an input.txt that already has content. Use --force.
set -euo pipefail

# AoC URLs are NOT zero-padded: /day/01/input is a 404, /day/1/input is not.
DAY_NUM="${1:?usage: $0 <day> [--force]}"
DAY=$((10#$DAY_NUM))
FORCE="${2:-}"

USERAGENT="User-Agent: HTTPie - https://github.com/pcorliss/advent_of_code/ - pcorliss@gmail.com"

if [ -s input.txt ] && [ "$FORCE" != "--force" ]; then
  echo "input.txt already has content ($(wc -l < input.txt) lines); not re-fetching. Use --force to override."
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

# Exactly one request; -f makes an auth failure/404 a non-zero exit rather
# than writing an error page into input.txt.
http_code=$(curl -sS \
  --cookie "session=$AOC_SESSION" \
  -H "$USERAGENT" \
  -o input.txt.tmp \
  -w "%{http_code}" \
  "https://adventofcode.com/2026/day/$DAY/input")

if [ "$http_code" != "200" ]; then
  rm -f input.txt.tmp
  echo "GET /2026/day/$DAY/input -> HTTP $http_code (not saved)" >&2
  exit 1
fi

mv input.txt.tmp input.txt
echo "wrote $(wc -l < input.txt) lines to input.txt"
