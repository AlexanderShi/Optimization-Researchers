"""Run the ledger gate against actual before/after files, without a model."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECK = Path(__file__).resolve().parents[1] / "scripts" / "check_ledger.py"
RULE = "Reject only if the residual exceeds 0.01 [S012 p. 9].\n"
LIMIT = "  This test applies only after rescaling.\n"


class LedgerMoveTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.old = self.root / "before.md"
        self.old_ledger = self.root / "before-09.md"
        self.core = self.root / "SKILL.md"
        self.ledger = self.root / "09-evidence-ledger.md"
        self.old.write_text("# Method\n" + RULE + LIMIT, encoding="utf-8", newline="\r\n")
        self.old_ledger.write_text("", encoding="utf-8")
        self.core.write_text("# Method\n[Evidence](09-evidence-ledger.md#tests)\n", encoding="utf-8")
        self.move(RULE + LIMIT)

    def move(self, text):
        self.ledger.write_text("## Tests\n" + text, encoding="utf-8", newline="\n")

    def check(self, expected, *args, strict=True):
        cmd = [sys.executable, "-X", "utf8", CHECK, self.root, "--ledger", self.ledger,
               "--before", self.old, "--before-ledger", self.old_ledger, *args]
        if strict:
            cmd.append("--verbatim")
        result = subprocess.run(cmd, capture_output=True, encoding="utf-8")
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)

    def test_moved_lines_with_new_pointer_and_different_line_endings(self):
        self.check(0)

    def test_unchanged_citation_cannot_mask_lost_condition_or_number(self):
        self.move(RULE)
        self.check(0, strict=False)  # Existing gate still permits edits during synthesis.
        self.check(1)
        self.move(RULE.replace("0.01", "0.1") + LIMIT)
        self.check(1)

    def test_existing_ledger_copy_cannot_count_twice(self):
        self.old_ledger.write_text(LIMIT, encoding="utf-8")
        self.check(1)
        self.move(LIMIT + RULE + LIMIT)
        self.check(0)

    def test_old_ledger_detail_must_remain_in_ledger(self):
        other = "Prior exception.\n"
        self.old_ledger.write_text(other, encoding="utf-8")
        self.core.write_text("# Method\n" + other, encoding="utf-8")
        self.check(1)

    def test_cannot_waive_or_lose_baseline(self):
        self.check(2, "--allow", "frontmatter")
        self.check(2, "--before-ledger", self.ledger)
        self.old_ledger.unlink()
        self.check(2)

    def test_broken_pointer_still_fails(self):
        self.core.write_text("# Method\n[Evidence](09-evidence-ledger.md#unknown)\n", encoding="utf-8")
        self.check(1)

    def test_move_without_pointer_fails_but_no_op_needs_none(self):
        self.core.write_text("# Method\n", encoding="utf-8")
        self.check(1)
        self.core.write_bytes(self.old.read_bytes())
        self.ledger.unlink()
        self.check(0)


if __name__ == "__main__":
    unittest.main()
