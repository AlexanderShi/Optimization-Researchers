"""Compare matched baseline/candidate MILP runs. See references/measurements.md."""
import argparse
import csv
import json
import math
import sys
from collections import defaultdict
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from fractions import Fraction
from statistics import fmean

KEY = ("instance", "seed", "arm")
COLUMNS = KEY + ("limit_s", "status", "seconds", "nodes", "sense", "primal", "dual", "check")
ARMS = ("base", "test")


def table(path, required, key_fields=KEY):
    with open(path, encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream, strict=True)
        fields = rows.fieldnames or []
        if len(fields) != len(set(fields)) or not set(required) <= set(fields):
            raise ValueError(f"{path}: expected unique headers including {', '.join(required)}")
        for row in rows:
            if None in row or None in row.values():
                raise ValueError(f"{path}:{rows.line_num}: wrong number of columns")
            row = {k: v.strip() for k, v in row.items()}
            key = tuple(row[k] for k in key_fields)
            if not all(key) or ("arm" in key_fields and row["arm"] not in ARMS):
                raise ValueError(f"{path}:{rows.line_num}: invalid run key {key}")
            yield key, row


def number(value):
    v = float(value)
    if not math.isfinite(v):
        raise ValueError(f"nonfinite measurement {value!r}")
    return v


def objective(text):
    # Keep distinct integer objectives distinct even above 2**53.
    try:
        d = Decimal(text)
    except InvalidOperation as exc:
        raise ValueError(f"invalid decimal {text!r}") from exc
    if not d.is_finite() or abs(d.adjusted()) > 10000:
        raise ValueError(f"unsupported objective {text!r}")
    return Fraction(d)


def count(value):
    v = int(value)
    if v < 0:
        raise ValueError(f"negative counter {value}")
    return v


@dataclass
class Run:
    key: tuple
    group: str
    limit: float
    solved: bool
    time: float
    nodes: int
    sense: str
    primal: Fraction | None
    dual: Fraction | None
    iterations: int | None
    fair: int | None
    reference: Fraction | None
    integral: float | None = None
    first: float | None = None
    confined: float | None = None


def parse(key, row, args):
    status = row["status"]
    if status not in {"optimal", "infeasible", "timeout"}:
        raise ValueError(f"unsupported status {status!r}")
    solved = status != "timeout"
    sense = row["sense"]
    if sense not in {"min", "max"}:
        raise ValueError("expected min or max")
    p, d = (objective(row[c]) if row[c] else None for c in ("primal", "dual"))
    if status == "optimal" and p is None:
        raise ValueError("optimum missing")
    if status == "infeasible" and (p is not None or d is not None):
        raise ValueError("infeasible run with numeric bounds")
    expected = "ok" if solved or p is not None else "none"
    if row["check"] != expected:
        raise ValueError(f"check={row['check']!r}, expected {expected} after independent validation")
    limit, elapsed = number(row["limit_s"]), number(row["seconds"])
    if limit <= 0 or elapsed < 0 or (solved and elapsed > limit) or (not solved and elapsed < limit):
        raise ValueError("invalid limit, early stop recorded as timeout or solve outside budget")
    nodes = count(row["nodes"])
    fair = None
    if args.sb_mode:
        # Binary strong branching only, current-node or single-child implementation.
        fair = (nodes + 2 * count(row["sb_cutoffs"])
                + (2 if args.sb_mode == "current" else 1) * count(row["sb_reductions"]))
    iters = count(row["lp_iterations"]) if "lp_iterations" in row else None
    ref = objective(row["reference"]) if args.traces else None
    group = row.get("group", "all")
    if not group:
        raise ValueError("blank group")
    return Run(key, group, limit, solved, elapsed if solved else limit,
               nodes, sense, p, d, iters, fair, ref)


def close(a, b, args):
    return abs(a - b) <= max(args.atol, args.rtol * max(abs(a), abs(b)))


