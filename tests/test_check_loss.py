"""Seed losses and harmless edits into a small skill and into real ones, and check what the loss gate reports."""

import json
import os
from pathlib import Path
import random
import re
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
4. A failed step is not evidence of a bad model. A small radius is not evidence of convergence either.
5. The run took 9688 evaluations against 13041 parameters [S045 p. 5]; quadratic models beat linear ones [S093 p. 29].
6. Will push back on: tuning before the numerics are fixed; results on one seed; a table that hides failures.
7. Stop at a tolerance of 10⁻⁶ when n > 100. Cost grows as O(n²) per step. *Co-signed.*
8. The noise floor is O(√ε) for a smooth function. Smaller models took under 15 minutes each or were stopped early.

| Anti-pattern | Why | Instead |
|---|---|---|
| Tuning before the numerics are fixed | The best setting then hides the fault | Fix the failures first |

## Heuristics
- **Stop early.** When three rounds bring nothing, stop and say so.

More in [the component file](references/component-a.md). The data is [here](https://example.org/data#page=3).

[thesis]: https://example.org/thesis.pdf#page=12
"""
LEDGER = "## Heuristics\n- **Stop early.** When three rounds bring nothing, stop and say so.\n"
PART = "# Component A\n\nNothing here yet.\n"
FILES = {"SKILL.md": SKILL, "references/component-a.md": PART, "references/research/09-evidence-ledger.md": LEDGER}
ROW = "| Tuning before the numerics are fixed | The best setting then hides the fault | Fix the failures first |\n"


class LossTests(unittest.TestCase):
    def found(self, *edits, files=None):
        text = SKILL
        for old, new in edits:
            self.assertEqual(text.count(old), 1, old)
            text = text.replace(old, new)
        return {kind: found for kind, found in cl.compare(FILES, FILES | {"SKILL.md": text} | (files or {})).items() if found}

    def test_layout_and_formatting_are_not_losses(self):
        self.assertEqual(self.found(), {})
        self.assertEqual(self.found(("Old generated text that may change freely.", "New generated text.")), {})
        self.assertEqual(self.found(("2. Keep the predecessor available for cases outside its range. Compare",
                                     "7. **Keep** the [predecessor](references/component-a.md#y) available for\n   cases outside its range. Compare")), {})

    def test_text_that_moved_was_split_or_joined_is_not_a_loss(self):
        self.assertEqual(self.found((ROW, ""), files={"references/component-a.md": PART + "\n| x | y | z |\n|---|---|---|\n" + ROW}), {})
        listed = "6. Will push back on:\n   - tuning before the numerics are fixed\n   - results on one seed\n   - a table that hides failures\n"
        joined = " and, for the 2026 runs, on every new model. Compare both on the same runs."
        for old, new in (("6. Will push back on: tuning before the numerics are fixed; results on one seed; a table that hides failures.\n", listed),
                         (". Compare both on the same runs.", joined)):
            self.assertEqual(list(self.found((old, new))), ["reworded"], old)

    def test_removed_sentence_row_trigger_and_source(self):
        for old in (" Compare both on the same runs.", ROW, ', "ask Sample"', "[thesis]: https://example.org/thesis.pdf#page=12\n",
                    "[here](https://example.org/data#page=3)"):
            self.assertEqual(list(self.found((old, "here" if old.startswith("[here") else ""))), ["removed"], old)

    def test_a_sentence_cut_short_is_reported(self):
        for old, new in ((" and shrink the radius otherwise", ""), ("; a table that hides failures", ""), ("the predecessor available", "the predecessor"),
                         ("| Fix the failures first |", "| — |")):
            result = self.found((old, new))
            self.assertEqual(list(result), ["shortened"], old)
            self.assertTrue(result["shortened"][0]["lost"]["words"])
        self.assertEqual(list(self.found(("Keep the predecessor available", "Keep the predecessor ready"))), ["reworded"])
        # New words at the end of the sentence do not stand in for one that was dropped in the middle.
        thinned = self.found(("Use the threshold 0.7 for a successful step and shrink", "Use the threshold 0.7 for a step and shrink"),
                             ("otherwise (inferred, not stated by the author)", "otherwise (inferred, not stated by the author), also after a restart"))
        self.assertEqual(list(thinned), ["shortened"])

    def test_lost_condition_key_mark_or_sign_weakens_a_sentence(self):
        for old, new, kind in ((", unless the noise is larger", "", "qualifier"), (" [S014 p. 27]", "", "source key"), (" *Co-signed.*", "", "qualifier"),
                               (" (inferred, not stated by the author)", "", "qualifier"), ("n > 100", "n < 100", "sign"),
                               ("O(√ε)", "O(ε)", "sign"), ("under 15 minutes", "15 minutes", "sign"), ("each or were", "each and were", "qualifier")):
            result = self.found((old, new))
            self.assertEqual(list(result), ["weakened"], old)
            self.assertIn(kind, result["weakened"][0]["lost"])

    def test_a_neighbour_does_not_lend_its_not_or_its_numbers(self):
        self.assertIn("qualifier", self.found(("step is not evidence", "step is evidence"))["weakened"][0]["lost"])
        # Both sentences change, one of them loses its "not".
        result = self.found(("step is not evidence of a bad", "step is evidence of a poor"), ("radius is not evidence", "radius is not proof"))
        self.assertEqual(len(result["weakened"]), 1)
        self.assertIn("renumbered", self.found(("9688 evaluations against 13041", "13041 evaluations against 9688")))
        self.assertIn("weakened", self.found(("[S045 p. 5]; quadratic models beat linear ones [S093 p. 29]", "[S093 p. 29]; quadratic models beat linear ones [S045 p. 5]")))
        self.assertIn("claim", self.found(("quadratic models beat", "quadratic models never beat"))["weakened"][0]["lost"])

    def test_changed_numbers_are_reported_however_written(self):
        for old, new in (("threshold 0.7", "threshold 0.9"), ("10⁻⁶", "10⁻³"), ("O(n²)", "O(n³)"), ("a tenth", "a half"), ("three rounds", "two rounds")):
            self.assertEqual(list(self.found((old, new))), ["renumbered"], old)

    def test_notes_and_files_nothing_links_to_are_storage(self):
        stop = "- **Stop early.** When three rounds bring nothing, stop and say so.\n"
        self.assertEqual(list(self.found((stop, ""))), ["demoted"])
        retyped = {"references/research/09-evidence-ledger.md": LEDGER + "- Anti-pattern: tuning before the numerics are fixed. Why: the best setting then hides the fault. Instead: fix the failures first.\n"}
        self.assertEqual(list(self.found((ROW, ""), files=retyped)), ["demoted"])
        for name in ("references/more.md", "references/archive/component-a.md", "references/a.md"):      # no link, though the name looks familiar
            self.assertEqual(list(self.found((ROW, ""), files={name: "| x | y | z |\n|---|---|---|\n" + ROW})), ["demoted"], name)

    def test_every_copy_counts(self):
        before = {"SKILL.md": "Use 2n+1 points here (derived, not stated).\n\nUse 2n+1 points here (derived, not stated).\n"}
        for after, kind in (("Use 2n+1 points here (derived, not stated).\n\nUse 2n+1 points here.\n", "weakened"), ("Use 2n+1 points here (derived, not stated).\n", "removed")):
            self.assertEqual([k for k, v in cl.compare(before, {"SKILL.md": after}).items() if v], [kind])
        marks = {"SKILL.md": "Take the first rule. [inferred]\n\nTake the second rule. [inferred]\n"}
        self.assertEqual(len(cl.compare(marks, {"SKILL.md": marks["SKILL.md"].replace("second rule. [inferred]", "second rule.")})["weakened"]), 1)

    def test_quoted_lists_are_read_item_by_item(self):
        before = {"SKILL.md": "> - The real supervisor wins over this file.\n> - Run the quick check before the long one.\n> - Say which source a rule has.\n"}
        after = {"SKILL.md": before["SKILL.md"].replace("> - Run the quick check before the long one.\n", "")}
        self.assertEqual(len(cl.compare(before, after)["removed"]), 1)

    def test_a_card_index_kept_by_hand_is_compared(self):
        row = "| S001 | A paper | full |\n"
        for head, kinds in (("Rows are kept by hand.\n", ["removed"]), (cl.MADE_BY_SCRIPT + " from the cards.\n", [])):
            before = {"references/research/07-paper-cards.md": head + "\n| Id | Title | Read |\n|---|---|---|\n" + row}
            after = {name: text.replace(row, "") for name, text in before.items()}
            self.assertEqual([k for k, v in cl.compare(before, after).items() if v], kinds)


class SeededEdits(unittest.TestCase):
    """The same small edit at many places of real skills. Every loss must be reported, no harmless edit may be."""

    COMMIT = "96c9f28"
    FILES = ("product/dfo-team/michael-powell/SKILL.md", "product/milp-team/tobias-achterberg/references/component-branching.md", "teams/dfo-team/SKILL.md")
    LOSSES = {      # name: (what to find, what to put there)
        "negation or qualifier": (r"\b(?:not|no|never|cannot|without|unless|only|except|inferred|derived) |[不未仅只无]", ""),
        "table cell": (r"(?<=\| )[^|\n]*\w[^|\n]*(?= \|)", "—"),
        "sign": (r"(?<=\w )[<>≤≥](?= [\w.])", lambda m: {"<": ">", ">": "<", "≤": "≥", "≥": "≤"}[m[0]]),
        "number": (r"(?<=[a-z=] )\d+(?![\w\-/.])", lambda m: str(int(m[0]) + 1)),
        "number word": (r"\b(?:two|three|four|five|half|tenth)\b", lambda m: "seven"),
        "sentence": (r"(?<=[.!?] )[A-Z][^.!?\n|]{20,}[.!?](?= [A-Z]|\n)", ""),
        "list item": (r"(?m)^\s*(?:[-*]|\d+\.) .+\n(?=\s*(?:[-*]|\d+\.) )", ""),
        "last clause": (r", [a-z][^,.;!?\n|()\[\]]{12,}(?=[.;\n])", ""),
        "adjective": (r"(?<=[a-z] )[a-z]{5,}(?:al|ic|ive|ous|ent|ant|ble|ar) (?=[a-z])", ""),
    }
    HARMLESS = {
        "items joined": (r"(?m)^- ([^\n]+)\n- ([^\n]+)$", r"- \1 \2"),
        "clause added": (r"(?<=[.!?] )[A-Z][^.!?\n|]{30,}(?=[.] [A-Z]|[.]\n)", r"\g<0>, which the runs on forty new models confirmed"),
        "clauses listed": (r"(?m)^- ([^\n|`:]*): ([^\n|`\[;]*); ([^\n|`\[;]*); ([^\n|`\[;]*)$", r"- \1:\n  - \2\n  - \3\n  - \4"),
    }

    def test_seeded_edits(self):
        for name in self.FILES:
            done = subprocess.run(["git", "show", f"{self.COMMIT}:{name}"], cwd=ROOT, capture_output=True)
            if done.returncode:
                self.skipTest(f"commit {self.COMMIT} is not in this clone")
            text = done.stdout.decode("utf-8").replace("\r\n", "\n")
            front = cl.FRONT.match(text)
            start = text.index("answer-standard:end") if "answer-standard:end" in text else front.end() if front else 0
            for wanted, edits in ((True, self.LOSSES), (False, self.HARMLESS)):
                for kind, (pattern, new) in edits.items():
                    places = [m for m in re.finditer(pattern, text) if m.start() > start and not re.search(r"\]\([^)\s]*$", text[:m.start()][-200:])]
                    for place in random.Random(kind).sample(places, min(6, len(places))):
                        put = new(place) if callable(new) else place.expand(new)
                        found = cl.compare({"SKILL.md": text}, {"SKILL.md": text[:place.start()] + put + text[place.end():]})
                        with self.subTest(file=name, edit=kind, at=place[0][:60]):
                            self.assertEqual(any(found[k] for k in cl.DECLARE), wanted)


class DeclarationTests(unittest.TestCase):
    CUT = (" Compare both on the same runs.", "")

    def folders(self, *edits, files=None):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root, text = Path(folder.name), SKILL
        for old, new in edits:
            self.assertEqual(text.count(old), 1, old)
            text = text.replace(old, new)
        for name, content in (("before", FILES), ("now", FILES | {"SKILL.md": text} | (files or {}))):
            for path, body in content.items():
                (root / name / path).parent.mkdir(parents=True, exist_ok=True)
                (root / name / path).write_text(body, encoding="utf-8")
        return root

    def gate(self, root, *options):
        return subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "scripts/check_loss.py"), str(root / "now"), "--before", str(root / "before"),
                               *map(str, options)], capture_output=True, encoding="utf-8")

    def declare(self, root, reason, evidence):
        stub = root / "changes.json"
        self.assertEqual(self.gate(root, "--stub", stub).returncode, 1)
        entries = [e | {"reason": reason, "evidence": evidence} for e in json.loads(stub.read_text(encoding="utf-8"))]
        stub.write_text(json.dumps(entries), encoding="utf-8")
        return self.gate(root, "--declared", stub)

    def test_reasons_need_evidence_that_holds(self):
        ledger = {"references/research/09-evidence-ledger.md": LEDGER + "- Compare both on the same runs.\n"}
        elsewhere = {"references/component-a.md": PART + "\nAlways compare both on the same runs, whatever the budget.\n"}
        number = ("threshold 0.7", "threshold 0.9")
        for edit, files, reason, evidence, code, words in (
            (self.CUT, None, "wrong", "[card S014 p. 28]", 0, "1 declared"),
            (self.CUT, None, "wrong", "", 1, "needs evidence"),
            (self.CUT, None, "wrong", "card S999 p. 999", 1, "no source S999"),
            (self.CUT, None, "wrong", "it reads better", 1, "name the card"),
            (self.CUT, None, "superseded", "condensed to save words, S014", 1, "length is not a reason"),
            (self.CUT, None, "to save words", "x", 1, "skill_layout.py ensure"),
            (self.CUT, None, "duplicate", "SKILL.md", 1, "does not say this"),
            (self.CUT, ledger, "duplicate", "`references/research/09-evidence-ledger.md`", 1, "storage"),
            (self.CUT, ledger, "moved", "references/research/09-evidence-ledger.md", 1, "storage"),
            (number, None, "duplicate", "SKILL.md", 1, "does not say this"),        # the changed sentence is no copy of the old one
            (number, None, "kept", "Use the threshold 0.9 for a successful step", 1, "does not hold"),
            (("; a table that hides failures", ""), None, "kept", "Will push back on: tuning before the numerics are fixed; results on one seed.", 1, "no other words"),
            (self.CUT, None, "moved", str(Path(tempfile.gettempdir()) / "notes.md"), 1, "outside the repository"),
        ):
            done = self.declare(self.folders(edit, files=files), reason, evidence)
            self.assertEqual(done.returncode, code, f"{reason} {evidence}\n{done.stdout}")
            self.assertIn(words, done.stdout)
        # A copy that was there before the edit is a duplicate; new wording that still says it is "kept".
        root = self.folders(self.CUT)
        for side in ("before", "now"):
            (root / side / "references/component-a.md").write_text(elsewhere["references/component-a.md"], encoding="utf-8")
        self.assertEqual(self.declare(root, "duplicate", "references/component-a.md").returncode, 0)
        reworded = ("A small radius is not evidence of convergence either.", "A small radius is not proof that it converged.")
        self.assertEqual(self.declare(self.folders(reworded), "kept", "A small radius is not proof that it converged.").returncode, 0)

    def test_a_reason_covers_only_the_loss_it_was_given_for(self):
        root = self.folders(("threshold 0.7", "threshold 0.9"), self.CUT)
        self.assertEqual(self.declare(root, "wrong", "[card S014 p. 28]").returncode, 0)
        stub, skill = root / "changes.json", root / "now/SKILL.md"
        # One loss is put back, the other sentence is deleted altogether.
        text = SKILL.replace("3. Use the threshold 0.7 for a successful step and shrink the radius otherwise (inferred, not stated by the author).\n", "")
        skill.write_text(text, encoding="utf-8")
        done = self.gate(root, "--declared", stub)
        self.assertEqual(done.returncode, 1, done.stdout)
        self.assertIn("the text is back or was changed again", done.stdout)
        self.gate(root, "--stub", stub)
        self.assertEqual([e["reason"] for e in json.loads(stub.read_text(encoding="utf-8"))], [""])

    def test_reasons_survive_a_second_stub(self):
        root = self.folders(("threshold 0.7", "threshold 0.9"), self.CUT)
        self.declare(root, "wrong", "[card S014 p. 28]")
        (root / "now/SKILL.md").write_text(SKILL.replace(*self.CUT), encoding="utf-8")
        self.gate(root, "--stub", root / "changes.json")
        self.assertEqual([e["reason"] for e in json.loads((root / "changes.json").read_text(encoding="utf-8"))], ["wrong"])

    def test_no_earlier_version_is_not_a_pass(self):
        root = self.folders()
        self.assertEqual(self.gate(root).returncode, 0)
        (root / "empty").mkdir()
        for name in ("nowhere", "empty"):
            done = subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "scripts/check_loss.py"), str(root / "now"), "--before", str(root / name)],
                                  capture_output=True, encoding="utf-8")
            self.assertEqual(done.returncode, 2)

    def test_a_skill_missing_from_a_team_is_reported(self):
        root = self.folders()
        for side in ("before", "now"):
            (root / side / "team.json").write_text("{}", encoding="utf-8")
            (root / side / "SKILL.md").unlink()
            (root / side / "README.md").write_text("The team page says what the team is for.\n", encoding="utf-8")
            for name in ("first", "second"):
                (root / side / name).mkdir()
                (root / side / name / "SKILL.md").write_text(SKILL, encoding="utf-8")
        self.assertEqual(self.gate(root).returncode, 0)
        for name in ("first", "second"):        # the same sentence lost from two skills needs two reasons
            (root / "now" / name / "SKILL.md").write_text(SKILL.replace(*self.CUT), encoding="utf-8")
        self.assertIn("2 undeclared", self.gate(root).stdout)
        (root / "now/first/SKILL.md").write_text(SKILL, encoding="utf-8")
        (root / "now/second/SKILL.md").unlink()
        (root / "now/second").rmdir()
        done = self.gate(root)
        self.assertEqual(done.returncode, 1)
        self.assertIn("the whole skill second", done.stdout)


class CloneTests(unittest.TestCase):
    """In a clone, because migrate compares with git HEAD. Without -X utf8, as the workflow prompts run it."""

    @classmethod
    def setUpClass(cls):
        folder = tempfile.TemporaryDirectory()
        cls.addClassCleanup(folder.cleanup)
        cls.clone = Path(folder.name) / "repo"
        subprocess.run(["git", "clone", "--quiet", "--shared", str(ROOT), str(cls.clone)], check=True)
        for name in ("skill_layout.py", "check_loss.py", "answer_standard.py", "check_links.py"):
            (cls.clone / "scripts" / name).write_bytes((ROOT / "scripts" / name).read_bytes())

    def git(self, *args):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *args], cwd=self.clone, check=True, capture_output=True)

    def tool(self, name, *args):
        environment = {k: v for k, v in os.environ.items() if k not in ("PYTHONUTF8", "PYTHONIOENCODING")}
        return subprocess.run([sys.executable, f"scripts/{name}.py", *args], cwd=self.clone, env=environment, capture_output=True, encoding="utf-8")

    def moved_without_loss(self, member, *options):
        full = self.tool("skill_layout", "ensure", "--member", member, *options)
        self.assertEqual(full.returncode, 0, full.stdout[-800:] + full.stderr)
        self.assertIn("moved verbatim", full.stdout)
        loss = self.tool("check_loss", member)
        self.assertEqual(loss.returncode, 0, loss.stdout)
        check = self.tool("skill_layout", "check", "--member", member)
        self.assertEqual(check.returncode, 0, check.stdout[-800:] + check.stderr)

    def test_full_members_are_moved_before_the_edit_and_nothing_is_lost(self):
        # The first has characters outside a Windows code page, the second bracketed citations that look like links.
        for member, reserve in (("product/nonlinear-team/frank-e-curtis", "1400"), ("product/milp-team/ambros-m-gleixner", "1300")):
            roomy = self.tool("skill_layout", "ensure", "--member", member, "--reserve", "10")
            self.assertEqual(roomy.returncode, 0, roomy.stderr)
            self.assertNotIn("moved", roomy.stdout)
            self.moved_without_loss(member, "--reserve", reserve)

    def test_sources_without_an_introduction_and_routes_written_by_hand(self):
        self.moved_without_loss("product/milp-developer-team/timo-berthold", "--reserve", "500", "--max-words", "5000")
        member = "product/milp-team/tobias-achterberg"      # has a layout; small pages force a split
        self.moved_without_loss(member, "--file-tokens", "2500")
        self.assertIn("| Check the evidence, variants and limits behind a numbered method; Method 1", (self.clone / member / "SKILL.md").read_text(encoding="utf-8"))

    def test_a_roundtable_is_left_alone(self):
        member = "product/optimization-council/council-roundtable"
        done = self.tool("skill_layout", "ensure", "--member", member)
        self.assertEqual(done.returncode, 1)
        self.assertIn("not a researcher skill", done.stderr)
        self.assertFalse(subprocess.run(["git", "status", "--porcelain", "--", member], cwd=self.clone, capture_output=True).stdout)

    def test_what_another_branch_added_is_not_missing_here(self):
        page = self.clone / "teams/dfo-team/SKILL.md"
        here = subprocess.run(["git", "rev-parse", "HEAD"], cwd=self.clone, capture_output=True, encoding="utf-8").stdout.strip()
        self.git("checkout", "-q", "-b", "elsewhere")
        page.write_text(page.read_text(encoding="utf-8") + "\nA rule that only the other branch has so far.\n", encoding="utf-8")
        self.git("commit", "-qm", "rule", "--", "teams/dfo-team/SKILL.md")
        self.git("checkout", "-q", here)
        done = self.tool("check_loss", "teams/dfo-team", "--base", "elsewhere")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)


if __name__ == "__main__":
    unittest.main()
