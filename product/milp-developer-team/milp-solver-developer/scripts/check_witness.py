"""Find the first replayed inequality that excludes an exact MILP witness.

Only for original-space, feasible-set preserving rows. See references/witness.md.
Exit 0 if this witness survives, 1 for an exclusion, 2 for an invalid replay.
"""
import argparse
from decimal import Decimal, InvalidOperation
from fractions import Fraction
import json
from pathlib import Path
import sys


def unique_object(items):
    data = {}
    for name, value in items:
        if name in data:
            raise ValueError(f"duplicate JSON key {name!r}")
        data[name] = value
    return data


def bad_number(value):
    raise ValueError(f"invalid number {value!r}")


def rational(value):
    if isinstance(value, str) and "/" in value:
        n, d = value.split("/")
        return Fraction(int(n), int(d))
    if not isinstance(value, (str, Decimal)):
        return bad_number(value)
    d = Decimal(value)
    if not d.is_finite() or abs(d.adjusted()) > 10000:
        return bad_number(value)
    return Fraction(d)


def fields(item, required, optional=()):
    if not isinstance(item, dict):
        raise ValueError("expected an object")
    missing = set(required) - item.keys()
    extra = item.keys() - set(required) - set(optional)
    if missing or extra:
        raise ValueError(f"missing keys {sorted(missing)}, unexpected keys {sorted(extra)}")


def identifier(name):
    if not isinstance(name, str) or not name.strip() or name.strip() != name:
        raise ValueError(f"invalid name {name!r}")
    return name


def point(variables):
    if not isinstance(variables, dict) or not variables:
        raise ValueError("expected named variables with values and domains")
    result = {}
    for name, data in variables.items():
        identifier(name)
        fields(data, ("type", "lb", "ub", "value"))
        kind = data["type"]
        if kind not in ("B", "I", "C"):
            raise ValueError(f"{name}: unknown domain {kind}")
        v = rational(data["value"])
        if kind != "C" and v.denominator != 1:
            raise ValueError(f"{name}: nonintegral witness {v}")
        if kind == "B" and v not in (0, 1):
            raise ValueError(f"{name}: nonbinary witness {v}")
        if ((data["lb"] is not None and v < rational(data["lb"]))
                or (data["ub"] is not None and v > rational(data["ub"]))):
            raise ValueError(f"{name}: {v} outside original bounds")
        result[name] = v
    return result


def activity(coefficients, x):
    if not isinstance(coefficients, dict):
        raise ValueError("expected a coefficient object")
    value = Fraction(0)
    for name, a in coefficients.items():
        if name not in x:
            raise ValueError(f"unknown variable {name!r}")
        value += rational(a) * x[name]
    return value


def evaluate(row, x):
    fields(row, ("a",), ("lhs", "rhs"))
    left, right = (rational(row[k]) if k in row else None for k in ("lhs", "rhs"))
    if left is None and right is None:
        raise ValueError("row has no side")
    if left is not None and right is not None and left > right:
        raise ValueError(f"reversed row interval [{left}, {right}]")
    value = activity(row["a"], x)
    if left is not None and value < left:
        return value, "lhs", left, left - value
    if right is not None and value > right:
        return value, "rhs", right, value - right
    return None


def check(data, tol):
    fields(data, ("variables", "objective", "rows", "events"))
    if tol < 0:
        raise ValueError("row tolerance must be nonnegative")
    x = point(data["variables"])
    obj = data["objective"]
    fields(obj, ("sense", "a", "offset", "value"))
    if obj["sense"] not in ("min", "max"):
        raise ValueError("expected min or max")
    cost = activity(obj["a"], x) + rational(obj["offset"])
    if cost != rational(obj["value"]):
        raise ValueError(f"original objective mismatch, recomputed {cost}")
    if not isinstance(data["rows"], dict):
        raise ValueError("expected named original rows")
    for name, row in data["rows"].items():
        identifier(name)
        violation = evaluate(row, x)
        if violation:
            raise ValueError(f"original row {name!r} violated by {violation[3]}")
    events = data["events"]
    if not isinstance(events, list) or not events:
        raise ValueError("expected a nonempty ordered event list")
    seen, skipped, applicable = set(), [], 0
    first = above = None
    for number, event in enumerate(events, 1):
        fields(event, ("id", "scope", "premises", "row"))
        name = identifier(event["id"])
        if name in seen:
            raise ValueError(f"duplicate event {name}")
        seen.add(name)
        scope, premises = event["scope"], event["premises"]
        if scope not in ("local", "global") or not isinstance(premises, dict):
            raise ValueError(f"{name}: expected local/global and named premises")
        if scope == "local" and not premises:
            raise ValueError(f"{name}: missing local scope")
        outside = []
        for k, row in premises.items():
            identifier(k)
            if evaluate(row, x):
                outside.append(k)
        # Validate all rows, even inapplicable ones and the suffix after a failure.
        violation = evaluate(event["row"], x)
        if scope == "local" and outside:
            skipped.append(name)
            continue
        applicable += 1
        if violation:
            value, side, bound, amount = violation
            conflict = {"event": number, "id": name, "scope": scope, "activity": str(value),
                        "side": side, "bound": str(bound), "violation": str(amount),
                        "outside_premises": outside}
            if first is None:
                first = conflict
            if amount > tol and above is None:
                above = conflict
    return {"result": "excluded" if first else "no_exclusion_of_this_witness",
            "sense": obj["sense"], "original_objective": str(cost), "events": len(events),
            "applicable": applicable, "outside_local_scope": skipped,
            "first_exact": first, "row_tolerance": str(tol), "first_above_tolerance": above}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("replay", type=Path, help="original-space JSON as in assets/witness.json")
    parser.add_argument("--row-tolerance", default="0", help="additional absolute screen, exact result unchanged")
    args = parser.parse_args()
    try:
        data = json.loads(args.replay.read_text(encoding="utf-8-sig"), parse_float=Decimal,
                          parse_int=Decimal, parse_constant=bad_number, object_pairs_hook=unique_object)
        result = check(data, rational(args.row_tolerance))
    except (OSError, ValueError, ZeroDivisionError, InvalidOperation, OverflowError) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 1 if result["first_exact"] else 0


if __name__ == "__main__":
    sys.exit(main())