def validate_model(name, runs, args):
    """Any checked incumbent constrains every arm and seed on this same model."""
    if len({(r.sense, r.group, r.reference) for r in runs}) != 1:
        raise ValueError(f"{name}: sense, group or reference changed")
    if any(r.solved and r.primal is None for r in runs):
        if args.traces or any(r.primal is not None for r in runs):
            raise ValueError(f"{name}: infeasible verdict conflicts with a feasible point or reference")
    sign = 1 if runs[0].sense == "min" else -1
    primals = [(sign*r.primal, r.key) for r in runs if r.primal is not None]
    bounds = [(sign*r.dual, r.key) for r in runs if r.dual is not None]
    for r in runs:
        if r.solved and r.primal is not None:
            bounds.append((sign*r.primal, r.key))
            if r.dual is not None and not close(r.primal, r.dual, args):
                raise ValueError(f"{r.key}: optimal status with open bound gap")
    if args.traces:
        ref = sign * runs[0].reference
        if primals and min(primals)[0] < ref:
            raise ValueError(f"{name}: stale reference, rescore every trace")
        primals.append((ref, (name, "reference")))
    if primals and bounds:
        (p, pk), (d, dk) = min(primals), max(bounds)
        if d > p and not close(d, p, args):
            raise ValueError(f"{name}: bound from {dk} contradicts incumbent from {pk}")


def matched(args):
    required = COLUMNS
    if args.traces:
        required += ("reference",)
    if args.sb_mode:
        required += ("sb_cutoffs", "sb_reductions")
    runs = {}
    by_model = defaultdict(list)
    for key, row in table(args.runs, required):
        if key in runs:
            raise ValueError(f"duplicate {key}")
        try:
            runs[key] = parse(key, row, args)
        except ValueError as exc:
            raise ValueError(f"{key}: {exc}") from exc
        by_model[key[0]].append(runs[key])
    if not runs or len({r.limit for r in runs.values()}) != 1:
        raise ValueError("need nonempty runs at one common limit")
    if args.plan:
        scheduled = set()
        for key, _ in table(args.plan, KEY[:2], KEY[:2]):
            if key in scheduled:
                raise ValueError(f"duplicate planned pair {key}")
            scheduled.add(key)
        extra = {k[:2] for k in runs} - scheduled
        if extra:
            raise ValueError(f"unplanned pair {min(extra)}")
    else:
        seeds = {key[1] for key in runs}
        scheduled = {(name, seed) for name in by_model for seed in seeds}
    pairs = []
    for name, seed in sorted(scheduled):
        for arm in ARMS:
            if (name, seed, arm) not in runs:
                raise ValueError(f"missing {name}, seed {seed}, arm {arm}")
        pairs.append(tuple(runs[name, seed, arm] for arm in ARMS))
    for name, subset in by_model.items():
        validate_model(name, subset, args)
    if args.traces:
        score_traces(args, runs)
    return pairs


def primal_gap(p, ref):
    if p is None or (p < 0 < ref) or (ref < 0 < p):
        return 1.0
    return 0.0 if p == ref else float(abs(p - ref) / max(abs(p), abs(ref)))


def score_traces(args, runs):
    events = defaultdict(list)
    decay = math.log(args.terminal_importance) if args.terminal_importance is not None else None
    for key, row in table(args.traces, KEY + ("seconds", "primal")):
        if key not in runs:
            raise ValueError(f"unknown trace {key}")
        events[key].append((number(row["seconds"]), objective(row["primal"])))
    for k, r in runs.items():
        t, p, area = 0, None, 0
        weighted = []

        def charge(end):
            amount = (end - t) * primal_gap(p, r.reference)
            if decay is not None:
                # Mean exponential weight on [t, end]. Keep narrow intervals accurate.
                change = decay * ((end - t) / r.limit)
                scale = math.expm1(change) / change if change else 1.0
                weighted.append(amount * math.exp(decay * (t / r.limit)) * scale)
            return amount

        for when, obj in events[k]:
            if not t <= when <= r.time:
                raise ValueError(f"{k}: unordered or out-of-budget trace")
            if p is None:
                r.first = when
            elif (obj > p if r.sense == "min" else obj < p):
                raise ValueError(f"{k}: worsening incumbent")
            area += charge(when)
            t, p = when, obj
        # A trace must describe the same value, not just be within comparison
        # tolerance. Near zero even a tiny mismatch can change the gap by one.
        if p != r.primal:
            raise ValueError(f"{k}: final incumbent and trace disagree")
        r.integral = area + charge(r.limit)
        if decay is not None:
            r.confined = math.fsum(weighted)


def sgm(values, shift):
    if not values:
        return None
    return shift * math.expm1(fmean(math.log1p(v / shift) for v in values))


def metric(pairs, field, shift):
    base, test = (sgm([getattr(pair[i], field) for pair in pairs], shift) for i in (0, 1))
    return {"n": len(pairs), "base": base, "test": test,
            "test_over_base": test / base if base else None}


