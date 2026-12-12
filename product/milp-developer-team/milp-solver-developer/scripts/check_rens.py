"""Compare root RENS gates on a five-cycle. Tested with PySCIPOpt 6.3.0 / SCIP 10.0.2."""
import argparse
from itertools import product
import json
from pathlib import Path
from tempfile import TemporaryDirectory


def first_allowance(nodes, offset, quotient=0.1, cap=5000):
    # First LP call only, previous calls, previous best finds and previous usage all zero.
    base = int(quotient * nodes)
    return min(cap, int(base * 3.0) + offset)


def feasible(bits):
    return all(bits[i] + bits[(i + 1) % 5] <= 1 for i in range(5))


def replay(offset, rate, expected, optimum):
    from pyscipopt import Heur, Model, SCIP_HEURTIMING, SCIP_PARAMSETTING, SCIP_RESULT

    class WatchRoot(Heur):
        def heurexec(self, heurtiming, nodeinfeasible):
            m = self.model
            values = [m.getSolVal(None, v) for v in variables]
            # This records an opportunity at the same timing, not entry into RENS.
            opportunities.append((m.getNNodes(), m.getNLPBranchCands(), values, nodeinfeasible))
            return {"result": SCIP_RESULT.DIDNOTRUN}

    model = Model()
    model.hideOutput()
    model.setPresolve(SCIP_PARAMSETTING.OFF)
    model.setHeuristics(SCIP_PARAMSETTING.OFF)
    model.setSeparating(SCIP_PARAMSETTING.OFF)
    model.setParam("misc/usesymmetry", 0)
    settings = {"freq": 0, "minfixingrate": rate, "nodesofs": offset,
                "minnodes": 50, "maxnodes": 5000, "nodesquot": 0.1, "startsol": "l"}
    for key, value in settings.items():
        model.setParam("heuristics/rens/" + key, value)
    opportunities = []
    model.includeHeur(WatchRoot(), "watchroot", "observe root LP before RENS", "W",
                      priority=100000, freq=0, timingmask=SCIP_HEURTIMING.AFTERLPNODE)
    variables = [model.addVar(f"x{i}", vtype="B", obj=1) for i in range(5)]
    for i in range(5):
        model.addCons(variables[i] + variables[(i+1) % 5] <= 1)
    model.setMaximize()
    model.optimize()
    if len(opportunities) != 1:
        raise ValueError(f"expected one root opportunity, got {opportunities}")
    nodes, fractional, values, infeasible = opportunities[0]
    if (nodes != 1 or fractional != 5 or infeasible
            or not all(model.isEQ(v, 0.5) for v in values)):
        raise ValueError(f"root LP changed: {opportunities}")
    if model.getStatus() != "optimal" or not model.isEQ(model.getObjVal(), optimum):
        raise ValueError("unexpected final outcome")
    values = [model.getSolVal(model.getBestSol(), v) for v in variables]
    bits = [round(v) for v in values]
    if (any(b not in (0, 1) or not model.isEQ(v, b) for v, b in zip(values, bits))
            or not feasible(bits) or sum(bits) != optimum):
        raise ValueError(f"bad original solution {values}")
    with TemporaryDirectory() as directory:
        stats = Path(directory) / "statistics.json"
        model.writeStatisticsJson(str(stats))
        record = json.loads(stats.read_text(encoding="utf-8"))["heuristics"]["plugins"]["rens"]
    observed = record["calls"], record["best_solutions_found"]
    stall = first_allowance(nodes, offset)
    print(f"root fractional={fractional}/5 stall={stall} minfix={rate:.1f} "
          f"RENS counted={observed[0]} best={observed[1]} parent optimum={optimum}")
    if observed != expected:
        raise ValueError(f"expected calls and best finds {expected}, inspect this build: {record}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scip", action="store_true", help="also run the built-in RENS heuristic")
    args = parser.parse_args()
    optimum = max(sum(bits) for bits in product((0, 1), repeat=5) if feasible(bits))
    if optimum != 2 or first_allowance(1, 49) != 49 or first_allowance(1, 50) != 50:
        raise ValueError("unexpected oracle")
    print("Odd cycle: all halves attain LP bound 2.5. Integer optimum 2. No LP integer fixings.")
    if args.scip:
        for offset, rate, expected in [(49, 0.0, (0, 0)), (50, 0.0, (1, 1)), (50, 0.5, (0, 0))]:
            replay(offset, rate, expected, optimum)


if __name__ == "__main__":
    main()
