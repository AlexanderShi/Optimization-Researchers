"""Exercise discovery and export against the actual checkout, in temporary folders."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from skills import ROOT, catalog, export, resolve, search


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
        self.assertNotIn("minlp-roundtable", self.find("LP"))
        self.assertNotIn("milp-roundtable", self.find("MINLP"))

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
        result = subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "scripts/check_links.py"),
                                 "--strict", str(out)], capture_output=True, encoding="utf-8")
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
            for name in ("dfo-team", "nlp-team"):
                self.assertEqual(self.skills[name].read_bytes(), (out / name / "SKILL.md").read_bytes())


if __name__ == "__main__":
    unittest.main()
