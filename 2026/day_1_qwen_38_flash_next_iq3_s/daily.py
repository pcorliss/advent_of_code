import os
from collections import Counter
from math import prod


def parse(input_text):
    """Every ID in the list, in order; blank lines and extra whitespace ignored."""
    return [int(token) for token in input_text.split()]


def pick_ids(ids, n=3, least_common=False):
    """The n IDs with the highest (or, if least_common, lowest) counts.

    Raises if the n-th and (n+1)-th places share a count, since then "the n
    most/least common" is not well defined and a product built from them is a
    coin flip. Ties *inside* the chosen n are fine - they pick the same set.
    """
    counts = Counter(ids)
    if len(counts) < n:
        raise ValueError(f"expected at least {n} distinct IDs, got {len(counts)}")
    ranked = counts.most_common()
    if least_common:
        ranked = ranked[::-1]
    if len(ranked) > n and ranked[n - 1][1] == ranked[n][1]:
        tied = [item for item, count in ranked if count == ranked[n - 1][1]]
        raise ValueError(f"ambiguous at rank {n} (count {ranked[n - 1][1]}): {tied}")
    return [item for item, _ in ranked[:n]]


def top_ids(ids, n=3):
    return pick_ids(ids, n)


def bottom_ids(ids, n=3):
    return pick_ids(ids, n, least_common=True)


def part1(input_text):
    """Multiply together the three IDs which appear most often."""
    return prod(top_ids(parse(input_text)))


def part2(input_text):
    """Multiply together the three IDs which appear least often."""
    return prod(bottom_ids(parse(input_text)))


SAMPLE = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def main():
    path = "input.txt"
    if os.path.exists(path) and open(path).read().strip():
        input_text, label = open(path).read(), path
    else:
        input_text, label = SAMPLE, "sample"
    print(f"Part 1 ({label}): {part1(input_text)}")
    print(f"Part 2 ({label}): {part2(input_text)}")


if __name__ == "__main__":
    main()
