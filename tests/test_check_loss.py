"""Seed edits into a small skill and check what the loss gate reports."""

import json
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

    def run_gate(self, after, *options):
        with tempfile.TemporaryDirectory() as folder:
            before, now = Path(folder) / "before", Path(folder) / "now"
            for root, files in ((before, FILES), (now, FILES | {"SKILL.md": after})):
                for name, text in files.items():
                    (root / name).parent.mkdir(parents=True, exist_ok=True)
                    (root / name).write_text(text, encoding="utf-8")
            command = [sys.executable, "-X", "utf8", str(ROOT / "scripts/check_loss.py"), str(now), "--before", str(before)]
            stub = Path(folder) / "changes.json"
            first = subprocess.run([*command, "--stub", str(stub)], capture_output=True, encoding="utf-8")
            entries = json.loads(stub.read_text(encoding="utf-8"))
            for entry in entries:
                entry |= dict(options)
            stub.write_text(json.dumps(entries), encoding="utf-8")
            second = subprocess.run([*command, "--declared", str(stub)], capture_output=True, encoding="utf-8")
            return first, second

    def test_declarations(self):
        cut = SKILL.replace(" Compare both on the same runs.", "")
        for options, code, words in (
            ((("reason", "wrong"), ("evidence", "[card S014 p. 28]")), 0, "1 declared"),
            ((("reason", "wrong"), ("evidence", "")), 1, "needs evidence"),
            ((("reason", "to save words"), ("evidence", "x")), 1, "skill_layout.py ensure"),
            ((("reason", "duplicate"), ("evidence", "SKILL.md")), 1, "does not say this"),
            ((("reason", "duplicate"), ("evidence", "references/research/09-evidence-ledger.md")), 1, "storage"),
        ):
            first, second = self.run_gate(cut, *options)
            self.assertEqual((first.returncode, second.returncode), (1, code), second.stdout)
            self.assertIn(words, second.stdout)


class EnsureTests(unittest.TestCase):
    def test_a_full_member_is_moved_before_the_edit_and_nothing_is_lost(self):
        """In a clone, because migrate compares with git HEAD."""
        with tempfile.TemporaryDirectory() as folder:
            clone = Path(folder) / "repo"
            subprocess.run(["git", "clone", "--quiet", "--shared", str(ROOT), str(clone)], check=True)
            for name in ("skill_layout.py", "check_loss.py", "answer_standard.py"):
                (clone / "scripts" / name).write_bytes((ROOT / "scripts" / name).read_bytes())
            member = "product/dfo-team/charles-audet"

            def tool(name, *args):
                return subprocess.run([sys.executable, "-X", "utf8", f"scripts/{name}.py", *args], cwd=clone, capture_output=True, encoding="utf-8")
            roomy = tool("skill_layout", "ensure", "--member", member, "--reserve", "10")
            self.assertEqual(roomy.returncode, 0, roomy.stderr)
            self.assertNotIn("moved", roomy.stdout)
            full = tool("skill_layout", "ensure", "--member", member, "--reserve", "2000")
            self.assertEqual(full.returncode, 0, full.stdout[-800:] + full.stderr)
            self.assertIn("moved verbatim", full.stdout)
            self.assertTrue((clone / member / "layout.json").is_file())
            loss = tool("check_loss", member)
            self.assertEqual(loss.returncode, 0, loss.stdout)
            self.assertIn("0 removed, 0 weakened, 0 demoted, 0 renumbered", loss.stdout)


if __name__ == "__main__":
    unittest.main()
