"""Audit a small integer presolve trace by exhaustive lifting. See references/presolve.md."""
import argparse
from decimal import Decimal, InvalidOperation
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import sys

from check_witness import bad_number, fields, identifier, rational, unique_object

CLAIMS = ("all_feasible", "all_optima", "one_optimum")


def affine(expr, names):
    fields(expr, ("a", "offset"))
    a = expr["a"]
    if not isinstance(a, dict) or a.keys() - names:
        raise ValueError("expected coefficients on known variables")
    weights = [(k, rational(v)) for k, v in a.items()]
    offset = rational(expr["offset"])
    return lambda x: offset + sum(w * x[k] for k, w in weights)


def parse_row(row, names):
    fields(row, ("a",), ("lhs", "rhs"))
    lo = rational(row["lhs"]) if "lhs" in row else None
    hi = rational(row["rhs"]) if "rhs" in row else None
    if (lo is None and hi is None) or (lo is not None and hi is not None and lo > hi):
        raise ValueError("missing or reversed row interval")
    return affine({"a": row["a"], "offset": "0"}, names), lo, hi


class Model:
    def __init__(self, spec, sense, budget):
        fields(spec, ("variables", "rows", "objective"))
        if not isinstance(spec["variables"], dict) or not isinstance(spec["rows"], dict):
            raise ValueError("expected named integer intervals and named rows")
        self.names = spec["variables"].keys()
        self.domains = {}
        self.size = 1
        for name, interval in spec["variables"].items():
            if not isinstance(interval, list) or len(interval) != 2:
                raise ValueError(f"{name}: expected [lb, ub]")
            lo, hi = map(rational, interval)
            if lo.denominator != 1 or hi.denominator != 1 or hi < lo:
                raise ValueError(f"{name}: expected ordered finite integer endpoints")
            self.domains[identifier(name)] = range(int(lo), int(hi) + 1)
            self.size *= int(hi - lo) + 1
        if self.size > budget:
            raise ValueError("assignment budget exceeded, shrink the trace or raise --max-points")
        self.rows = {identifier(k): parse_row(r, self.names) for k, r in spec["rows"].items()}
        self.cost = affine(spec["objective"], self.names)
        self.feasible = {}
        for values in product(*self.domains.values()):
            x = self.point(values)
            if not self.failure(x):
                self.feasible[values] = self.cost(x)
        best = min if sense == "min" else max
        self.optimum = best(self.feasible.values(), default=None)
        self.optima = {x for x, v in self.feasible.items() if v == self.optimum}

    def point(self, values):
        return dict(zip(self.names, values))

    def failure(self, x):
        for k, domain in self.domains.items():
            v = x[k]
            if v.denominator != 1:
                return f"nonintegral {k}"
            if int(v) not in domain:
                return f"bound {k}"
        for k, (f, lo, hi) in self.rows.items():
            v = f(x)
            if (lo is not None and v < lo) or (hi is not None and v > hi):
                return f"row {k}, activity {v}"
        return None

    def summary(self):
        return {"assignments": self.size, "feasible": len(self.feasible), "optima": len(self.optima),
                "optimum": None if self.optimum is None else str(self.optimum)}


def audit(before, after, step):
    claim, lift = step["preserve"], step["lift"]
    if claim not in CLAIMS or not isinstance(lift, dict) or lift.keys() != before.names:
        raise ValueError("expected a preservation claim and a lift for every previous variable")
    inverse = {name: affine(lift[name], after.names) for name in before.names}
    image = set()
    first_error = None
    for key, value in after.feasible.items():
        small = after.point(key)
        x = {name: f(small) for name, f in inverse.items()}
        reason = before.failure(x)
        cost = before.cost(x)
        if not reason and cost != value:
            reason = "objective mismatch"
        if not reason:
            image.add(tuple(x.values()))
        elif first_error is None:
            first_error = {"reason": reason, "reduced": small, "lifted": {k: str(v) for k, v in x.items()},
                           "previous_cost": str(cost), "reduced_cost": str(value)}
    missing = before.feasible.keys() - image
    lost = before.optima - image
    equal = before.optimum == after.optimum
    ok = first_error is None and equal and (not missing if claim == "all_feasible" else
                                           not lost if claim == "all_optima" else True)
    return {"id": step["id"], "preserve": claim, "pass": ok, "after": after.summary(),
            "first_bad_lift": first_error, "equal_optimum": equal,
            "missing_points": len(missing), "missing_optima": len(lost),
            "first_missing": before.point(min(lost or missing)) if missing else None}


def check(data, budget):
    fields(data, ("sense", "original", "steps"))
    sense = data["sense"]
    if sense not in ("min", "max") or not isinstance(data["steps"], list) or not data["steps"]:
        raise ValueError("expected min/max and nonempty steps")
    model = Model(data["original"], sense, budget)
    result = {"original": model.summary(), "steps": [], "first_failure": None}
    seen = set()
    for step in data["steps"]:
        fields(step, ("id", "preserve", "model", "lift"))
        key = identifier(step["id"])
        if key in seen:
            raise ValueError(f"duplicate step {key}")
        seen.add(key)
        budget -= model.size
        reduced = Model(step["model"], sense, budget)
        report = audit(model, reduced, step)
        result["steps"].append(report)
        if not report["pass"] and result["first_failure"] is None:
            result["first_failure"] = key
        model = reduced
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    parser.add_argument("--max-points", type=int, default=100000,
                        help="total assignment budget across snapshots, default 100000")
    args = parser.parse_args()
    try:
        data = json.loads(args.trace.read_text(encoding="utf-8-sig"), parse_float=Decimal,
                          parse_int=Decimal, parse_constant=bad_number, object_pairs_hook=unique_object)
        result = check(data, args.max_points)
    except (OSError, ValueError, InvalidOperation, ZeroDivisionError, OverflowError) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return int(result["first_failure"] is not None)


if __name__ == "__main__":
    sys.exit(main())