def summary(pairs, args):
    both = [(a, b) for a, b in pairs if a.solved and b.solved]
    # Compare decimal readings at inclusive boundaries, e.g. 100 -> 110 s.
    times = [(Decimal(str(a.time)), Decimal(str(b.time))) for a, b in pairs if a.time]
    result = {
        "pairs": len(pairs),
        "base_only": sum(a.solved and not b.solved for a, b in pairs),
        "test_only": sum(b.solved and not a.solved for a, b in pairs),
        "double_timeout": sum(not a.solved and not b.solved for a, b in pairs),
        "faster_10pct": sum(10*b <= 9*a for a, b in times),
        "slower_10pct": sum(10*b >= 11*a for a, b in times),
        "capped_s": metric(pairs, "time", args.time_shift),
        "common_s": metric(both, "time", args.time_shift),
        "common_nodes": metric(both, "nodes", args.node_shift),
    }
    if args.sb_mode:
        result["common_fair_nodes"] = metric(both, "fair", args.node_shift)
    if args.traces and pairs:
        for i, arm in enumerate(ARMS):
            rows = [p[i] for p in pairs]
            result[arm + "_primal"] = {
                "no_solution": sum(r.first is None for r in rows),
                "mean_first_capped_s": fmean(r.limit if r.first is None else r.first for r in rows),
                "mean_integral_s": fmean(r.integral for r in rows),
            }
            if args.terminal_importance is not None:
                result[arm + "_primal"]["mean_confined_integral_s"] = fmean(r.confined for r in rows)
    return result


def report(args):
    if args.terminal_importance is not None and (not args.traces or not 0 < args.terminal_importance < 1):
        raise ValueError("--terminal-importance requires --traces and a value strictly between 0 and 1")
    if not (args.time_shift > 0 and args.node_shift > 0 and args.atol >= 0 and 0 <= args.rtol < 1):
        raise ValueError("need positive shifts, atol >= 0 and 0 <= rtol < 1")
    pairs = matched(args)
    output = {
        "status": "descriptive_only",
        "coverage": "matched_plan" if args.plan else "observed_grid_only",
        "limit_s": pairs[0][0].limit,
        "time_shift_s": args.time_shift,
        "node_shift": args.node_shift,
        "sb_mode": args.sb_mode,
        "atol": float(args.atol),
        "rtol": float(args.rtol),
        "all": summary(pairs, args),
        "one_solved_by_slower_s": {},
        "by_seed": {},
        "by_group": {},
        "lost_solves": [a.key[:2] for a, b in pairs if a.solved and not b.solved],
        "gained_solves": [b.key[:2] for a, b in pairs if b.solved and not a.solved],
        "unsolved_both": [a.key[:2] for a, b in pairs if not a.solved and not b.solved],
    }
    if args.terminal_importance is not None:
        output["terminal_importance"] = args.terminal_importance
    # A shifted mean and time spent on the whole workload answer different questions.
    totals = [math.fsum(r[i].time for r in pairs) for i in (0, 1)]
    output["total_capped_s"] = dict(zip(ARMS, totals))
    output["zero_time_runs"] = [r.key for pair in pairs for r in pair if r.time == 0]
    output["by_instance"] = {}
    for threshold in (0, 1, 10, 100, 1000):
        subset = [(a, b) for a, b in pairs
                  if (a.solved or b.solved) and max(a.time, b.time) >= threshold]
        if subset:
            output["one_solved_by_slower_s"][str(threshold)] = summary(subset, args)
    for label, group in (("by_group", lambda r: r.group), ("by_seed", lambda r: r.key[1]),
                         ("by_instance", lambda r: r.key[0])):
        groups = defaultdict(list)
        for pair in pairs:
            groups[group(pair[0])].append(pair)
        for key in sorted(groups):
            output[label][key] = summary(groups[key], args)
    if pairs[0][0].iterations is not None:
        for changed, label in ((True, "lp_iterations_changed"), (False, "lp_iterations_same")):
            output[label] = summary([(a, b) for a, b in pairs
                                     if (a.iterations != b.iterations) == changed], args)
    return output


