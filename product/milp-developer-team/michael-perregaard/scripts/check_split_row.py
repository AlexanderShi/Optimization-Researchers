"""Exact, synthetic regression for one binary split. Run with Python 3.9+.

This is original teaching code. It is neither an Xpress implementation nor a
benchmark. The source map is D009, file pages 3, 16 and 18–21, in this member's
references/research/cards/cuts.md. Only a single fixed pivot is exercised.

Minimize s + y + z with nonnegative variables, k,y,z binary and i,s continuous.
    k + 2s - (5/4)y       = 1/2
    i - 4s        + (1/2)z = 1/4
At the LP optimum s=y=z=0, k=1/2, i=1/4. Both k=0 and k=1 are feasible.
The point used to score cuts stays fixed throughout the test.
"""
from fractions import Fraction as Q
from itertools import product

ROW = {"s": Q(2), "y": Q(-5, 4), "z": Q(0)}
OTHER = {"s": Q(-4), "y": Q(0), "z": Q(1, 2)}
BINARY = frozenset(("y", "z"))
F = Q(1, 2)
B = Q(1, 4)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def combine(gamma, b=B):
    """The split row plus gamma times the other row, before dropping zeros."""
    f = F + gamma * b
    if not 0 < f < 1:
        raise ValueError("the new split row must still straddle the binary split")
    row = {j: ROW[j] + gamma * OTHER[j] for j in ROW}
    row["i"] = gamma
    return f, row


def cut(f, row, strengthen=frozenset()):
    """Return a left-hand coefficient map and RHS for a >= inequality."""
    coeff = {}
    for j, a in row.items():
        if j in strengthen:
            frac = a % 1  # floor-based, including when the tableau entry is negative
            coeff[j] = min(frac * (1 - f), (1 - frac) * f)
        else:
            coeff[j] = max(a * (1 - f), -a * f)
    return coeff, f * (1 - f)


def margin(inequality, point):
    coeff, rhs = inequality
    return sum(a * point[j] for j, a in coeff.items()) - rhs


def score(gamma, b=B):
    """Normalized unstrengthened margin at the original LP optimum, Eq. (31)."""
    f, row = combine(gamma, b)
    reference = {"s": 0, "y": 0, "z": 0, "i": b}
    scale = 1 + sum(abs(a) for a in row.values())
    return margin(cut(f, row), reference) / scale


def price(side, b=B):
    """Eq. (25) at this initial basis only, where every nonbasic value is zero."""
    sign = 1 if side == "u" else -1
    m1 = {j for j, a in ROW.items() if a < 0 or (a == 0 and sign * OTHER[j] > 0)}
    difference = sum(-a if j in m1 else a for j, a in OTHER.items())
    return score(Q(0), b) * (sign * difference - 1) + b * (1 - F if side == "u" else F)


def feasible_points():
    """Enumerate all binary assignments, solving the two equalities exactly."""
    for k, y, z in product((0, 1), repeat=3):
        s = (F - k - ROW["y"] * y) / ROW["s"]
        i = B - OTHER["s"] * s - OTHER["z"] * z
        if s >= 0 and i >= 0:
            yield {"k": k, "s": s, "i": i, "y": y, "z": z}


def main():
    points = list(feasible_points())
    require(len(points) == 6 and {p["k"] for p in points} == {0, 1}, "bad enumeration")
    ru, rv = price("u"), price("v")
    require((ru, rv) == (Q(61, 136), Q(-3, 136)), "check zero-entry partitions")
    gamma = -ROW["s"] / OTHER["s"]
    f, row = combine(gamma)
    require((gamma, f, row["s"]) == (Q(1, 2), Q(5, 8), 0), "check pivot sign or RHS")
    initial, improved = score(Q(0)), score(gamma)
    require((initial, improved) == (Q(-1, 17), Q(-1, 16)), "check reference point and scale")
    # The zero in the split row matters. With b=3/10 the same column no longer pays.
    b = Q(3, 10)
    require(price("v", b) == Q(1, 340) and score(gamma, b) > score(Q(0), b),
            "wrong tie assignment can make a losing pivot look promising")
    for weight in (Q(0), gamma):
        rhs, terms = combine(weight)
        for binary in (frozenset(), BINARY):
            generated = cut(rhs, terms, binary)
            require(all(margin(generated, p) >= 0 for p in points), "cut excludes a feasible point")
            require(margin(generated, {"s": 0, "y": 0, "z": 0, "i": B}) < 0, "no separation")
    require(cut(f, row, BINARY)[0]["y"] == Q(5, 32), "check negative fractional part")
    # Deliberately invalid negative control. The continuous variable s cannot be modularized.
    bad = cut(F, ROW, BINARY | {"s"})
    witness = next(p for p in points if margin(bad, p) < 0)
    require(witness["s"] == Q(1, 4) and margin(bad, witness) == Q(-1, 4), "bad witness")
    print(f"prices u={ru} v={rv} | gamma={gamma} | new RHS={f}")
    print(f"normalized margin {initial} -> {improved} | valid cuts=4 | feasible points={len(points)}")
    print(f"invalid continuous strengthening caught at k=y=z=0, s={witness['s']}, i={witness['i']}")


if __name__ == "__main__":
    main()
