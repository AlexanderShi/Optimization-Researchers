"""Exercise discovery and export against the actual checkout, in temporary folders."""

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from skills import ROOT, catalog, export, install, outdated, read_section, resolve, search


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

    def test_install_keeps_the_evidence_and_the_copies_it_replaces(self):
        with tempfile.TemporaryDirectory() as tmp:
            home, kept = Path(tmp) / "skills", Path(tmp) / "kept"
            names = ["john-j-h-forrest", "milp-roundtable", "tobias-achterberg"]
            self.assertEqual(install(ROOT, self.skills, names, home, kept), (names, [], [], []))
            copy = home / "tobias-achterberg"
            tracked = {line.split("/", 3)[3] for line in subprocess.check_output(
                ["git", "ls-files", "--", self.skills["tobias-achterberg"].parent], cwd=ROOT, encoding="utf-8").splitlines()}
            left_out = tracked - {p.relative_to(copy).as_posix() for p in copy.rglob("*") if p.is_file()}
            self.assertTrue(any("/cards/" in name for name in tracked - left_out))
            self.assertTrue(all(name.endswith(("holdout.md", "FIDELITY.md", "10-claim-audit.md", ".gitkeep")) or "/private/" in name for name in left_out), left_out)
            self.assertIn("](../john-j-h-forrest/SKILL.md)", (home / "milp-roundtable/SKILL.md").read_text(encoding="utf-8"))
            self.assertEqual(outdated(ROOT, self.skills, home), [])
            self.assertEqual([p.name for p in Path(tmp).iterdir()], ["skills"])      # no staging folder stays behind
            if sys.platform == "win32":     # other programs read the skills folder too: access rights come from it
                rights = subprocess.run(["icacls", str(copy)], capture_output=True).stdout.decode("mbcs", "replace")
                self.assertEqual({entry[:3] for entry in re.findall(r":(\(\w+\)\S*)", rights)}, {"(I)"}, rights)
            # Someone wrote into the installed copy: it is set aside whole, and the new file is named.
            (copy / "notes-of-mine.md").write_text("mine", encoding="utf-8")
            (copy / "SKILL.md").write_text("changed", encoding="utf-8")
            self.assertEqual(outdated(ROOT, self.skills, home), ["tobias-achterberg"])
            self.assertEqual(install(ROOT, self.skills, names, home, kept), (["tobias-achterberg"], names[:2], ["tobias-achterberg/notes-of-mine.md"], []))
            self.assertEqual((kept / "tobias-achterberg/notes-of-mine.md").read_text(encoding="utf-8"), "mine")
            self.assertEqual(outdated(ROOT, self.skills, home), [])
            # Text that installing would not give, and a file that has left the repository, both make a copy old.
            (home / "milp-roundtable/SKILL.md").write_bytes(self.skills["milp-roundtable"].read_bytes())
            (home / "john-j-h-forrest/holdout.md").write_text("sealed", encoding="utf-8")
            self.assertEqual(outdated(ROOT, self.skills, home), names[:2])
            # A folder that cannot be set aside stays as it was.
            (copy / "SKILL.md").write_text("changed", encoding="utf-8")
            written, current, _, failed = install(ROOT, self.skills, names[2:], home, kept)     # kept already holds that name
            self.assertEqual((written, len(failed), (copy / "SKILL.md").read_text(encoding="utf-8")), ([], 1, "changed"))


if __name__ == "__main__":
    unittest.main()
