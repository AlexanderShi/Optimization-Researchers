"""Exercise discovery and export against the actual checkout, in temporary folders."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from skills import ROOT, catalog, export, read_section, resolve, search


class SkillTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skills = catalog(ROOT)

    def find(self, *words):
        return dict(search(self.skills, words))

    def plan(self, *names):
        return resolve(ROOT, self.skills, names)

    def test_search(self):
        self.assertIn("haihao-lu", self.find("lp", "PDHG"))
        self.assertIn("katya-scheinberg", self.find("噪声"))
        self.assertIn("andreas-wachter", self.find("NLP", "Ipopt"))
        self.assertIn("andreas-wachter", self.find("Waechter"))
        self.assertIn("marco-e-lubbecke", self.find("Luebbecke"))
        self.assertNotIn("minlp-roundtable", self.find("LP"))
        self.assertNotIn("milp-roundtable", self.find("MINLP"))

    def test_named_requests_take_priority(self):
        for query, name in [
            ("DFO Team", "optimization-lead"), ("dfo-team", "dfo-team"),
            ("DFO 圆桌", "dfo-roundtable"), ("MILP 求解器开发", "milp-solver-developer"),
            ("MILP 求解器开发团队", "milp-developer-roundtable"),
        ]:
            self.assertEqual(list(self.find(query)), [name])

    def test_member_cards_are_exact_excerpts(self):
        for config in (ROOT / "product").glob("*/team.json"):
            for member in json.loads(config.read_bytes())["members"]:
                path = self.skills.get(member["slug"])
                if not path:
                    continue
                card = read_section(path, "#roundtable-card")
                self.assertIn(card, path.read_text(encoding="utf-8"))
                self.assertIn("Leads when", card)
                self.assertIn("Blind spots", card)
                self.assertNotIn("\n## ", card)

    def test_section_keeps_subsections_and_ignores_example_headings(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "SKILL.md"
            sample = "## Plan\n```md\n## Example\n```\n### Method 1\na\n### Method 2\nb"
            path.write_text(sample + "\n## Limits\nc", encoding="utf-8")
            self.assertEqual(read_section(path, "Plan"), sample)
            self.assertNotIn("Example", read_section(path, ""))
            with self.assertRaises(ValueError):
                read_section(path, "Method")
            with self.assertRaises(ValueError):
                read_section(path, "Unknown")

    def test_individual_and_corpus_are_standalone(self):
        for name in ("michael-powell", "dfo-team"):
            self.assertEqual(self.plan(name), ([name], []))
        with self.assertRaises(ValueError):
            self.plan("missing-skill")

    def test_lead_reaches_delegations_and_corpus(self):
        selected, pending = self.plan("optimization-lead")
        self.assertFalse(pending)
        self.assertTrue({"council-roundtable", "dimitris-bertsimas", "dfo-team", "nlp-team",
                         "nonlinear-roundtable", "milp-roundtable", "lp-roundtable",
                         "minlp-roundtable", "dfo-roundtable"} <= set(selected))
        self.assertEqual(selected.count("robert-e-bixby"), 1)

    def check_bundle(self, selected, out):
        export(ROOT, self.skills, selected, out)
        self.assertEqual(sorted(p.parent.name for p in out.glob("*/SKILL.md")), selected)
        self.assertFalse(list(out.rglob("holdout.md")))
        self.assertFalse(list(out.rglob("FIDELITY.md")))
        self.assertFalse(list(out.rglob("private")))
        self.assertFalse(list(out.rglob("10-claim-audit.md")))
        result = subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "scripts/check_links.py"),
                                 "--strict", "--no-default-excludes", str(out)], capture_output=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_guest_bundle_and_no_overwrite(self):
        selected, pending = self.plan("milp-developer-roundtable")
        self.assertIn("tobias-achterberg", selected)
        self.assertIn("gerald-gamrath", selected)
        self.assertTrue(set(pending).isdisjoint(selected))
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "bundle"
            self.check_bundle(selected, out)
            self.assertTrue((out / "tobias-achterberg/references/component-branching.md").is_file())
            with self.assertRaises(ValueError):
                export(ROOT, self.skills, selected, out)

    def test_complete_bundle(self):
        selected, _ = self.plan("all")
        self.assertEqual(selected, sorted(self.skills))
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "bundle"
            self.check_bundle(selected, out)
            solver = out / "milp-solver-developer"
            fixture = solver / "assets/root-rounds"
            replay = subprocess.run([sys.executable, solver / "scripts/compare_runs.py",
                                     fixture / "runs.csv", "--plan", fixture / "schedule.csv", "--brief"],
                                    cwd=out, check=True, capture_output=True)
            self.assertIn(b"air05", replay.stdout)
            self.assertTrue((solver / "agents/openai.yaml").is_file())
            for name in ("dfo-team", "nlp-team"):
                self.assertEqual(self.skills[name].read_bytes(), (out / name / "SKILL.md").read_bytes())


if __name__ == "__main__":
    unittest.main()