def brief(report):
    def fmt(n):
        return "n/a" if n is None else f"{n:.4g}"

    lines = [f"Descriptive only | {report['coverage']} | limit {fmt(report['limit_s'])} s"
             f" | time shift {fmt(report['time_shift_s'])} s | node shift {fmt(report['node_shift'])}"]
    if report["coverage"] == "observed_grid_only":
        lines.append("No schedule: a whole model or seed could be missing.")
    for tag in ("lost_solves", "gained_solves", "unsolved_both"):
        lines.append(f"{tag} = {json.dumps(report[tag], ensure_ascii=True)}")
    lines.append("Capped seconds (shifted geometric means). Ratio = test / base.")
    lines.append(f"{'subset':<20} {'pairs':>6} {'lost':>6} {'gained':>6} {'bothTO':>6}"
                 f" {'base':>10} {'test':>10} {'ratio':>10}")
    groups = [("all", report["all"])]
    for kind, prefix in (("by_group", "group "), ("by_seed", "seed "),
                         ("one_solved_by_slower_s", "1+ solved, >= ")):
        for key, row in report[kind].items():
            label = key + "s" if kind == "one_solved_by_slower_s" else json.dumps(key)
            groups.append((prefix + label, row))
    for field in ("lp_iterations_changed", "lp_iterations_same"):
        if field in report:
            groups.append((field.replace("lp_iterations_", "LP iters "), report[field]))
    for name, row in groups:
        metric = row["capped_s"]
        lines.append(f"{name:<20} {row['pairs']:>6} {row['base_only']:>6} {row['test_only']:>6}"
                     f" {row['double_timeout']:>6} {fmt(metric['base']):>10} {fmt(metric['test']):>10}"
                     f" {fmt(metric['test_over_base']):>10}")
    all_rows = report["all"]
    totals = report["total_capped_s"]
    lines.append(f"Total capped seconds: {fmt(totals['base'])} -> {fmt(totals['test'])}")
    if report["zero_time_runs"]:
        lines.append(f"Check timer resolution: {len(report['zero_time_runs'])} run(s) logged zero seconds.")
    def direction(metric):
        b, t = metric["base"], metric["test"]
        if b is None or t is None or math.isclose(b, t, rel_tol=1e-12):
            return 0
        return 1 if t > b else -1

    trend = direction(all_rows["capped_s"])
    if trend and direction(totals) == -trend:
        lines.append("Time trade-off: the total and the shifted mean move in opposite directions.")
    for bucket, label in (("by_instance", "instance"), ("by_group", "group"), ("by_seed", "seed")):
        contrary = [k for k, v in report[bucket].items()
                    if trend and direction(v["capped_s"]) == -trend]
        if contrary:
            lines.append(f"Opposite to the overall shifted mean by {label} ({len(contrary)}): "
                         + json.dumps(contrary[:5]) + (" ..." if len(contrary) > 5 else ""))
    for field in ("common_s", "common_nodes", "common_fair_nodes"):
        if field in all_rows:
            m = all_rows[field]
            lines.append(f"{field} (n={m['n']}): {fmt(m['base'])} -> {fmt(m['test'])}"
                         f" | ratio {fmt(m['test_over_base'])}")
    for arm in ARMS:
        if arm + "_primal" in all_rows:
            p = all_rows[arm + "_primal"]
            lines.append(f"{arm}: mean integral {fmt(p['mean_integral_s'])} s,"
                         f" mean first (capped) {fmt(p['mean_first_capped_s'])} s,"
                         f" no solution {p['no_solution']}")
            if "terminal_importance" in report:
                lines.append(f"{arm}: mean confined integral {fmt(p['mean_confined_integral_s'])} s"
                             f" (terminal importance {report['terminal_importance']})")
    if "terminal_importance" in report:
        plain, weighted = (direction({arm: all_rows[arm + "_primal"][field] for arm in ARMS})
                           for field in ("mean_integral_s", "mean_confined_integral_s"))
        if plain and plain == -weighted:
            lines.append("Primal integral ranking reverses under the chosen time weights.")
    return "\n".join(lines)


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", help="CSV with one row per instance, seed and arm (base/test)")
    parser.add_argument("--brief", action="store_true", help="print a readable summary instead of JSON")
    parser.add_argument("--plan", help="independent planned instance,seed CSV, one row per pair")
    parser.add_argument("--traces", help="CSV of incumbent events, requires reference in runs")
    parser.add_argument("--terminal-importance", type=number,
                        help="also integrate gap with exponential weight ending at this fraction (0 to 1 exclusive)")
    parser.add_argument("--sb-mode", choices=["current", "child"],
                        help="isolated binary strong branching with explicit reduction counters")
    parser.add_argument("--time-shift", type=number, default=1)
    parser.add_argument("--node-shift", type=number, default=100)
    parser.add_argument("--atol", type=objective, default="1e-6")
    parser.add_argument("--rtol", type=objective, default="1e-9")
    return parser.parse_args(argv)


def main():
    args = parse_args()
    try:
        data = report(args)
        result = json.dumps(data, ensure_ascii=True, allow_nan=False, indent=2)
        if args.brief:
            result = brief(data)
    except (OSError, csv.Error, ValueError, OverflowError) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
