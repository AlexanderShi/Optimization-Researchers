"""Reproduce a local-to-global cut error on a six-binary model. No input files.

The oracle is standard Python. --scip also exercises a real separator callback,
including a deliberately invalid variant on this fixed test model only.
"""
import argparse
import itertools
import math


def feasible(x, z):
    return (all(x[i] + x[i + 1] <= 1 for i in range(4))
            and x[4] + x[0] <= 1 + z)


def value(x, z):
    return sum(x) - 0.75 * z


def check_oracle():
    points = [(p[:5], p[5]) for p in itertools.product((0, 1), repeat=6)
              if feasible(p[:5], p[5])]
    bad = [(x, z) for x, z in points if sum(x) > 2]
    if not bad or any(z != 1 for x, z in bad):
        raise ValueError("expected a counterexample outside the z=0 subtree")
    if any(sum(x) - z > 2 for x, z in points):
        raise ValueError("the lifted cut removes a feasible point")
    opt = max(value(x, z) for x, z in points)
    restricted = max(value(x, z) for x, z in points if sum(x) <= 2)
    print(f"{len(points)} feasible assignments. Global sum(x) <= 2 loses {bad}.")
    print(f"Original optimum {opt}, restricted optimum {restricted}. "
          "Global sum(x) - z <= 2 preserves every feasible point.")
    return opt, restricted


def replay(variant):
    from pyscipopt import Model, Sepa, SCIP_PARAMSETTING, SCIP_RESULT, quicksum

    class Cycle(Sepa):
        calls = submitted = 0

        def sepaexeclp(self):
            self.calls += 1
            model = self.model
            row = model.createEmptyRowSepa(self, "cycle", lhs=None, rhs=2,
                                           local=False, removable=True)
            try:
                for var in x:
                    model.addVarToRow(row, model.getTransformedVar(var), 1)
                if variant == "lifted":
                    model.addVarToRow(row, model.getTransformedVar(z), -1)
                if not model.isCutEfficacious(row):
                    return {"result": SCIP_RESULT.DIDNOTFIND}
                cutoff = model.addCut(row, forcecut=True)
                self.submitted += 1
                result = SCIP_RESULT.CUTOFF if cutoff else SCIP_RESULT.SEPARATED
                return {"result": result}
            finally:
                model.releaseRow(row)

    m = Model()
    m.hideOutput()
    # Isolate this callback, otherwise preprocessing can solve the test first.
    m.setPresolve(SCIP_PARAMSETTING.OFF)
    m.setHeuristics(SCIP_PARAMSETTING.OFF)
    m.setSeparating(SCIP_PARAMSETTING.OFF)
    m.setParam("separating/maxroundsroot", 2)
    m.setParam("misc/usesymmetry", 0)
    x = [m.addVar(f"x{i}", vtype="B") for i in range(5)]
    z = m.addVar("z", vtype="B")
    for i in range(4):
        m.addCons(x[i] + x[i + 1] <= 1)
    m.addCons(x[4] + x[0] <= 1 + z)
    m.setObjective(quicksum(x) - 0.75 * z, "maximize")
    sep = Cycle()
    if variant != "off":
        m.includeSepa(sep, "cycle", "controlled regression", priority=100000, freq=0)
    m.optimize()
    if m.getStatus() != "optimal":
        raise ValueError(f"{variant} ended with {m.getStatus()}")
    solution = m.getBestSol()
    vals = [m.getSolVal(solution, v) for v in x + [z]]
    if any(not m.isFeasIntegral(v) or round(v) not in (0, 1) for v in vals):
        raise ValueError(f"{variant} nonbinary witness {vals}")
    bits = list(map(round, vals))
    obj = value(bits[:5], bits[5])
    if not feasible(bits[:5], bits[5]) or not m.isEQ(obj, m.getObjVal()):
        raise ValueError(f"{variant} failed the original-model check")
    print(f"{variant:7} obj={obj} calls={sep.calls} submitted={sep.submitted} "
          f"nodes={m.getNNodes()} LP iterations={m.getNLPIterations()}")
    if variant != "off" and not sep.submitted:
        raise ValueError("no cut submitted, check this build's separation settings")
    return obj


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scip", action="store_true", help="requires PySCIPOpt")
    args = parser.parse_args()
    opt, restricted = check_oracle()
    if args.scip:
        for variant in ("off", "invalid", "lifted"):
            expected = restricted if variant == "invalid" else opt
            if not math.isclose(replay(variant), expected):
                raise SystemExit(f"unexpected result for {variant}")
        print("Regression reproduced. The invalid cut returns a feasible but suboptimal witness.")


if __name__ == "__main__":
    main()
