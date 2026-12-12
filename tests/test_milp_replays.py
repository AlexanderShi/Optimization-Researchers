"""End-to-end checks for presolve snapshots and LP infeasibility proofs."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1] / "product/milp-developer-team/milp-solver-developer"


class Replay(unittest.TestCase):
    def setUp(self):
        self.work = tempfile.TemporaryDirectory()
        self.addCleanup(self.work.cleanup)
        self.p = json.loads((SKILL / "assets/presolve.json").read_bytes())
        self.d = json.loads((SKILL / "assets/dual-proof.json").read_bytes())

    def run_case(self, name, data, code, *args):
        path = Path(self.work.name) / "case.json"
        path.write_text(data if isinstance(data, str) else json.dumps(data), encoding="utf-8")
        run = subprocess.run([sys.executable, SKILL / f"scripts/check_{name}.py", path, *args],
                             cwd=self.work.name, capture_output=True, text=True, timeout=12)
        self.assertEqual(run.returncode, code, run.stdout + run.stderr)
        if code == 2:
            self.assertFalse(run.stdout)
            self.assertIn("BLOCKED", run.stderr)
            return
        return json.loads(run.stdout)

    def test_optimum_tie(self):
        result = self.run_case("presolve", self.p, 1)
        self.assertEqual(result["first_failure"], "fix_z")
        self.assertTrue(result["steps"][0]["pass"])
        last = result["steps"][-1]
        self.assertTrue(last["equal_optimum"])
        self.assertEqual(last["missing_optima"], 1)
        self.assertEqual(last["first_missing"], {"y": 0, "z": 1})
        self.p["steps"][1]["preserve"] = "one_optimum"
        self.run_case("presolve", self.p, 0)

    def test_lost_nonoptimal_and_all_optima(self):
        step = self.p["steps"][0]
        self.p["steps"] = [step]
        step["model"]["variables"]["y"] = [0, 0]
        result = self.run_case("presolve", self.p, 1)["steps"][0]
        self.assertEqual((result["missing_points"], result["missing_optima"]), (4, 0))
        step["preserve"] = "all_optima"
        self.run_case("presolve", self.p, 0)
        step["preserve"] = "one_optimum"
        self.p["sense"] = "max"
        self.assertFalse(self.run_case("presolve", self.p, 1)["steps"][0]["equal_optimum"])

    def test_lift_direction_and_offset(self):
        step = self.p["steps"][0]
        step["lift"]["x"]["a"]["y"] = "-1/2"
        bad = self.run_case("presolve", self.p, 1)["steps"][0]["first_bad_lift"]
        self.assertEqual((bad["reason"], bad["lifted"]["x"]), ("nonintegral x", "3/2"))
        step["lift"]["x"]["a"]["y"] = -1
        step["model"]["objective"]["offset"] = 8
        bad = self.run_case("presolve", self.p, 1)["steps"][0]["first_bad_lift"]
        self.assertEqual((bad["reason"], bad["previous_cost"], bad["reduced_cost"]),
                         ("objective mismatch", "7", "8"))

    def test_divisibility_can_fail_with_identical_optima(self):
        self.p["original"] = {
            "variables": {"x": [0, 2], "y": [0, 2]},
            "rows": {"eq": {"a": {"x": 2, "y": 1}, "lhs": 4, "rhs": 4}},
            "objective": {"a": {"x": 3, "y": 2}, "offset": 1},
        }
        step = {"id": "eliminate", "preserve": "one_optimum",
                "model": {"variables": {"y": [0, 2]}, "rows": {}, "objective": {"a": {"y": "1/2"}, "offset": 7}},
                "lift": {"x": {"a": {"y": "-1/2"}, "offset": 2}, "y": {"a": {"y": 1}, "offset": 0}}}
        self.p["steps"] = [step]
        report = self.run_case("presolve", self.p, 1)["steps"][0]
        self.assertTrue(report["equal_optimum"])
        self.assertEqual(report["missing_optima"], 0)
        self.assertEqual(report["first_bad_lift"]["lifted"]["x"], "3/2")
        step["preserve"] = "all_feasible"
        step["model"] = {"variables": {"t": [0, 1]}, "rows": {}, "objective": {"a": {"t": 1}, "offset": 7}}
        step["lift"] = {"x": {"a": {"t": -1}, "offset": 2}, "y": {"a": {"t": 2}, "offset": 0}}
        self.run_case("presolve", self.p, 0)

    def test_empty_models(self):
        small = {"variables": {}, "rows": {}, "objective": {"a": {}, "offset": "1/3"}}
        data = {"sense": "min", "original": small,
                "steps": [{"id": "nothing", "model": small, "preserve": "all_feasible", "lift": {}}]}
        self.assertEqual(self.run_case("presolve", data, 0)["original"]["optimum"], "1/3")
        small["rows"]["empty"] = {"a": {}, "rhs": -1}
        self.assertIsNone(self.run_case("presolve", data, 0)["original"]["optimum"])
        data["steps"][0]["model"] = dict(small, rows={})
        self.assertIn("row empty", self.run_case("presolve", data, 1)["steps"][0]["first_bad_lift"]["reason"])

    def test_budget_and_suffix(self):
        self.run_case("presolve", self.p, 2, "--max-points", "26")
        self.run_case("presolve", self.p, 1, "--max-points", "27")
        self.p["steps"][1]["model"]["objective"]["a"]["z"] = 0
        self.run_case("presolve", self.p, 2)

    def test_scopes_and_current_cutoff(self):
        rows = self.run_case("dual_proof", self.d, 1)["targets"]
        self.assertEqual(rows["original"]["conclusion"], "cutoff_only")
        self.assertEqual(rows["original"]["as_logged"]["margin"], "1")
        self.assertEqual(rows["sibling"]["outside_rows"], ["left"])
        self.assertIsNone(rows["sibling"]["as_logged"])
        self.assertEqual(rows["relaxed"]["rebuilt"]["margin"], "0")
        self.assertFalse(rows["relaxed"]["cutoff_premise_holds"])
        self.assertEqual(rows["without_incumbent"]["conclusion"], "unproved")
        self.assertEqual(rows["infeasible_child"]["conclusion"], "box_infeasible")

    def test_max_and_scaled_cutoff(self):
        self.d["cutoff"] = {"sense": "max", "offset": 4, "a": {"x": -1}, "limit": 3, "weight": "1/2"}
        self.d["weights"] = dict.fromkeys(self.d["rows"], 0.5)
        target = self.d["targets"][0]
        self.d["targets"] = [target]
        target["limit"] = 4
        r = self.run_case("dual_proof", self.d, 0)["targets"]["original"]
        self.assertEqual((r["as_logged"]["margin"], r["rebuilt"]["margin"]), ("1/2", "1"))
        target["limit"] = 2
        r = self.run_case("dual_proof", self.d, 1)["targets"]["original"]
        self.assertEqual(r["conclusion"], "unproved")

    def test_free_cancelled_column_and_missing_bound(self):
        self.d.pop("cutoff")
        self.d["variables"]["y"] = [None, None]
        self.d["targets"] = [self.d["targets"][-1]]
        self.run_case("dual_proof", self.d, 0)
        self.d["weights"]["link"] = 0
        row = self.run_case("dual_proof", self.d, 1)["targets"]["infeasible_child"]["rebuilt"]
        self.assertEqual(row["unbounded_terms"], ["y"])
        self.assertIsNone(row["margin"])

    def test_bad_sources_block_reporting(self):
        self.d["weights"]["left"] = -1
        self.run_case("dual_proof", self.d, 2)
        self.d["weights"]["left"] = 1
        self.d["rows"]["demand"]["path"] = ["R"]
        self.run_case("dual_proof", self.d, 2)
        self.d["rows"]["demand"]["path"] = []
        self.d["targets"][-1]["bounds"]["x"] = [-1, 1]
        self.run_case("dual_proof", self.d, 2)
        for name in ("presolve", "dual_proof"):
            self.run_case(name, '{"x": 1, "x": 2}', 2)

    @unittest.skipUnless(importlib.util.find_spec("pyscipopt"), "optional PySCIPOpt")
    def test_live_scip_ray(self):
        cmd = [sys.executable, SKILL / "scripts/check_farkas_scip.py"]
        result = json.loads(subprocess.check_output(cmd, cwd=self.work.name, timeout=25))
        self.assertEqual(result["point"], [1, 2, 1])
        self.assertEqual(result["fixed"], "infeasible")
        trace = json.loads(subprocess.check_output([*cmd, "--trace"], cwd=self.work.name, timeout=25))
        rows = self.run_case("dual_proof", trace, 1)["targets"]
        self.assertEqual(rows["fixed"]["conclusion"], "box_infeasible")
        self.assertEqual(rows["relaxed"]["conclusion"], "unproved")


if __name__ == "__main__":
    unittest.main()
