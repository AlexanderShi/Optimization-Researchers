"""Capture a SCIP ray and replay it with one upper bound relaxed. Requires PySCIPOpt."""
import argparse
import json
from decimal import Decimal

from check_dual_proof import replay


def solve(upper):
    from pyscipopt import Model, Pricer, SCIP_PARAMSETTING, SCIP_RESULT

    rays = []

    class Observer(Pricer):
        # Both rows have all their columns already. Nothing remains to price.
        def pricerinit(self):
            self.rows = [self.model.getTransformedCons(c) for c in rows]

        def pricerredcost(self):
            return {"result": SCIP_RESULT.SUCCESS}

        def pricerfarkas(self):
            rays.append([self.model.getDualfarkasLinear(c) for c in self.rows])
            return {"result": SCIP_RESULT.SUCCESS}

    m = Model()
    m.hideOutput()
    m.setPresolve(SCIP_PARAMSETTING.OFF)
    m.setHeuristics(SCIP_PARAMSETTING.OFF)
    m.setSeparating(SCIP_PARAMSETTING.OFF)
    m.setParam("misc/usesymmetry", 0)
    x = m.addVar("x", lb=0, ub=1)
    y = m.addVar("y", lb=0, ub=2)
    z = m.addVar("z", lb=0, ub=upper)
    rows = [m.addCons(x + y >= 3, modifiable=True), m.addCons(y - z <= 1, modifiable=True)]
    m.includePricer(Observer(), "observe", "read the ray in an LP with all columns")
    m.optimize()
    point = [m.getVal(v) for v in (x, y, z)] if m.getNSols() else None
    return m.getStatus(), rays, point


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trace", action="store_true", help="emit only the reusable proof input")
    args = parser.parse_args()
    left, rays, _ = solve(0)
    right, _, point = solve(1)
    if left != "infeasible" or not rays or right != "optimal" or point != [1, 2, 1]:
        raise ValueError(f"unexpected LP outcomes {left}, {rays}, {right}, {point}")
    lower_side, upper_side = rays[0]
    # Choose signs by row sense, never by taking absolute values of arbitrary multipliers.
    trace = {
        "variables": {"x": [0, 1], "y": [0, 2], "z": [0, 1]},
        "rows": {"demand": {"path": [], "a": {"x": 1, "y": 1}, "side": ">=", "b": 3},
                 "link": {"path": [], "a": {"y": 1, "z": -1}, "side": "<=", "b": 1}},
        "weights": {"demand": lower_side, "link": -upper_side},
        "targets": [{"id": "fixed", "path": ["L"], "bounds": {"z": [0, 0]}},
                    {"id": "relaxed", "path": [], "bounds": {}}],
    }
    encoded = json.dumps(trace, allow_nan=False, indent=2)
    check = replay(json.loads(encoded, parse_int=Decimal, parse_float=Decimal))["targets"]
    if check["fixed"]["conclusion"] != "box_infeasible" or check["relaxed"]["conclusion"] != "unproved":
        raise ValueError(f"ray failed independent activity check {check}")
    if args.trace:
        print(encoded)
    else:
        print(json.dumps({"fixed": left, "ray": rays[0], "relaxed": right, "point": point,
                          "replay": {k: v["as_logged"] for k, v in check.items()}}, indent=2))


if __name__ == "__main__":
    main()
