"""Advent of Code 2026, Day 4: Perilous Pier.

A barcode is a string over {r,o,y,g,b,v} with '?' for unreadable colors. The
printer takes a list of k instructions and repeats it until the barcode length
is reached, truncating the tail -- so the color it writes at position i is
instruction[i mod k].

Therefore a k-instruction program exists iff every residue class mod k holds at
most one distinct *readable* color (the '?' positions are free to be whatever
the program says). k = len(barcode) always works, and k = 0 never does, so the
answer for a line is the smallest valid k in 1..len(line).

Part 2 is the same question about one 20000-character barcode (the whole input
with the newlines removed), where the direct per-k residue scan is too slow. A
pair of readable positions i < j is satisfied by every k that does not divide
j - i, so a distance m is "hot" if some pair m apart has two different colors,
and k is impossible iff some multiple of k is hot.
"""

import os
import sys

COLORS = "roygbv"

SAMPLE = """\
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???\n"""

# Part 2's example document; joined it needs 16 instructions.
SAMPLE2 = """\
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""


def parse(text):
    """One barcode per non-empty line."""
    return [line.strip() for line in text.splitlines() if line.strip()]


def solve_line(barcode):
    """Fewest printer instructions that reproduce `barcode`."""
    n = len(barcode)
    for k in range(1, n + 1):
        # For each residue class, the color the program must commit to.
        committed = [None] * k
        for i, ch in enumerate(barcode):
            if ch == "?":
                continue
            slot = i % k
            if committed[slot] is None:
                committed[slot] = ch
            elif committed[slot] != ch:
                break  # this k can't satisfy both positions
        else:
            return k
    raise AssertionError(f"unreachable: k={n} always fits {barcode!r}")


def part1(barcodes):
    return sum(solve_line(b) for b in barcodes)


def min_instructions(barcode):
    """Same answer as solve_line, but fast enough for a 20k barcode.

    hot[m] is set when some two readable positions m apart hold different
    colors. k is impossible exactly when some multiple of k (in k..n-1) is hot,
    because such a pair would land on the same instruction slot.
    """
    n = len(barcode)
    if n == 0:
        return 0

    # Bit i of mask[c] is set when position i reads as color c.
    masks = {}
    for i, ch in enumerate(barcode):
        if ch != "?":
            masks[ch] = masks.get(ch, 0) | (1 << i)

    # Ordered color pairs -- (a >> m) & b is nonzero iff some position holds a
    # color m later than a position holding b.
    colors = sorted(masks)
    pairs = [(masks[a], masks[b]) for a in colors for b in colors if a != b]

    hot = bytearray(n + 1)
    for m in range(1, n):
        for a, b in pairs:
            if (a >> m) & b:
                hot[m] = 1
                break

    for k in range(1, n + 1):
        if not any(hot[k:n:k]):
            return k
    raise AssertionError(f"unreachable: k={n} always fits")


def join(barcodes):
    """The whole document as one barcode: all newlines (and stray spaces) gone."""
    return "".join("".join(barcodes).split())


def part2(text_or_barcodes):
    barcodes = parse(text_or_barcodes) if isinstance(text_or_barcodes, str) else text_or_barcodes
    return min_instructions(join(barcodes))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "input.txt")
    if os.path.exists(path) and os.path.getsize(path) > 0:
        text = open(path, encoding="utf-8").read()
        source = "input.txt"
    else:
        text = SAMPLE
        source = "SAMPLE"
    barcodes = parse(text)
    print(f"({source}: {len(barcodes)} barcodes)")
    print(f"part1: {part1(barcodes)}")
    print(f"part2: {part2(barcodes)} (barcode length {len(join(barcodes))})")


if __name__ == "__main__":
    sys.exit(main())
