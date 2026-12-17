"""Run a local, single-parameter SCIP comparison on linear LP or MPS files.

Requires PySCIPOpt. Reads .gz through Python, checks original-space incumbents,
and hands a complete paired schedule to compare_runs. See references/pairs.md.
"""
import argparse
import csv
from fractions import Fraction
import gzip
import hashlib
import json
import math
from pathlib import Path
import platform
import sys
from tempfile import TemporaryDirectory
from time import perf_counter_ns

import compare_runs as comparison


def save(path, data):
    with path.open("x", encoding="utf-8") as f:
        json.dump(data, f, allow_nan=False, indent=2)
        f.write("\n")


def write_csv(path, columns, rows):
    with path.open("x", encoding="utf-8", newline="") as f:
        out = csv.DictWriter(f, columns)
        out.writeheader()
        out.writerows(rows)


def snapshot(paths, tmp):
    """Read each input once and use that exact uncompressed payload in both arms."""
    files = {}
    for i, path in enumerate(paths):
        zipped = path.suffix.lower() == ".gz"
        file = path.with_suffix("") if zipped else path
        ext, name = file.suffix.lower(), file.stem
        if ext not in {".lp", ".mps"} or not name or name != name.strip():
            raise ValueError(f"{path}: expected a named .lp or .mps, optionally .gz")
        if name in files:
            raise ValueError(f"duplicate instance name {name!r}")
        digest = hashlib.sha256()
        copy = tmp / (str(i) + ext)
        with (gzip.open(path, "rb") if zipped else path.open("rb")) as src, copy.open("xb") as dst:
            while data := src.read(1024 * 1024):
                digest.update(data)
                dst.write(data)
        files[name] = (copy, {"file": path.name, "sha256_uncompressed": digest.hexdigest()})
    return files


def capture(model):
    """Freeze original linear data before presolve. Never interpret transformed names."""
    variables = model.getVars(transformed=False)
    specs = {}
    for x in variables:
        kind = x.vtype()
        if kind not in {"BINARY", "INTEGER", "CONTINUOUS"} or x.name in specs:
            raise ValueError(f"{x.name}: unsupported type {kind} or duplicate variable name")
        lb, ub = x.getLbOriginal(), x.getUbOriginal()
        specs[x.name] = (kind, None if model.isInfinity(-lb) else lb,
                         None if model.isInfinity(ub) else ub, x.getObj())
    rows = []
    for c in model.getConss(transformed=False):
        if c.getConshdlrName() != "linear":
            raise ValueError(f"{c.name}: unsupported constraint type {c.getConshdlrName()}")
        xs, coeffs = model.getConsVars(c), model.getConsVals(c)
        terms = [(x.name, a) for x, a in zip(xs, coeffs, strict=True)]
        lhs, rhs = model.getLhs(c), model.getRhs(c)
        rows.append((c.name, None if model.isInfinity(-lhs) else lhs,
                     None if model.isInfinity(rhs) else rhs, terms))
    return variables, specs, rows, model.getObjoffset(original=True)


def outside(x, lower, upper):
    return max(0, Fraction(lower) - x if lower is not None else 0,
               x - Fraction(upper) if upper is not None else 0)


def check_point(specs, rows, offset, point, objective, tol):
    """Exact operations on the binary floats provided by the reader, outside solve time."""
    if point.keys() != specs.keys():
        raise ValueError("incomplete or foreign incumbent")
    values = {k: Fraction(v) for k, v in point.items()}
    limit = Fraction(tol)
    total = Fraction(offset)
    worst = Fraction(0)
    for name, (kind, lo, hi, coefficient) in specs.items():
        x = values[name]
        violation = outside(x, lo, hi)
        if kind != "CONTINUOUS":
            violation = max(violation, abs(x - round(x)))
        if violation > limit:
            raise ValueError(f"{name}: bound or integrality violation {float(violation):.10g}")
        worst = max(worst, violation)
        total += Fraction(coefficient) * x
    for name, lhs, rhs, terms in rows:
        activity = sum((Fraction(a) * values[k] for k, a in terms), Fraction(0))
        violation = outside(activity, lhs, rhs)
        if violation > limit:
            raise ValueError(f"row {name}: activity {float(activity):.15g} outside [{lhs}, {rhs}]"
                             f" by {float(violation):.10g}")
        worst = max(worst, violation)
    obj_error = abs(total - Fraction(objective))
    if obj_error > max(limit, Fraction("1e-9") * max(abs(total), abs(Fraction(objective)))):
        raise ValueError(f"original objective {float(total):.15g} differs from {objective}")
    return {"max_primal_violation": float(worst), "objective_error": float(obj_error),
            "recomputed_objective": float(total)}


