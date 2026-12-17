"""Exercise the committed skill export without touching the user's installation."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


@unittest.skipUnless((ROOT / ".git").exists(), "export requires a git checkout")
class PortableBundle(unittest.TestCase):
    def test_developer_team_alone(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            package = work / "developer.zip"
            dest = work / "skills"
            subprocess.run([sys.executable, "-X", "utf8", ROOT / "scripts/export_milp_skills.py",
                            "--developer-only", package], check=True, cwd=work, capture_output=True)
            with ZipFile(package) as z:
                self.assertIsNone(z.testzip())
                self.assertEqual({n.split("/")[0] for n in z.namelist()},
                                 {"milp-solver-developer", "milp-developer-roundtable", "tobias-achterberg",
                                  "edward-rothberg", "gerald-gamrath", "michael-perregaard", "timo-berthold"})
                z.extractall(dest)
            subprocess.run([sys.executable, "-X", "utf8", ROOT / "scripts/check_links.py",
                            "--strict", "--no-default-excludes", dest], cwd=work, check=True)
            rt = (dest / "milp-developer-roundtable/SKILL.md").read_text(encoding="utf8")
            self.assertIn("](../tobias-achterberg/SKILL.md)", rt)

    def test_export_and_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            package = work / "milp.zip"
            duplicate = work / "other.zip"
            cmd = [sys.executable, "-X", "utf8", ROOT / "scripts/export_milp_skills.py"]
            for path in [package, duplicate]:
                subprocess.run([*cmd, path], check=True, cwd=work, capture_output=True)
            self.assertEqual(package.read_bytes(), duplicate.read_bytes())
            self.assertEqual(subprocess.run([*cmd, package], cwd=work, capture_output=True).returncode, 2)
            self.assertEqual(package.read_bytes(), duplicate.read_bytes())
            dest = work / "skills"
            with ZipFile(package) as z:
                self.assertIsNone(z.testzip())
                names = z.namelist()
                self.assertEqual(len(names), len(set(names)))
                self.assertEqual(sum(n.endswith("/SKILL.md") for n in names), 13)
                for name in names:
                    self.assertNotIn("..", Path(name).parts)
                    self.assertFalse(Path(name).is_absolute())
                    self.assertFalse(set(Path(name).parts) & {"txt", "private", "holdout.md",
                                                              "FIDELITY.md", "10-claim-audit.md"})
                    self.assertNotIn(Path(name).suffix.lower(), {".pdf", ".txt", ".vtt", ".srt", ".epub"})
                z.extractall(dest)
            for entry in dest.glob("*/SKILL.md"):
                header = entry.read_text(encoding="utf-8").split("---", 2)[1]
                self.assertIn("name: " + entry.parent.name + "\n", header)
                self.assertNotIn("\ntype:", header)
                self.assertNotIn("\nresearched:", header)
            subprocess.run([sys.executable, "-X", "utf8", ROOT / "scripts/check_links.py",
                            "--strict", "--no-default-excludes", dest],
                           cwd=work, check=True, capture_output=True)
            skill = dest / "milp-solver-developer"
            measured = skill / "assets/root-rounds"
            pair = subprocess.run([sys.executable, skill / "scripts/compare_runs.py",
                                   measured / "runs.csv", "--plan", measured / "schedule.csv", "--brief"],
                                  cwd=work, check=True, capture_output=True)
            self.assertIn(b"Time trade-off", pair.stdout)
            self.assertIn(b"air05", pair.stdout)
            self.assertTrue((skill / "assets/cycle.lp").is_file())
            subprocess.run([sys.executable, skill / "scripts/run_scip_pair.py", "--help"],
                           cwd=work, check=True, capture_output=True)
            if importlib.util.find_spec("pyscipopt"):
                outputs = work / "paired"
                subprocess.run([sys.executable, skill / "scripts/run_scip_pair.py", skill / "assets/cycle.lp",
                                "--out", outputs, "--seeds", "0", "--stats",
                                "--param", "separating/maxroundsroot", "--value", "0"],
                               cwd=work, check=True, capture_output=True, timeout=45)
                native = json.loads((outputs / "stats-0001.json").read_bytes())
                self.assertNotIn(str(work), native["origprob"]["problem_name"])
                self.assertEqual(json.loads((outputs / "attempt-0001.json").read_bytes())["run"]["primal"], 2.25)
            run = subprocess.run([sys.executable, skill / "scripts/check_witness.py",
                                  skill / "assets/witness.json"], cwd=work, capture_output=True)
            self.assertEqual(run.returncode, 1, run.stderr)
            self.assertIn(b'"id": "promoted"', run.stdout)
            for tool, fixture, marker in [
                ("check_presolve", "presolve", b'"first_failure": "fix_z"'),
                ("check_dual_proof", "dual-proof", b'"conclusion": "cutoff_only"'),
            ]:
                run = subprocess.run([sys.executable, skill / f"scripts/{tool}.py",
                                      skill / f"assets/{fixture}.json"], cwd=work, capture_output=True)
                self.assertEqual(run.returncode, 1, run.stderr)
                self.assertIn(marker, run.stdout)
            for member, script, marker in [
                ("michael-perregaard", "check_frontier.py", b"lost witness 011"),
                ("timo-berthold", "check_conflict_resolution.py", b"raw 0, reduced 1"),
                ("timo-berthold", "check_confined_integral.py", b"53.7365 / 56.4928"),
            ]:
                run = subprocess.check_output([sys.executable, dest / member / "scripts" / script], cwd=work)
                self.assertIn(marker, run)
            for host, guest in [("milp-developer-roundtable", "tobias-achterberg"),
                                ("milp-roundtable", "john-j-h-forrest"),
                                ("milp-roundtable", "robert-e-bixby")]:
                root = dest / host / "SKILL.md"
                relative = f"../{guest}/SKILL.md"
                self.assertIn(f"]({relative})", root.read_text(encoding="utf-8"))
                self.assertTrue((root.parent / relative).is_file())
