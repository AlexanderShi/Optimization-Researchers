"""Exact replay of R009 Example 1 and Proposition 2, binary case only.

Rows store coefficients and right-hand side in >= orientation. Domains here
are fixed to the example. This checks the inference, not a general separator.
"""
from fractions import Fraction
from itertools import product
from math import floor


def activity(coefficients, point):
    return sum(c * x for c, x in zip(coefficients, point, strict=True))


def satisfies(row, point):
    coefficients, rhs = row
    return activity(coefficients, point) >= rhs


def resolve(reason, conflict, pivot):
    """Combine two rows on a positive reason pivot and negative conflict pivot."""
    a, b = reason
    c, d = conflict
    if not (a[pivot] > 0 > c[pivot]):
        raise ValueError("expected opposite pivot signs")
    coeffs = tuple(a[pivot] * v - c[pivot] * u for u, v in zip(a, c, strict=True))
    return coeffs, a[pivot] * d - c[pivot] * b


def reduce_binary(reason, pivot, upper):
    """Complement and round an all-nonnegative binary reason (R009 pp. 11–12)."""
    a, b = reason
    if min(a) < 0 or a[pivot] <= 0 or set(upper) - {0, 1} or len(a) != len(upper):
        raise ValueError("expected nonnegative binary reason and valid upper bounds")
    normalized = [Fraction(x, a[pivot]) for x in a]
    complement = {i for i, u in enumerate(upper) if u and i != pivot}
    shifted = Fraction(b, a[pivot]) - sum(normalized[i] for i in complement)
    if not 0 < shifted < 1:
        raise ValueError("expected fractional implication strictly between zero and one")

    def psi(value):
        return floor(value) + min(1, (value - floor(value)) / shifted)

    coeffs = tuple(-psi(-x) if i in complement else psi(x)
                   for i, x in enumerate(normalized))
    return coeffs, 1 + sum(coeffs[i] for i in complement)


def main():
    reason = ((1, 1, 2, 0, 0), 2)
    conflict = ((1, 0, -2, 1, 1), 1)
    pivot = 2
    reduced = reduce_binary(reason, pivot, (0, 1, 1, 1, 1))
    raw = resolve(reason, conflict, pivot)
    repaired = resolve(reduced, conflict, pivot)
    cube = list(product((0, 1), repeat=5))
    feasible = [x for x in cube if satisfies(reason, x) and satisfies(conflict, x)]
    if not feasible or any(any(not satisfies(row, x) for row in (raw, repaired)) for x in feasible):
        raise AssertionError("global validity failed or was tested on an empty model")
    if any(satisfies(reason, x) and not satisfies(reduced, x) for x in cube):
        raise AssertionError("reduction loses a feasible binary reason assignment")
    # The local test is over the box alone. Adding both premises makes it vacuous.
    local = [x for x in cube if x[0] == 0]
    margins = [rhs - max(activity(a, x) for x in local) for a, rhs in (raw, repaired)]
    if margins != [0, 1] or any(satisfies(reason, x) and satisfies(conflict, x) for x in local):
        raise AssertionError("unexpected local contradiction")
    print(f"{len(cube)} assignments, {len(feasible)} globally feasible, both resolvents valid")
    print(f"local contradiction margins: raw {margins[0]}, reduced {margins[1]}")


if __name__ == "__main__":
    main()
