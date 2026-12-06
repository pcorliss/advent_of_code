# 2026 Day 6 — Obscured Airfield

**Model:** `inkling-2-mini` (attempt directory `day_6_inkling_2_mini`)
**Answers (both submitted and accepted):**

- Part 1: **1676** — submitted and accepted (response body contained
  "That's the right answer!").
- Part 2: **38,52** — submitted and accepted (response body contained
  "That's the right answer!" and "You have completed Day 6!"). Day 6 complete.

## What the day asked (in my own words)

The input is a manual describing a square grid of lights wired to their
orthogonally adjacent neighbors — one line per light gives that light's ID and
the IDs of its connected neighbors (connections are undirected; a light may be
listed under another light's line without its own line). The task is to
reconstruct the grid from those connections and report the ID of the light
sitting exactly in its middle.

## How it works (part 2)

Part Two asks: after flipping and rotating the grid so lights 1, 2, and 3 land
at (47, 30), (29, 59), and (56, 35), where is light 2026?

`oriented_placement()` takes the part-1 placement, and derives the single
dihedral transformation (one of the 8 rotations/reflections of the square grid)
that maps the cell displacements of the three anchor lights onto the stated
absolute displacements (all 8 candidates are checked; exactly one matches).
The anchor light then defines the translation, and every light is re-placed in
absolute coordinates. The answer is the resulting coordinates of light 2026.

## How it works (part 1)

`daily.py` parses the manual into an undirected adjacency map, then solves for
the full grid layout with a backtracking search seeded from the four corner
lights (the only degree-2 lights) — both orientations of each corner. Every
valid placement is then checked: full n×n fill, every manual edge between
orthogonally adjacent cells, and every orthogonally adjacent pair being a
manual edge. The middle cell is fixed by every square symmetry, and the search
refuses to guess if different valid placements disagreed on its light.

## Selected values (evidence)

- Real input: **1681 lights = 41 × 41 grid** (checked, not assumed).
- **Part 1:** center cell (20, 20); middle light **1676** — submitted and
  accepted by the site on 2026-12-06T13:58:21Z. Cells of the three stated
  anchor lights: 1 at (4, 27), 2 at (33, 9), 3 at (9, 36).
- **Part 2:** after the verified dihedral transform, lights 1, 2, 3 land at
  (47, 30), (29, 59), (56, 35); the full grid spans x 20..60, y 26..66 — a
  complete 41×41 block with 1681 unique cells and 0 adjacency violations
  across all 3280 manual edges. Light 2026 → **(38, 52)** — submitted and
  accepted by the site.
- The answer is invariant across all 8 valid starting placements
  (4 corners × 2 orientations) — every one yields (38, 52).

## Verification

- Worked example from the statement (9 lights, 3×3 grid): the solver places a
  valid 3×3 grid (a dihedral symmetry of the pictured one) with middle light
  **6** — the statement's stated answer, encoded as a test.
- Part Two worked example (statement's stated answer): with 1 at 11,20 /
  2 at 10,22 / 3 at 12,20, light 7 lands at **(12, 22)** — encoded as tests.
- Guards encoded as tests: non-square light counts, even grid sizes (no unique
  middle), malformed manual lines, and a broken manual missing one connection
  (fails the 4-corner check instead of returning a guess).
- Tests: `pytest -q` → 11 passed.
- Both real-input answers were computed by `daily.py` and independently
  verified (edge-count/adjacency checks; invariance across all 8 starting
  placements), then submitted and accepted by the site. No sibling attempt was
  read.

## Timestamps

See `timestamps.txt` — started 2026-12-06T13:52:37Z (08:52 AM CST), part 1
finished 2026-12-06T13:55:21Z (~2m44s) and submitted 2026-12-06T13:58:21Z;
part 2 finished 2026-12-06T14:01:39Z (~3m14s) and submitted 2026-12-06T14:04:00Z.

## Run

```bash
pytest -q
python3 daily.py
```
