"""Black-box developer skill tests. Run with python -m unittest discover -s tests."""
import csv
import importlib.util
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "product/milp-developer-team/milp-solver-developer"
SCRIPTS = SKILL / "scripts"
COLUMNS = "instance seed arm limit_s status seconds nodes sense primal dual check"


class Compare(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)

    def table(self, name, header, data):
        path = Path(self.temp.name, name)
        with path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(header.split())
            for line in data.strip().splitlines():
                writer.writerow(["" if x == "_" else x for x in line.split()])
        return path

    def run_cli(self, *args, blocked=False):
        result = subprocess.run([sys.executable, SCRIPTS / "compare_runs.py", *args],
                                cwd=self.temp.name, capture_output=True, text=True)
        if blocked:
            self.assertEqual(result.returncode, 2, result.stdout)
            self.assertEqual(result.stdout, "")
            self.assertIn("BLOCKED", result.stderr)
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def compare(self, data, extra="", flags=(), blocked=False, traces=None):
        runs = self.table("runs.csv", COLUMNS + " " + extra, data)
        if traces is not None:
            path = self.table("traces.csv", "instance seed arm seconds primal", traces)
            flags = (*flags, "--traces", path)
        return self.run_cli(runs, *flags, blocked=blocked)

    def test_sample_retains_losses(self):
        report = self.run_cli(SKILL / "assets/runs.csv", "--traces", SKILL / "assets/incumbents.csv")
        self.assertEqual(report["lost_solves"], [["edge", "0"]])
        self.assertEqual(report["all"]["double_timeout"], 2)
        self.assertEqual(report["one_solved_by_slower_s"]["10"]["pairs"], 4)
        self.assertEqual(report["all"]["common_nodes"]["n"], 3)
        self.assertEqual(report["by_seed"]["0"]["base_only"], 1)
        self.assertEqual(report["lp_iterations_same"]["pairs"], 1)
        self.assertGreater(report["by_group"]["other"]["capped_s"]["test_over_base"], 1)
        self.assertLess(report["all"]["capped_s"]["test_over_base"], 1)

    def test_measured_tradeoff(self):
        example = SKILL / "assets/root-rounds"
        report = self.run_cli(example / "runs.csv", "--plan", example / "schedule.csv")
        self.assertEqual(report["all"]["pairs"], 6)
        self.assertEqual(report["zero_time_runs"], [])
        self.assertGreater(report["total_capped_s"]["test"], report["total_capped_s"]["base"])
        self.assertLess(report["all"]["capped_s"]["test_over_base"], 1)
        self.assertGreater(report["one_solved_by_slower_s"]["10"]["capped_s"]["test_over_base"], 1)
        self.assertLess(report["by_instance"]["p0201"]["capped_s"]["test_over_base"], 1)
        self.assertEqual(report["by_instance"]["flugpl"]["common_nodes"]["n"], 2)
        self.assertGreater(report["by_instance"]["air05"]["capped_s"]["test_over_base"], 1)

    def test_zero_clock_resolution(self):
        r = self.compare("""
            tiny 4 base 60 optimal 0 1 max 1 1 ok
            tiny 4 test 60 optimal 1 1 max 1 1 ok
        """)
        self.assertEqual(r["zero_time_runs"], [["tiny", "4", "base"]])
        self.assertIsNone(r["all"]["capped_s"]["test_over_base"])

    def test_brief_lists_risks_and_plan(self):
        result = subprocess.run(
            [sys.executable, SCRIPTS / "compare_runs.py", SKILL / "assets/runs.csv",
             "--traces", SKILL / "assets/incumbents.csv", "--plan", SKILL / "assets/schedule.csv", "--brief"],
            cwd=self.temp.name, check=True, capture_output=True, text=True)
        for fragment in ('matched_plan', 'lost_solves = [["edge", "0"]]', '0.8279',
                         'mean integral 26.02 s', 'common_nodes (n=3)'):
            self.assertIn(fragment, result.stdout)
        self.compare("m 0 base 60 optimal 10 1 min 2 2 ok", flags=("--brief",), blocked=True)

    def test_conflict_even_on_another_seed(self):
        self.compare("""
            m 0 base 60 optimal 10 1 max 2.25 2.25 ok
            m 0 test 60 timeout 60 1 max _ _ none
            m 1 base 60 timeout 60 1 max _ _ none
            m 1 test 60 timeout 60 1 max _ 2 none
        """, blocked=True)

    def test_scheduled_cases_include_completely_missing_models(self):
        rows = """
            m 0 base 60 optimal 10 1 min 2 2 ok
            m 0 test 60 optimal 11 1 min 2 2 ok
        """
        for keys in ("m 0\nlost 0", "m 0\nm 0", "another 0"):
            plan = self.table("plan.csv", "instance seed", keys)
            self.compare(rows, flags=("--plan", plan), blocked=True)
        plan = self.table("plan.csv", "instance seed", "m 0")
        self.assertEqual(self.compare(rows, flags=("--plan", plan))["coverage"], "matched_plan")

    def test_bad_inputs_never_publish_ratios(self):
        base = "m 0 base 60 optimal 10 1 min 2 2 ok"
        for case in [
            "m 0 test 60 optimal 7 1 min 3 3 ok",
            "m 0 test 60 optimal 7 1 min 2 1 ok",
            "m 0 test 60 optimal 7 1 min 2 2 fail",
            "m 0 test 60 infeasible 1 1 min _ _ ok",
            "m 0 test 60 optimal nan 1 min 2 2 ok",
            "m 0 test 60 optimal 7 1 min inf 2 ok",
            "m 0 test 60 error 7 1 min _ _ none",
            "m 0 test 60 timeout 5 1 min _ _ none",
            "m 0 test 61 optimal 7 1 min 2 2 ok",
            "m 0 test 60 optimal 7 1 max 2 2 ok",
            "m 0 test 60 timeout 60 1 min 1 0 ok",
            "m 1 test 60 optimal 7 1 min 2 2 ok",
            "m 0 test 60 optimal 7 1 min 2 2 ok\n" + base,
            "",
        ]:
            with self.subTest(case=case):
                self.compare(base + "\n" + case, blocked=True)

    def test_sgm_boundaries_and_censoring(self):
        r = self.compare("""
            a 0 test 200 optimal 110 0 min 7 7 ok
            b 0 test 200 optimal 9 2 min 3 3 ok
            a 0 base 200 optimal 100 0 min 7 7 ok
            b 0 base 200 optimal 10 2 min 3 3 ok
            c 0 base 200 timeout 202 0 max _ _ none
            c 0 test 200 optimal 180 9 max 2 2 ok
        """)
        self.assertEqual(r["all"]["slower_10pct"], 1)
        self.assertEqual(r["all"]["faster_10pct"], 2)
        self.assertEqual(r["all"]["test_only"], 1)
        self.assertEqual(r["one_solved_by_slower_s"]["100"]["pairs"], 2)
        self.assertAlmostEqual(r["all"]["capped_s"]["base"], (101*11*201)**(1/3)-1)
        self.assertAlmostEqual(r["all"]["common_s"]["base"], math.sqrt(101*11)-1)

    def test_zero_and_no_common_solves(self):
        data = """
            m 0 test 60 timeout 60 15 min _ _ none
            m 0 base 60 infeasible 0 0 min _ _ ok
        """
        result = self.compare(data)["all"]
        self.assertIsNone(result["common_nodes"]["test"])
        self.assertIsNone(result["capped_s"]["test_over_base"])

    def test_branching_counts(self):
        data = """
            m 0 base 60 optimal 5 15 min 5 5 ok 0 0
            m 0 test 60 optimal 6 9 min 5 5 ok 2 2
        """
        for mode, expected in [("current", 17), ("child", 15)]:
            r = self.compare(data, "sb_cutoffs sb_reductions", ("--sb-mode", mode))
            self.assertAlmostEqual(r["all"]["common_fair_nodes"]["test"], expected)
            self.assertAlmostEqual(r["all"]["common_nodes"]["test"], 9)

    def test_confined_integral_reversal(self):
        rows = """
            m 0 base 7200 timeout 7200 1 min -990 -1100 ok -1000
            m 0 test 7200 timeout 7200 1 min -992 -1100 ok -1000"""
        events = """
            m 0 base 1 -900
            m 0 base 10 -990
            m 0 test 1 -900
            m 0 test 120 -990
            m 0 test 1800 -992"""
        args = ("--terminal-importance", "0.5")
        report = self.compare(rows, "reference", args, traces=events)
        self.assertEqual(report["terminal_importance"], 0.5)
        for arm, pi, cpi in (("base", 73.8, 53.7365), ("test", 72.9, 56.4928)):
            item = report["all"][arm + "_primal"]
            self.assertAlmostEqual(item["mean_integral_s"], pi)
            self.assertAlmostEqual(item["mean_confined_integral_s"], cpi, places=4)
        self.compare(rows, "reference", args, blocked=True)
        for invalid in ["0", "-0.1", "1", "1.1"]:
            self.compare(rows, "reference", ("--terminal-importance", invalid), blocked=True, traces=events)

    def test_confined_roundoff_is_not_a_reversal(self):
        rows = self.table("cases.csv", COLUMNS + " reference", """
            s 0 base 10 timeout 10 1 max 6 12 ok 10
            s 0 test 10 timeout 10 1 max 7 12 ok 10""")
        for start, reversal in [(3, False), (3.05, True)]:
            events = self.table("events.csv", "instance seed arm seconds primal", f"""
                s 0 base {start} 6
                s 0 test 4 7""")
            output = subprocess.check_output(
                [sys.executable, SCRIPTS / "compare_runs.py", rows, "--traces", events,
                 "--terminal-importance", "0.5", "--brief"], text=True, cwd=self.temp.name)
            self.assertEqual("ranking reverses" in output, reversal)

    def test_confined_missing_incumbent_and_sign_change(self):
        rows = """
            s 0 base 1 timeout 1 0 max _ _ none 1
            s 0 test 1 optimal 1 1 max 1 1 ok 1"""
        events = """
            s 0 test 0 -2
            s 0 test 1 0
            s 0 test 1 1"""
        for weight in (math.exp(-1), 0.999999999999, 1e-200):
            report = self.compare(rows, "reference", ("--terminal-importance", str(weight)), traces=events)
            for arm in ("base", "test"):
                result = report["all"][arm + "_primal"]
                self.assertAlmostEqual(result["mean_confined_integral_s"], (weight - 1) / math.log(weight))
                self.assertEqual(result["mean_integral_s"], 1)

    def test_integral_first_last_sign_and_absence(self):
        result = self.compare("""
            m 0 base 20 timeout 20 2 max _ _ none 10
            m 0 test 20 optimal 12 2 max 10 10 ok 10
        """, "reference", traces="""
            m 0 test 1 -10
            m 0 test 4 5
            m 0 test 10 10
        """)["all"]
        self.assertEqual(result["base_primal"]["mean_integral_s"], 20)
        self.assertEqual(result["base_primal"]["no_solution"], 1)
        self.assertEqual(result["test_primal"]["mean_integral_s"], 7)
        self.assertEqual(result["test_primal"]["mean_first_capped_s"], 1)

    def test_zero_reference(self):
        result = self.compare("""
            m 0 base 10 optimal 8 2 min 0 0 ok 0
            m 0 test 10 optimal 7 2 min 0 0 ok 0
        """, "reference", traces="""
            m 0 test 1 3
            m 0 test 5 0
            m 0 base 8 0
        """)["all"]
        self.assertEqual(result["test_primal"]["mean_integral_s"], 5)
        self.assertEqual(result["base_primal"]["mean_integral_s"], 8)

    def test_large_integer_objectives_and_exact_trace_identity(self):
        self.compare("""
            m 0 base 60 optimal 10 1 max 9007199254740992 9007199254740992 ok
            m 0 test 60 optimal 10 1 max 9007199254740993 9007199254740993 ok
        """, flags=("--atol", "0", "--rtol", "0"), blocked=True)
        data = """
            m 0 base 60 optimal 10 1 min 0 0 ok 0
            m 0 test 60 optimal 10 1 min 0 0 ok 0
        """
        self.compare(data, "reference", traces="m 0 base 1 0\nm 0 test 1 9e-7", blocked=True)
        self.compare(data.replace("test 60 optimal 10 1 min 0 0", "test 60 optimal 10 1 min -9e-7 -9e-7"),
                     "reference", traces="m 0 base 1 0\nm 0 test 1 -1.8e-6", blocked=True)

    def test_bad_traces(self):
        data = """
            m 0 base 20 timeout 20 0 min _ _ none 2
            m 0 test 20 optimal 15 4 min 2 2 ok 2
        """
        for events in ("", "m 0 test 16 2", "m 0 test 2 1", "m 0 test 4 3\nm 0 test 1 2",
                       "m 0 test 5 1\nm 0 test 6 2", "m 0 base 0 2", "other 0 base 0 2"):
            with self.subTest(events=events):
                self.compare(data, "reference", traces=events, blocked=True)
        self.compare(data.replace("ok 2", "ok 3").replace("none 2", "none 3"),
                     "reference", traces="m 0 test 5 2", blocked=True)

    def test_cut_witness(self):
        result = subprocess.run([sys.executable, SCRIPTS / "check_separator.py"],
                                cwd=self.temp.name, check=True, capture_output=True, text=True)
        self.assertIn("((1, 0, 1, 0, 1), 1)", result.stdout)
        self.assertIn("2.25", result.stdout)
        self.assertIn("24 feasible assignments", result.stdout)


