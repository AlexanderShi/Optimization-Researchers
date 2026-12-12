"""Check reduced-cost and Farkas pricing on a tiny set-partitioning master."""
import argparse
from itertools import product

# Column ID -> (cost, covering coefficients for rows 0 and 1).
COLS = {"A": (3, (1, 0)), "B": (4, (0, 1)), "C": (5, (1, 1))}


def optimum(names):
    # Equalities and nonnegative coefficients force each used column to be binary.
    values = []
    for x in product((0, 1), repeat=len(names)):
        if all(sum(COLS[k][1][i]*v for k, v in zip(names, x)) == 1 for i in (0, 1)):
            values.append(sum(COLS[k][0]*v for k, v in zip(names, x)))
    return min(values, default=None)


def score(name, multipliers, mode):
    cost, column = COLS[name]
    return (cost if mode == "redcost" else 0) - sum(a*y for a, y in zip(column, multipliers))


def check_certificates():
    # Both right-hand sides are 1. The restricted dual proves 7 on AB alone.
    dual = (3, 4)
    if (sum(dual) != optimum("AB") or any(score(k, dual, "redcost") for k in "AB")
            or score("C", dual, "redcost") != -2):
        raise ValueError("failed AB dual check")
    # A+B+2C=2 implies A+B+C<=2 at every feasible point.
    d = min(score(k, dual, "redcost") for k in COLS)
    lower = sum(dual) + 2 * min(0, d)
    if lower != 3 or lower > optimum("ABC"):
        raise ValueError("invalid pricing lower bound")
    print(f"Certified early bound {lower} from minimum reduced cost {d} and weight cap 2.")
    # A nonpositive column product for A, positive RHS product, B breaks the ray.
    ray = (0, 1)
    if (sum(ray) <= 0 or score("A", ray, "farkas") < 0
            or score("B", ray, "farkas") >= 0):
        raise ValueError("failed restricted infeasibility check")
    full = (3, 2)
    if any(score(k, full, "redcost") < 0 for k in COLS) or sum(full) != optimum("ABC"):
        raise ValueError("failed full LP dual check")
    print("AB dual (3, 4) misses C at -2. A-only ray (0, 1) is broken by B. Full dual (3, 2).")


def replay(start, expected):
    from pyscipopt import Model, Pricer, SCIP_PARAMSETTING, SCIP_RESULT, quicksum

    class CheckPricer(Pricer):
        def pricerinit(self):
            self.rows = [self.model.getTransformedCons(c) for c in original]

        def pricerredcost(self):
            return self.scan("redcost", self.model.getDualsolLinear)

        def pricerfarkas(self):
            return self.scan("farkas", self.model.getDualfarkasLinear)

        def scan(self, mode, read):
            multipliers = [read(c) for c in self.rows]
            for name, (cost, col) in COLS.items():
                if name in present:
                    continue
                reduced = score(name, multipliers, mode)
                if self.model.isNegative(reduced):
                    v = self.model.addVar(name, vtype="I", obj=cost, pricedVar=True)
                    for row, a in zip(self.rows, col):
                        if a:
                            self.model.addConsCoeff(row, v, a)
                    present[name] = v
                    visits.append((mode, name, tuple(multipliers), reduced))
                    break
            # Either added a column or scanned every omitted column.
            return {"result": SCIP_RESULT.SUCCESS}

    m = Model()
    m.hideOutput()
    m.setPresolve(SCIP_PARAMSETTING.OFF)
    m.setHeuristics(SCIP_PARAMSETTING.OFF)
    m.setSeparating(SCIP_PARAMSETTING.OFF)
    m.setParam("misc/usesymmetry", 0)
    initial = {k: m.addVar(k, vtype="I", obj=COLS[k][0]) for k in start}
    original = [m.addCons(quicksum(COLS[k][1][i]*v for k, v in initial.items()) == 1,
                          modifiable=True) for i in (0, 1)]
    present, visits = dict(initial), []
    pricer = CheckPricer()
    m.includePricer(pricer, "check", "price missing columns by enumeration")
    m.optimize()
    wanted = "farkas" if optimum(start) is None else "redcost"
    if not visits or visits[0][0] != wanted:
        raise ValueError(f"expected {wanted} to supply the first missing column, saw {visits}")
    if m.getStatus() != "optimal" or not m.isEQ(m.getObjVal(), expected):
        raise ValueError(f"failed {start}: {m.getStatus()}, added {visits}")
    sol = m.getBestSol()
    # Check original equalities and the unique optimal point, including priced variables.
    x = {k: m.getSolVal(sol, v) for k, v in present.items()}
    if "C" not in x or any(not m.isEQ(v, float(k == "C")) for k, v in x.items()):
        raise ValueError(f"unexpected original solution {x}")
    if start == "AB" and not m.isEQ(visits[0][-1], -2.0):
        raise ValueError(f"unexpected reduced cost {visits[0]}")
    print(f"{start}: {visits}, final objective {m.getObjVal()}, solution {x}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scip", action="store_true", help="requires PySCIPOpt")
    args = parser.parse_args()
    check_certificates()
    expected = optimum("ABC")
    if (optimum("AB"), optimum("A"), expected) != (7, None, 5):
        raise ValueError("unexpected master")
    print("AB restricted optimum 7. A alone infeasible. Full optimum 5 via C.")
    if args.scip:
        for start in ("AB", "A"):
            replay(start, expected)


if __name__ == "__main__":
    main()