def test_setting(model, key, raw):
    sections = {"separating", "branching", "heuristics", "presolving", "propagating",
                "conflict", "cutselection", "nodeselection"}
    if key.split("/")[0] not in sections or key not in model.getParams():
        raise ValueError(f"unknown or unsupported component parameter {key!r}")
    initial = model.getParam(key)
    candidate = json.loads(raw)
    if type(initial) is float and type(candidate) is int:
        candidate = float(candidate)
    if (type(candidate) not in {int, bool, float} or type(candidate) != type(initial)
            or not math.isfinite(candidate) or candidate == initial):
        raise ValueError(f"{key}: give a different finite {type(initial).__name__} (default {initial})")
    model.setParam(key, candidate)
    if model.getParam(key) != candidate:
        raise ValueError("requested parameter was not applied exactly")
    return initial, candidate

def save_statistics(model, out, serial, result):
    """Keep native statistics. Missing version-specific fields stay blank."""
    path = out / f"stats-{serial:04d}.json"
    model.writeStatisticsJson(str(path))
    data = json.loads(path.read_text(encoding="utf-8"))
    root = data.get("root", {})
    strong = data.get("lp", {}).get("strongbranch_lp", {})
    return {**{k: result[k] for k in comparison.KEY}, "statistics": path.name,
            "first_lp_iterations": root.get("first_lp_iterations"),
            "final_root_iterations": root.get("final_root_iterations"),
            "strongbranch_calls": strong.get("calls"),
            "strongbranch_iterations": strong.get("iterations")}


def solve(scip, file, key, fixed, setting, out, serial, counters):
    name, seed, arm = key
    model = scip.Model()
    model.hideOutput()
    for k, value in {**fixed, "randomization/randomseedshift": seed}.items():
        model.setParam(k, value)
        if model.getParam(k) != value:
            raise ValueError(f"{k} was not applied as requested")
    model.readProblem(str(file))
    # SCIP 10.0.2 can embed the LP file path unescaped in statistics JSON on Windows.
    # Use the same temporary label in each arm. Real keys remain in the schedule.
    problem = model.getProbName()
    if problem != json.dumps(problem, ensure_ascii=False)[1:-1] or problem == str(file):
        model.setProbName("paired_model_" + file.stem)
    variables, specs, rows, offset = capture(model)
    before = model.getParams()
    option, initial, candidate = setting
    if before[option] != initial:
        raise ValueError(f"{option}: baseline changed before optimization")
    if arm == "test":
        model.setParam(option, candidate)
        if model.getParams() != {**before, option: candidate}:
            raise ValueError(f"{option}: unexpected simultaneous parameter change")
    sense = {"minimize": "min", "maximize": "max"}[model.getObjectiveSense()]
    started = perf_counter_ns()
    model.optimize()
    t = (perf_counter_ns() - started) / 1_000_000_000
    status = str(model.getStatus())
    result = dict(instance=name, seed=seed, arm=arm, limit_s=fixed["limits/time"],
                  status=status, seconds=t, nodes=model.getNTotalNodes(), sense=sense,
                  lp_iterations=model.getNLPIterations(), primal=None, dual=None, check="none")
    record = {"run": result.copy(), "original_offset": offset, "scip_seconds": model.getSolvingTime(),
              "variables": len(specs), "rows": len(rows)}
    try:
        if counters is not None:
            summary = save_statistics(model, out, serial, result)
            counters.append(summary)
            record["statistics"] = summary["statistics"]
        if status not in {"optimal", "timelimit"}:
            raise ValueError(f"unverified SCIP status {status!r}")
        result["status"] = "optimal" if status == "optimal" else "timeout"
        bound = model.getDualbound()
        if not math.isfinite(bound):
            raise ValueError("nonfinite dual bound")
        if not model.isInfinity(abs(bound)):
            result["dual"] = bound
        sol = model.getBestSol()
        if status == "optimal" and (sol is None or result["dual"] is None):
            raise ValueError("optimal run without point or bound")
        if sol is not None:
            primal = model.getSolObjVal(sol, original=True)
            point = {x.name: model.getSolVal(sol, x) for x in variables}
            record["solution"] = point
            record["reported_objective"] = primal
            record["screen"] = check_point(specs, rows, offset, point, primal, fixed["numerics/feastol"])
            result.update(primal=primal, check="ok")
        record["run"] = result
        if ((status == "timelimit" and t < result["limit_s"]) or
                (status == "optimal" and t > result["limit_s"])):
            raise ValueError(f"{status} at {t:g} external seconds conflicts with the time limit."
                             " Check both clocks in the attempt and rerun with a longer limit.")
    except Exception as exc:
        record["blocked"] = str(exc)
        raise
    finally:
        save(out / f"attempt-{serial:04d}.json", record)
    return result


