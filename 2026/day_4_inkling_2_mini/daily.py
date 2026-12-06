#!/usr/bin/env python3
"""2026 Day 4 - Perilous Pier (Python 3, attempt by inkling-2-mini).

Each input line is a barcode (length <= 8) of known colors or '?'. For each
barcode, find the shortest instruction sequence L such that repeating L and
truncating to the barcode length matches every known color position. Sum over
all barcodes.

Run: python3 daily.py   (falls back to the statement's worked example when
input.txt is missing or empty; part 2 prints until it is released)
"""

SAMPLE = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]
SAMPLE_PART1_TOTAL = 16  # statement's stated total for the example


def parse(text):
    return [line.strip() for line in text.splitlines() if line.strip()]


def shortest_instructions(barcode):
    """Shortest instruction sequence producing this barcode."""
    n = len(barcode)
    for l in range(1, n + 1):
        L = {}
        feasible = True
        for i, ch in enumerate(barcode):
            if ch == '?':
                continue
            slot = i % l
            if slot in L and L[slot] != ch:
                feasible = False
                break
            L[slot] = ch
        if feasible:
            return l
    raise ValueError(f"no feasible instruction sequence for barcode {barcode!r}")


def part1(barcodes):
    return sum(shortest_instructions(b) for b in barcodes)


def part2(barcodes):
    """One giant barcode (newlines removed) -> shortest instruction sequence."""
    giant = "".join(barcodes)
    return shortest_instructions(giant)


def main():
    try:
        with open("input.txt", encoding="utf-8") as f:
            barcodes = parse(f.read())
        source = "input.txt"
    except OSError:
        barcodes = list(SAMPLE)
        source = "worked example (input.txt missing/empty)"

    if not barcodes:
        barcodes = list(SAMPLE)
        source = "worked example (input.txt missing/empty)"

    print(f"source: {source} ({len(barcodes)} barcodes)")
    print(f"part 1: {part1(barcodes)}")
    try:
        print(f"part 2: {part2(barcodes)}")
    except NotImplementedError as e:
        print(f"part 2: not started yet ({e})")


if __name__ == "__main__":
    main()
