"""Replay a nonnegative row aggregation in multiple node boxes. See references/dual-proof.md."""
import argparse
from decimal import Decimal, InvalidOperation
from fractions import Fraction
import json
from pathlib import Path
import sys

from check_witness import bad_number, fields, identifier, rational, unique_object


def box(raw):
    if not isinstance(raw, dict):
        raise ValueError("expected a map of variables to intervals")
    result = {}
    for name, interval in raw.items():
        if not isinstance(interval, list) or len(interval) != 2:
            raise ValueError(f"{name}: expected [lb, ub]")
        lb, ub = (None if x is None else rational(x) for x in interval)
        if lb is not None and ub is not None and lb > ub:
            raise ValueError(f"{name}: empty interval")
        result[identifier(name)] = lb, ub
    return result


def node_path(raw):
    if not isinstance(raw, list):
        raise ValueError("expected a path of branch labels")
    return tuple(identifier(label) for label in raw)


def coefficients(raw, variables, scale):
    if not isinstance(raw, dict) or raw.keys() - variables.keys():
        raise ValueError("missing coefficient map or unknown column")
    return {k: scale * rational(v) for k, v in raw.items()}


def make_terms(rows, weights, variables):
    if not isinstance(rows, dict) or not isinstance(weights, dict) or rows.keys() != weights.keys():
        raise ValueError("supply one multiplier per named source row")
    terms = {}
    for key, row in rows.items():
        identifier(key)
        fields(row, ("path", "a", "side", "b"))
        if row["side"] not in ("<=", ">="):
            raise ValueError(f"{key}: choose one finite side")
        weight = rational(weights[key])
        if weight < 0:
            raise ValueError(f"{key}: negative weight on an oriented inequality")
        scale = weight if row["side"] == "<=" else -weight
        a = coefficients(row["a"], variables, scale)
        b = scale * rational(row["b"])
        path = node_path(row["path"])
        if weight:
            terms[key] = path, a, b
    paths = [p for p, _, _ in terms.values()]
    deepest = max(paths, key=len, default=())
    if any(deepest[:len(p)] != p for p in paths):
        raise ValueError("source rows belong to incompatible subtrees")
    return terms, deepest


def objective(raw, variables):
    fields(raw, ("sense", "a", "offset", "limit", "weight"))
    weight = rational(raw["weight"])
    if weight <= 0 or raw["sense"] not in ("min", "max"):
        raise ValueError("expected min/max and a positive cutoff weight")
    scale = weight if raw["sense"] == "min" else -weight
    return (coefficients(raw["a"], variables, scale), scale,
            rational(raw["offset"]), rational(raw["limit"]))


def aggregate(rows, bounds):
    # All input is oriented <=. An impossible minimum activity needs no LP solve.
    a = {}
    rhs = Fraction(0)
    for coeffs, b in rows:
        rhs += b
        for k, v in coeffs.items():
            a[k] = a.get(k, 0) + v
    a = {k: v for k, v in a.items() if v}
    at = {k: bounds[k][0 if v > 0 else 1] for k, v in a.items()}
    missing = [k for k, x in at.items() if x is None]
    minimum = None if missing else sum((a[k] * x for k, x in at.items()), Fraction())
    return {"a": {k: str(v) for k, v in a.items()}, "rhs": str(rhs),
            "unbounded_terms": missing, "min_activity": None if missing else str(minimum),
            "margin": None if missing else str(minimum - rhs),
            "contradiction": minimum is not None and minimum > rhs}


def replay(data):
    fields(data, ("variables", "rows", "weights", "targets"), ("cutoff",))
    variables = box(data["variables"])
    terms, deepest = make_terms(data["rows"], data["weights"], variables)
    cutoff = objective(data["cutoff"], variables) if "cutoff" in data else None
    if not variables or (not terms and not cutoff):
        raise ValueError("expected variables and a nonzero proof")
    if not isinstance(data["targets"], list) or not data["targets"]:
        raise ValueError("expected a nonempty list of targets")
    results = {}
    for target in data["targets"]:
        fields(target, ("id", "path", "bounds"), ("limit",) if cutoff else ())
        name = identifier(target["id"])
        if name in results:
            raise ValueError(f"duplicate target {name}")
        path = node_path(target["path"])
        bounds = variables.copy()
        for k, (lb, ub) in box(target["bounds"]).items():
            if k not in bounds:
                raise ValueError(f"{name}: unknown column {k}")
            lo, hi = bounds[k]
            if ((lo is not None and (lb is None or lb < lo))
                    or (hi is not None and (ub is None or ub > hi))):
                raise ValueError(f"{name}: target widens global bounds of {k}")
            bounds[k] = lb, ub
        dropped = [k for k, (p, _, _) in terms.items() if path[:len(p)] != p]
        kept = [(a, b) for k, (_, a, b) in terms.items() if k not in dropped]
        logged = [(a, b) for _, a, b in terms.values()]
        full = aggregate(kept, bounds)
        cutoff_ok = True
        if cutoff:
            a, scale, offset, old = cutoff
            logged.append((a, scale * (old - offset)))
            new = None if target.get("limit") is None else rational(target["limit"])
            cutoff_ok = new is not None and scale * (new - old) <= 0
            if new is not None:
                kept.append((a, scale * (new - offset)))
        current = aggregate(kept, bounds)
        results[name] = {
            "outside_rows": dropped, "cutoff_premise_holds": cutoff_ok,
            "as_logged": None if dropped or not cutoff_ok else aggregate(logged, bounds),
            "without_cutoff": full, "rebuilt": current,
            "conclusion": ("box_infeasible" if full["contradiction"] else
                           "cutoff_only" if current["contradiction"] else "unproved")}
    return {"required_path": deepest, "targets": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("replay", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.replay.read_text(encoding="utf-8-sig"), parse_float=Decimal,
                          parse_int=Decimal, parse_constant=bad_number, object_pairs_hook=unique_object)
        result = replay(data)
    except (OSError, ValueError, InvalidOperation, ZeroDivisionError, OverflowError) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0 if all(t["as_logged"] and t["as_logged"]["contradiction"]
                    for t in result["targets"].values()) else 1


if __name__ == "__main__":
    sys.exit(main())