def run(args):
    try:
        import pyscipopt as scip
    except ImportError as exc:
        raise ValueError("requires PySCIPOpt, tested with 6.3.0. See references/pairs.md") from exc
    seeds = [int(x) for x in args.seeds.split(",")]
    if len(set(seeds)) != len(seeds) or any(not 0 <= s <= 2147483647 for s in seeds):
        raise ValueError("seeds must be distinct nonnegative SCIP seed shifts up to 2147483647")
    if not 0 < args.seconds < 1e20:
        raise ValueError("give a positive finite time limit below SCIP infinity")
    out = args.out
    if out.exists():
        raise ValueError(f"choose a new output directory, {out} already exists")
    probe = scip.Model()
    probe.hideOutput()
    if args.stats and not hasattr(probe, "writeStatisticsJson"):
        raise ValueError("native JSON statistics unavailable on this build")
    setting = (args.param, *test_setting(probe, args.param, args.value))
    fixed = {"limits/time": args.seconds, "lp/threads": 1, "parallel/maxnthreads": 1,
             "timing/clocktype": 2, "timing/reading": False, "numerics/feastol": 1e-6}
    version = ".".join(map(str, (probe.getMajorVersion(), probe.getMinorVersion(),
                                 probe.getTechVersion())))
    with TemporaryDirectory(prefix="scip-pair-") as tmp:
        files = snapshot(args.models, Path(tmp))
        plan = [dict(instance=name, seed=seed) for name in files for seed in seeds]
        out.mkdir(parents=True)
        write_csv(out / "schedule.csv", ("instance", "seed"), plan)
        save(out / "manifest.json", {
            "pyscipopt": scip.__version__, "scip": version, "python": platform.python_version(),
            "host": platform.platform(), "processor": platform.processor(),
            "inputs": {k: v[1] for k, v in files.items()}, "fixed": fixed,
            "randomization/randomseedshift": seeds, "parameter": setting[0],
            "base": setting[1], "test": setting[2], "order": "AB, BA alternating per pair",
            "native_statistics": args.stats,
            "seconds": "perf_counter_ns around optimize(), SCIP timer retained in attempt files",
            "screen": "original linear model as parsed by SCIP, independent arithmetic, no proof",
        })
        results = []
        counters = [] if args.stats else None
        for i, pair in enumerate(plan):
            name, seed = pair["instance"], pair["seed"]
            for arm in (("test", "base") if i % 2 else ("base", "test")):
                key = name, seed, arm
                try:
                    row = solve(scip, files[name][0], key, fixed, setting, out, len(results) + 1, counters)
                except Exception as exc:
                    raise ValueError(f"{key}: {exc}") from exc
                results.append(row)
        stage = Path(tmp) / "pairs.csv"
        fields = (*comparison.COLUMNS, "lp_iterations")
        write_csv(stage, fields, results)
        options = comparison.parse_args([str(stage), "--plan", str(out / "schedule.csv")])
        report = comparison.report(options)
        if counters:
            write_csv(out / "counters.csv", list(counters[0]), counters)
        write_csv(out / "runs.csv", fields, results)
        save(out / "summary.json", report)
        print(f"SCIP {version} | {args.param}: {setting[1]} -> {setting[2]} | {out}")
        print(comparison.brief(report))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("models", nargs="+", type=Path, help="local linear .lp/.mps[.gz] files")
    parser.add_argument("--out", type=Path, required=True, help="new directory, includes solution values")
    parser.add_argument("--param", required=True, help="one numeric or boolean component parameter")
    parser.add_argument("--value", required=True, help="new value as a number or true/false")
    parser.add_argument("--seeds", default="0,1", help="comma-separated seed shifts (default 0,1)")
    parser.add_argument("--seconds", default=30.0, type=float, help="wall seconds per solve (default 30)")
    parser.add_argument("--stats", action="store_true", help="save native SCIP JSON and counters.csv")
    args = parser.parse_args()
    try:
        run(args)
    except Exception as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
