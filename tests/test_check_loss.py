"""Seed edits into a small skill and check what the loss gate reports."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import check_loss as cl

SKILL = """---
name: sample
description: |
  Sample. Triggers: "Sample lens", "ask Sample".
---

# Sample

<!-- answer-standard:begin · generated -->
## Answer Standard
Old generated text that may change freely.
<!-- answer-standard:end -->

## Steps
1. Set the radius to a tenth of the expected change, unless the noise is larger [S014 p. 27].
2. Keep the predecessor available for cases outside its range. Compare both on the same runs.
3. Use the threshold 0.7 for a successful step and shrink the radius otherwise (inferred, not stated by the author).

| Anti-pattern | Instead |
|---|---|
| Tuning before the numerics are fixed | Fix the failures first |

## Heuristics
- **Stop early.** When three rounds bring nothing, stop and say so.
"""
LEDGER = "## Heuristics\n- **Stop early.** When three rounds bring nothing, stop and say so.\n"
FILES = {"SKILL.md": SKILL, "references/research/09-evidence-ledger.md": LEDGER}


class LossTests(unittest.TestCase):
    def found(self, old="", new="", files=None):
        after = dict(FILES)
        if old:
            self.assertEqual(SKILL.count(old), 1)
            after["SKILL.md"] = SKILL.replace(old, new)
        after |= files or {}
        return {kind: units for kind, units in cl.compare(FILES, after).items() if units}

    def test_layout_and_formatting_are_not_losses(self):
        self.assertEqual(self.found(), {})
        self.assertEqual(self.found("Old generated text that may change freely.", "New generated text."), {})
        self.assertEqual(self.found("2. Keep the predecessor available for cases outside its range. Compare",
                                    "7. **Keep** the [predecessor](x.md#y) available for\n   cases outside its range. Compare"), {})

    def test_text_moved_to_another_part_is_not_a_loss(self):
        row = "| Tuning before the numerics are fixed | Fix the failures first |\n"
        self.assertEqual(self.found(row, "", {"references/component-a.md": "| x | y |\n|---|---|\n" + row}), {})

    def test_removed_sentence_row_and_trigger(self):
        for old in (" Compare both on the same runs.", "| Tuning before the numerics are fixed | Fix the failures first |\n", ', "ask Sample"'):
            self.assertEqual(list(self.found(old)), ["removed"], old)

    def test_lost_condition_key_or_mark_weakens_a_sentence(self):
        for old, kind in ((", unless the noise is larger", "qualifier"), (" [S014 p. 27]", "source key"), (" (inferred, not stated by the author)", "qualifier")):
            result = self.found(old)
            self.assertEqual(list(result), ["weakened"], old)
            self.assertIn(kind, result["weakened"][0]["lost"])

    def test_changed_number_is_reported(self):
        self.assertEqual(list(self.found("threshold 0.7", "threshold 0.9")), ["renumbered"])

    def test_rewording_that_keeps_everything_passes(self):
        self.assertEqual(list(self.found("Keep the predecessor available for cases outside its range.",
                                         "Keep the predecessor available also for the cases outside its range.")), ["reworded"])

    def test_a_copy_in_the_ledger_does_not_replace_the_text_a_reader_meets(self):
        result = self.found("- **Stop early.** When three rounds bring nothing, stop and say so.\n", "")
        self.assertEqual({u["text"] for u in result["demoted"]}, {"Stop early.", "When three rounds bring nothing, stop and say so."})

    def test_a_rewritten_copy_is_judged_although_another_copy_is_intact(self):
        before = {"SKILL.md": "Use 2n+1 points (derived, not stated).\n\nUse 2n+1 points (derived, not stated).\n"}
        after = {"SKILL.md": "Use 2n+1 points (derived, not stated).\n\nUse 2n+1 points.\n"}
        self.assertEqual(len(cl.compare(before, after)["weakened"]), 1)

    def folders(self, after):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        for name, files in (("before", FILES), ("now", FILES | {"SKILL.md": after})):
            for path, text in files.items():
                (root / name / path).parent.mkdir(parents=True, exist_ok=True)
                (root / name / path).write_text(text, encoding="utf-8")
        return root

    def gate(self, root, *options):
        return subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "scripts/check_loss.py"), str(root / "now"), "--before", str(root / "before"),
                               *map(str, options)], capture_output=True, encoding="utf-8")

    def test_declarations(self):
        cut = SKILL.replace(" Compare both on the same runs.", "")
        for reason, evidence, code, words in (
            ("wrong", "[card S014 p. 28]", 0, "1 declared"),
            ("wrong", "", 1, "needs evidence"),
            ("to save words", "x", 1, "skill_layout.py ensure"),
            ("duplicate", "SKILL.md", 1, "does not say this"),
            ("duplicate", "references/research/09-evidence-ledger.md", 1, "storage"),
        ):
            root = self.folders(cut)
            stub = root / "changes.json"
            self.assertEqual(self.gate(root, "--stub", stub).returncode, 1)
            entries = json.loads(stub.read_text(encoding="utf-8"))
            stub.write_text(json.dumps([entries[0] | {"reason": reason, "evidence": evidence}]), encoding="utf-8")
            done = self.gate(root, "--declared", stub)
            self.assertEqual(done.returncode, code, done.stdout)
            self.assertIn(words, done.stdout)

    def test_reasons_survive_a_second_stub_and_text_may_be_put_back(self):
        cut = SKILL.replace(" Compare both on the same runs.", "").replace("threshold 0.7", "threshold 0.9")
        root = self.folders(cut)
        stub = root / "changes.json"
        self.gate(root, "--stub", stub)
        entries = json.loads(stub.read_text(encoding="utf-8"))
        self.assertEqual(len(entries), 2)
        for entry in entries:
            entry |= {"reason": "wrong", "evidence": "[card S014 p. 28]"}
        stub.write_text(json.dumps(entries), encoding="utf-8")
        (root / "now/SKILL.md").write_text(cut.replace("threshold 0.9", "threshold 0.7"), encoding="utf-8")
        done = self.gate(root, "--declared", stub)
        self.assertEqual(done.returncode, 0, done.stdout)
        self.assertIn("still there", done.stdout)
        self.gate(root, "--stub", stub)
        self.assertEqual([e["reason"] for e in json.loads(stub.read_text(encoding="utf-8"))], ["wrong"])

    def test_no_earlier_version_is_not_a_pass(self):
        root = self.folders(SKILL)
        done = subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "scripts/check_loss.py"), str(root / "now"), "--before", str(root / "nowhere")],
                              capture_output=True, encoding="utf-8")
        self.assertEqual(done.returncode, 2)
        (root / "empty").mkdir()
        self.assertEqual(self.gate(root, "--before", root / "empty").returncode, 2)

    def test_a_card_index_kept_by_hand_is_compared(self):
        row = "| S001 | A paper | full |\n"
        for head, kinds in (("Rows are kept by hand.\n", ["removed"]), (cl.MADE_BY_SCRIPT + " from the cards.\n", [])):
            before = {"references/research/07-paper-cards.md": head + "\n| Id | Title | Read |\n|---|---|---|\n" + row}
            after = {name: text.replace(row, "") for name, text in before.items()}
            self.assertEqual([k for k, v in cl.compare(before, after).items() if v], kinds)


class EnsureTests(unittest.TestCase):
    """In a clone, because migrate compares with git HEAD. Without -X utf8, as the workflow prompts run it."""

    @classmethod
    def setUpClass(cls):
        folder = tempfile.TemporaryDirectory()
        cls.addClassCleanup(folder.cleanup)
        cls.clone = Path(folder.name) / "repo"
        subprocess.run(["git", "clone", "--quiet", "--shared", str(ROOT), str(cls.clone)], check=True)
        for name in ("skill_layout.py", "check_loss.py", "answer_standard.py", "check_links.py"):
            (cls.clone / "scripts" / name).write_bytes((ROOT / "scripts" / name).read_bytes())

    def tool(self, name, *args):
        environment = {k: v for k, v in os.environ.items() if k not in ("PYTHONUTF8", "PYTHONIOENCODING")}
        return subprocess.run([sys.executable, f"scripts/{name}.py", *args], cwd=self.clone, env=environment, capture_output=True, encoding="utf-8")

    def test_full_members_are_moved_before_the_edit_and_nothing_is_lost(self):
        # The first has characters outside a Windows code page, the second bracketed citations that look like links.
        for member, reserve in (("product/nonlinear-team/frank-e-curtis", "1400"), ("product/milp-team/ambros-m-gleixner", "1300")):
            roomy = self.tool("skill_layout", "ensure", "--member", member, "--reserve", "10")
            self.assertEqual(roomy.returncode, 0, roomy.stderr)
            self.assertNotIn("moved", roomy.stdout)
            full = self.tool("skill_layout", "ensure", "--member", member, "--reserve", reserve)
            self.assertEqual(full.returncode, 0, full.stdout[-800:] + full.stderr)
            self.assertIn("moved verbatim", full.stdout)
            loss = self.tool("check_loss", member)
            self.assertEqual(loss.returncode, 0, loss.stdout)
            self.assertIn("0 removed, 0 weakened, 0 demoted, 0 renumbered", loss.stdout)
            check = self.tool("skill_layout", "check", "--member", member)
            self.assertEqual(check.returncode, 0, check.stdout[-800:] + check.stderr)

    def test_a_roundtable_is_left_alone(self):
        member = "product/optimization-council/council-roundtable"
        done = self.tool("skill_layout", "ensure", "--member", member)
        self.assertEqual(done.returncode, 1)
        self.assertIn("not a researcher skill", done.stderr)
        self.assertFalse(subprocess.run(["git", "status", "--porcelain", "--", member], cwd=self.clone, capture_output=True).stdout)


if __name__ == "__main__":
    unittest.main()