class WitnessReplay(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.source = (SKILL / "assets/witness.json").read_text(encoding="utf-8")
        self.data = json.loads(self.source)

    def replay(self, expected, *flags, raw=None):
        path = Path(self.temp.name) / "trace.json"
        path.write_text(raw if raw is not None else json.dumps(self.data), encoding="utf-8")
        result = subprocess.run([sys.executable, SCRIPTS / "check_witness.py", path, *flags],
                                cwd=self.temp.name, capture_output=True, text=True)
        self.assertEqual(result.returncode, expected, result.stderr or result.stdout)
        if expected == 2:
            self.assertIn("BLOCKED", result.stderr)
            self.assertFalse(result.stdout)
            return
        return json.loads(result.stdout)

    def test_first_illegal_promotion(self):
        result = self.replay(1)
        self.assertEqual(result["original_objective"], "9/4")
        self.assertEqual(result["outside_local_scope"], ["subtree"])
        self.assertEqual(result["first_exact"], {
            "event": 3, "id": "promoted", "scope": "global", "activity": "3",
            "side": "rhs", "bound": "2", "violation": "1", "outside_premises": ["z=0"]})
        self.data["events"][2]["scope"] = "local"
        self.assertIsNone(self.replay(0)["first_exact"])

    def test_integral_rational_and_strict_tolerance(self):
        self.data["variables"]["w"] = {"type":"C", "lb":None, "ub":None, "value":"1/3"}
        self.data["variables"]["n"] = {"type":"I", "lb":0, "ub":None, "value":9007199254740993}
        self.data["rows"]["offset"] = {"a":{"w":3}, "lhs":1, "rhs":1}
        self.data["objective"].update(sense="min", offset="-1/4", value=2)
        self.data["events"].insert(0, {"id":"tiny", "scope":"local",
            "premises":{"z1":{"a":{"z":1},"lhs":1}},
            "row":{"a":{"w":3}, "lhs":1.000001}})
        r = self.replay(1, "--row-tolerance", "1e-6")
        self.assertEqual(r["first_exact"]["violation"], "1/1000000")
        self.assertEqual(r["first_exact"]["side"], "lhs")
        self.assertEqual(r["first_above_tolerance"]["id"], "promoted")
        self.assertIsNone(self.replay(1, "--row-tolerance", "1")["first_above_tolerance"])
        self.data["events"][0]["row"] = {"a":{"n":1}, "rhs":9007199254740992}
        self.assertEqual(self.replay(1)["first_exact"]["violation"], "1")

    def test_bad_witness_schema_or_event_blocks_result(self):
        for fragment, replacement in [
            ('"x0":1, "x1":1', '"x0":1, "x0":1'),
            ('"type":"B"', '"type":"X"'), ('"value":1', '"value":"1/2"'),
            ('"value":1', '"value":NaN'), ('"value":"9/4"', '"value":2'),
            ('"value":"9/4"', '"value":"0/0"'), ('"type":"B"', '"type":[]'),
            ('"id":"promoted"', '"id":"lifted"'), ('"scope":"global"', '"scope":"tree"'),
            ('"premises":{}', '"premises":null'), ('"premises":{}', '"premise":{}'),
            ('"edge01":{"a":{"x0":1', '"edge01":{"a":{"x0":2'),
            ('"id":"lifted", "scope":"global"', '"id":"lifted", "scope":"local"'),
            ('"row":{"a":{"x0":1', '"row":{"a":{"unknown":1'),
        ]:
            with self.subTest(replacement=replacement):
                self.assertIn(fragment, self.source)
                self.replay(2, raw=self.source.replace(fragment, replacement, 1))
        self.data["events"].append({"id":"suffix", "scope":"global", "premises":{}, "row":{"a":{}}})
        self.replay(2)


class Replays(unittest.TestCase):
    pricer = ROOT / "product/milp-team/milp-roundtable/scripts/check_pricing.py"
    split = SKILL.parent / "michael-perregaard/scripts/check_split_row.py"

    def exercise(self, script, *args):
        return subprocess.run([sys.executable, script, *args], check=True, timeout=60,
                              capture_output=True, text=True).stdout

    def test_two_direction_bounds(self):
        out = self.exercise(SCRIPTS / "check_branch_bounds.py", "--sweep")
        self.assertIn("Wrong bound 11 loses direction 1", out)
        self.assertIn("Repaired bound 3, live [(1, 14, 3)], optimum 5", out)
        self.assertIn("81920 probe combinations", out)

    def test_pricing_oracle(self):
        out = self.exercise(self.pricer)
        self.assertIn("misses C at -2", out)
        self.assertIn("Certified early bound 3", out)
        self.assertIn("A alone infeasible", out)
        self.assertIn("Full optimum 5", out)

    def test_rounding_oracle(self):
        out = self.exercise(SCRIPTS / "check_rens.py")
        self.assertIn("Integer optimum 2", out)

    @unittest.skipUnless(importlib.util.find_spec("pyscipopt"), "optional PySCIPOpt")
    def test_rens_gates(self):
        out = self.exercise(SCRIPTS / "check_rens.py", "--scip")
        for row in ("stall=49 minfix=0.0 RENS counted=0", "stall=50 minfix=0.0 RENS counted=1 best=1",
                    "stall=50 minfix=0.5 RENS counted=0"):
            self.assertIn(row, out)
        self.assertEqual(out.count("parent optimum=2"), 3)

    def test_split_strengthening(self):
        out = self.exercise(self.split)
        self.assertIn("normalized margin -1/17 -> -1/16", out)
        self.assertIn("invalid continuous strengthening caught", out)

    @unittest.skipUnless(importlib.util.find_spec("pyscipopt"), "optional PySCIPOpt")
    def test_real_callbacks(self):
        out = self.exercise(self.pricer, "--scip")
        self.assertIn("('redcost', 'C'", out)
        self.assertIn("('farkas',", out)
        self.assertEqual(out.count("final objective 5.0"), 2)
        out = self.exercise(SCRIPTS / "check_separator.py", "--scip")
        self.assertIn("invalid obj=2.0", out)
        self.assertIn("lifted  obj=2.25", out)
        self.assertIn("Regression reproduced", out)
