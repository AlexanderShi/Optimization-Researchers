"""Local checks for the SCIP runner and its original-space numerical screen."""
import csv
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "product/milp-developer-team/milp-solver-developer"
SCRIPTS = SKILL / "scripts"

sys.path.insert(0, str(SCRIPTS))
try:
    import run_scip_pair as pair
finally:
    sys.path.pop(0)


class CheckOriginal(unittest.TestCase):
    specimen = {"z": ("BINARY", 0, 1, 1.25), "x": ("CONTINUOUS", None, 3, 0.5)}

    def point(self, z=1, x=-1.5, reported=4.5):
        return pair.check_point(self.specimen, [("gate", -0.5, None, [("x", 1), ("z", 1)])],
                                4, {"z": z, "x": x}, reported, 1e-6)

    def test_offset_range_and_tolerance(self):
        self.assertEqual(self.point()["recomputed_objective"], 4.5)
        self.assertLess(self.point(x=-1.5000001)["max_primal_violation"], 1e-6)
        with self.assertRaisesRegex(ValueError, "row gate"):
            self.point(x=-1.5001)
        with self.assertRaisesRegex(ValueError, "integrality"):
            self.point(z=0.5)
        with self.assertRaisesRegex(ValueError, "bound"):
            self.point(x=3.5)
        with self.assertRaisesRegex(ValueError, "objective"):
            self.point(reported=0.5)

    def test_large_terms_cannot_hide_invalid_row(self):
        spec = {k: ("CONTINUOUS", None, None, 0) for k in "abc"}
        rows = [("unsafe", None, 0, [(k, 1) for k in spec])]
        with self.assertRaisesRegex(ValueError, "row unsafe"):
            pair.check_point(spec, rows, 0, {"a": 2.0**55, "b": 1, "c": -(2.0**55)}, 0, 1e-6)
        with self.assertRaisesRegex(ValueError, "incomplete"):
            pair.check_point(spec, [], 0, {"a": 0}, 0, 1e-6)


@unittest.skipUnless(importlib.util.find_spec("pyscipopt"), "optional PySCIPOpt")
class RunPairs(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.work = Path(temp.name)
        self.out = self.work / "results"
        self.fixture = SKILL / "assets/cycle.lp"

    def cli(self, *files, param="separating/maxroundsroot", value="0", seeds="3,7", blocked=None,
            stats=False):
        r = subprocess.run([sys.executable, "-X", "utf8", SCRIPTS / "run_scip_pair.py",
                            *files, "--out", self.out, "--param", param, "--value", value,
                            "--seeds", seeds, *(["--stats"] if stats else [])], cwd=self.work, timeout=50,
                           capture_output=True, encoding="utf-8")
        if blocked:
            self.assertEqual(r.returncode, 2, r)
            self.assertIn(blocked, r.stderr)
            self.assertNotIn("matched_plan", r.stdout)
        else:
            self.assertEqual(r.returncode, 0, r)
            self.assertIn("matched_plan", r.stdout)

    def test_both_senses_order_and_export(self):
        packed = self.work / "tiny.lp.gz"
        packed.write_bytes(gzip.compress(self.fixture.read_bytes()))
        other = self.work / "mixed.lp"
        other.write_text("Minimize\n obj: 2 g + 3 h + 4.125\nSubject To\n lo: g + h >= 2.5\n"
                         "Bounds\n g free\n 1 <= h <= 4\nGeneral\n g\nEnd\n", encoding="ascii")
        self.cli(packed, other)
        manifest = json.loads((self.out / "manifest.json").read_bytes())
        self.assertEqual(manifest["inputs"]["tiny"]["sha256_uncompressed"],
                         hashlib.sha256(self.fixture.read_bytes()).hexdigest())
        self.assertEqual((manifest["base"], manifest["test"]), (-1, 0))
        with (self.out / "runs.csv").open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(len(rows), 8)
        self.assertEqual([r["arm"] for r in rows], ["base", "test", "test", "base"] * 2)
        for i, r in enumerate(rows, 1):
            d = json.loads((self.out / f"attempt-{i:04d}.json").read_bytes())
            self.assertIn("scip_seconds", d)
            self.assertGreater(float(r["seconds"]), 0)
            self.assertEqual(r["check"], "ok")
            val, sense = (2.25, "max") if r["instance"] == "tiny" else (10.625, "min")
            self.assertEqual(r["sense"], sense)
            self.assertAlmostEqual(float(r["primal"]), val)
            self.assertAlmostEqual(d["screen"]["recomputed_objective"], val)
        result = self.out / "summary.json"
        summary = result.read_bytes()
        rerun = subprocess.run([sys.executable, SCRIPTS / "compare_runs.py", self.out / "runs.csv",
                                "--plan", self.out / "schedule.csv"], check=True, capture_output=True)
        self.assertEqual(json.loads(summary), json.loads(rerun.stdout))
        self.cli(self.fixture, blocked="already exists")
        self.assertEqual(result.read_bytes(), summary)

    def test_native_accounting(self):
        self.cli(self.fixture, seeds="0", stats=True)
        with (self.out / "counters.csv").open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual([r["arm"] for r in rows], ["base", "test"])
        for i, r in enumerate(rows, 1):
            d = json.loads((self.out / f"attempt-{i:04d}.json").read_bytes())
            self.assertEqual(d["statistics"], r["statistics"])
            raw = json.loads((self.out / r["statistics"]).read_bytes())
            self.assertEqual(int(r["final_root_iterations"]), raw["root"]["final_root_iterations"])
            self.assertEqual(int(r["strongbranch_iterations"]), raw["lp"]["strongbranch_lp"]["iterations"])
            self.assertIn("plugins", raw["separator"])
            self.assertIn("plugins", raw["heuristics"])

    def test_invalid_plan_no_output(self):
        self.cli(self.fixture, value="-1", blocked="default")
        self.cli(self.fixture, value="false", blocked="different")
        self.cli(self.fixture, param="limits/time", blocked="unsupported")
        self.cli(self.fixture, seeds="0,0", blocked="seeds")
        self.cli(self.fixture, self.fixture, blocked="duplicate instance")
        self.assertFalse(self.out.exists())

    def test_no_score_without_proof(self):
        f = self.work / "empty.lp"
        f.write_text("Minimize\n v: x\nSubject To\n lo: x = 0.5\nBinary\n x\nEnd\n", encoding="ascii")
        self.cli(self.fixture, f, seeds="0", blocked="infeasible")
        self.assertTrue((self.out / "schedule.csv").exists())
        self.assertTrue((self.out / "attempt-0003.json").exists())
        self.assertFalse((self.out / "runs.csv").exists())
        self.assertFalse((self.out / "summary.json").exists())

    def test_non_linear_model_blocked(self):
        f = self.work / "quadratic.lp"
        f.write_text("Minimize\n obj: x\nSubject To\n quad: [x^2] >= 1\nEnd\n", encoding="ascii")
        self.cli(f, blocked="unsupported constraint")
        self.assertFalse((self.out / "summary.json").exists())
