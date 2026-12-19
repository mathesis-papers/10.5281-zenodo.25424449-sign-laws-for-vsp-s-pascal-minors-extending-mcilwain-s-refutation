"""Check the finite Pascal-minor certificate by exact integer arithmetic."""

from collections import Counter
from itertools import permutations
from math import comb, prod


def require_equal(actual, expected):
    if actual != expected:
        raise ValueError(f"Expected {expected!r}; got {actual!r}")


def main():
    rows, cols = (3, 4, 5), (0, 1, 2)
    require_equal(tuple(sorted(set(cols + rows))), cols + rows)
    base = tuple(tuple(comb(row, col) for col in cols) for row in rows)
    require_equal(base, ((1, 3, 3), (1, 4, 6), (1, 5, 10)))
    terms = Counter()
    choices = range(len(rows))
    for perm in permutations(choices):
        inversions = sum(perm[left] > perm[right] for left in choices
                         for right in range(left + 1, len(perm)))
        terms[prod(base[row][perm[row]] for row in choices)] += (-1) ** inversions
    require_equal(dict(terms), {40: 1, 18: 1, 15: 1, 30: -2, 12: -1})
    denominator, exponent_denominator = 10**6, 10
    bounds = {40: 1446126, 18: 1335142, 15: 1311020,
              30: 1405115, 12: 1282088}
    require_equal(set(terms), set(bounds))
    for radicand, coeff in terms.items():
        difference = (bounds[radicand] ** exponent_denominator
                      - radicand * denominator ** exponent_denominator)
        if difference * coeff <= 0:
            raise ValueError(f"Wrong strict bound for the tenth root of {radicand}")
    upper_numerator = sum(terms[radicand] * bounds[radicand] for radicand in terms)
    require_equal(upper_numerator, -30)
    print("Rows (3, 4, 5), columns (0, 1, 2): all strictly separated.")
    print("Determinant expansion: six signed products, five distinct radicands.")
    print("Tenth-root bounds: five strict integer comparisons verified.")
    print("At r = 1/10 the determinant is strictly below -30/1000000.")


if __name__ == "__main__":
    main()
