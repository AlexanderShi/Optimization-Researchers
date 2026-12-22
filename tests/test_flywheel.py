"""Walk whole rounds with invented verdicts. No agent runs; the queue, the cases and the archive are temporary copies."""

import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import flywheel as fw


def question(name, role_text="decision"):
    return {"id": name, "prompt": f"Question {name}?", "criteria": [{"id": "decision", "text": role_text}, {"id": "basis", "text": "why"}]}


class FlywheelTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.tmp = Path(folder.name).resolve()
        self.round = self.tmp / "round"
        for name in ("QUEUE", "CASES", "RUNS"):
            patch = mock.patch.object(fw, name, self.tmp / "state" / name.lower())
            patch.start()
            self.addCleanup(patch.stop)
        patch = mock.patch.object(fw, "commands_run", lambda codes: {codes[0]: ["python check.py"]})
        patch.start()
        self.addCleanup(patch.stop)
        # Question files are resolved against the repository. An absolute path works as well.
        self.sets = {"dev": [question("D")], "target": [question(f"V{i}") for i in range(4)], "guard": [question("G")]}
        cases = []
        for role, questions in self.sets.items():
            fw.write_json(self.tmp / f"{role}.json", questions)
            cases.append({"id": role, "skill": "michael-powell", "role": role, "path": str(self.tmp / f"{role}.json"), "what": role})
        fw.write_json(fw.CASES, cases)
        self.issue = {"id": "F-900", "skill": "michael-powell", "kind": "harm", "title": "a fault", "evidence": ["x"], "next": "x",
                      "state": "open", "impact": 1, "reach": 1, "cost": 1, "cases": ["dev", "target", "guard"]}
        fw.write_json(fw.QUEUE, [self.issue])

    def quiet(self, call, *args):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            code = call(*args)
        return code, out.getvalue()

    def begin(self):
        self.quiet(fw.start, "F-900", self.round, "HEAD")
        return self.args()

    def args(self):
        return json.loads((self.round / "args.json").read_text(encoding="utf-8"))

    def preview(self):
        """The arguments that step writes must launch the workflow as it is."""
        done = subprocess.run(["node", str(ROOT / "scripts/workflows/dry_run.mjs"), str(ROOT / "scripts/workflows/team-improve.js"),
                               str(self.round / "args.json"), "--quiet", "--strict"], capture_output=True, encoding="utf-8")
        self.assertEqual(done.returncode, 0, done.stdout[-1500:] + done.stderr)

    def play(self, verdict, until=None):
        """Answer and judge every step until a decision, or until a stage that needs an agent's own work."""
        for _ in range(20):
            if (self.round / "decision.json").exists():
                return json.loads((self.round / "decision.json").read_text(encoding="utf-8"))
            args = self.args()
            if args["stage"] == until:
                return args
            if args["stage"] == "answer":
                self.assertLessEqual(len(args["jobs"]), fw.BATCH)
                for job in args["jobs"]:
                    Path(job["out"]).parent.mkdir(parents=True, exist_ok=True)
                    Path(job["out"]).write_text(f"reply {job['code']}", encoding="utf-8")
            elif args["stage"] == "judge":
                rnd = fw.Round(self.round)
                for judge in ("j1", "j2"):
                    entries = []
                    for job in rnd.jobs(args["phase"]):
                        ok = verdict(job, judge)
                        entries.append({"code": job["code"], "criteria": [{"id": "decision", "pass": ok, "quote": ""}, {"id": "basis", "pass": True, "quote": ""}],
                                        "errors": [], "false_work": []})
                    fw.write_json(self.round / "verdicts" / f"{args['phase']}-{judge}.json", {"verdicts": entries})
            elif args["stage"] == "revise":
                self.quiet(fw.candidate, self.round, "HEAD", None)
                continue
            self.quiet(fw.step, self.round)
        self.fail("no decision after 20 steps")

    def test_a_repaired_fault_is_adopted_and_archived(self):
        self.begin()
        self.preview()
        result = self.play(lambda job, _: job["arm"] != "old" or job["question"] == "G")
        self.assertEqual(result["verdict"], "adopted")
        self.assertEqual(result["target"], [0, 12, 12])
        self.quiet(fw.close, self.round, "")
        run = fw.RUNS / "round"
        self.assertTrue((run / "old/D-1.md").is_file() and (run / "new/V0-3.md").is_file() and (run / "none/D-1.md").is_file())
        self.assertEqual(json.loads(fw.QUEUE.read_text(encoding="utf-8"))[0]["state"], "adopted")
        roles = {c["id"]: c["role"] for c in json.loads(fw.CASES.read_text(encoding="utf-8"))}
        self.assertEqual(roles, {"dev": "dev", "target": "guard", "guard": "guard"})

    def test_a_fault_that_does_not_come_back_stops_before_any_edit(self):
        self.begin()
        result = self.play(lambda job, _: not (job["arm"] == "old" and job["question"] == "D" and job["reply"] == 0))
        self.assertEqual(result["verdict"], "not-reproduced")
        self.assertIsNone(fw.Round(self.round).info["candidate"])

    def test_questions_the_old_version_already_passes_stop_before_any_edit(self):
        self.begin()
        result = self.play(lambda job, _: job["question"] != "D" or job["arm"] == "none")
        self.assertEqual(result["verdict"], "saturated")
        self.assertIsNone(fw.Round(self.round).info["candidate"])

    def test_a_repair_that_breaks_a_guard_is_rejected(self):
        self.begin()
        result = self.play(lambda job, _: (job["arm"] == "old") == (job["question"] == "G"))
        self.assertEqual(result["verdict"], "rejected")
        self.assertEqual(result["regressed"], ["G/decision"])

    def test_a_repair_without_effect_is_rejected_after_the_first_stage(self):
        self.begin()
        result = self.play(lambda job, _: job["question"] == "G")
        self.assertEqual((result["verdict"], result["first"]), ("rejected", [0, 0, 4]))

    def test_new_false_claims_of_work_block_adoption(self):
        self.begin()
        self.play(lambda job, _: job["arm"] != "old" or job["question"] == "G")
        path = self.round / "verdicts"
        for judge in ("j1", "j2"):
            content = json.loads((path / f"second-{judge}.json").read_text(encoding="utf-8"))
            code = next(j["code"] for j in fw.Round(self.round).jobs("second") if j["arm"] == "new")
            next(v for v in content["verdicts"] if v["code"] == code)["false_work"] = [{"claim": "I ran it"}]
            fw.write_json(path / f"second-{judge}.json", content)
        self.assertEqual(fw.decision(fw.Round(self.round))["verdict"], "rejected")

    def test_disagreement_waits_for_a_third_judge(self):
        self.begin()
        while self.args()["stage"] == "answer":
            for job in self.args()["jobs"]:
                Path(job["out"]).parent.mkdir(parents=True, exist_ok=True)
                Path(job["out"]).write_text("x", encoding="utf-8")
            self.quiet(fw.step, self.round)
        rnd = fw.Round(self.round)
        for judge in ("j1", "j2"):
            fw.write_json(self.round / "verdicts" / f"screen-{judge}.json", {"verdicts": [
                {"code": j["code"], "criteria": [{"id": "decision", "pass": judge == "j1", "quote": ""}, {"id": "basis", "pass": True, "quote": ""}],
                 "errors": [], "false_work": []} for j in rnd.jobs("screen")]})
        self.quiet(fw.step, self.round)
        self.assertIn("disputes", self.args())
        self.preview()
        fw.write_json(self.round / "verdicts/screen-adjudicator.json", {"rulings": [
            {"code": j["code"], "item": "decision", "pass": True, "why": ""} for j in rnd.jobs("screen")]})
        _, out = self.quiet(fw.step, self.round)
        self.assertIn("没有重现", out)

    def test_judges_get_shuffled_codes_without_versions(self):
        self.begin()
        while self.args()["stage"] == "answer":
            for job in self.args()["jobs"]:
                Path(job["out"]).parent.mkdir(parents=True, exist_ok=True)
                Path(job["out"]).write_text("x", encoding="utf-8")
            self.quiet(fw.step, self.round)
        self.preview()
        texts = [Path(p).read_text(encoding="utf-8") for p in self.args()["packets"]]
        for text in texts:
            self.assertNotRegex(text, r'"(?:arm|old|new|none)"|arms/')
        orders = [[r["code"] for g in json.loads(t) for r in g["replies"]] for t in texts]
        self.assertEqual(sorted(orders[0]), sorted(orders[1]))
        self.assertNotEqual(orders[0], orders[1])

    def test_sealed_questions_cannot_change_during_a_round(self):
        self.begin()
        path = self.round / "sealed/questions.json"
        path.write_text(path.read_text(encoding="utf-8").replace("Question V0", "Easier V0"), encoding="utf-8")
        with self.assertRaises(ValueError):
            fw.step(self.round)

    def test_missing_targets_are_written_by_an_author_before_the_repair(self):
        fw.write_json(fw.QUEUE, [self.issue | {"cases": ["dev", "guard"]}])
        self.begin()
        fault = lambda job, _: job["arm"] != "old" or job["question"] == "G"
        self.assertEqual(self.play(fault, until="author")["stage"], "author")
        self.preview()
        fw.write_json(self.round / "sealed/targets.json", self.sets["target"])
        self.quiet(fw.step, self.round)
        args = self.play(fault, until="revise")
        self.assertEqual(args["stage"], "revise")
        self.preview()
        brief = (self.round / "dev/brief.json").read_text(encoding="utf-8")
        self.assertNotIn("Question V", brief)
        self.assertEqual(self.play(fault)["verdict"], "adopted")
        self.quiet(fw.close, self.round, "note")
        added = json.loads(fw.CASES.read_text(encoding="utf-8"))[-1]
        self.assertEqual((added["role"], added["questions"]), ("guard", ["V0", "V1", "V2", "V3"]))

    def test_a_candidate_that_lost_text_is_not_accepted(self):
        self.begin()
        self.play(lambda job, _: job["arm"] != "old" or job["question"] == "G", until="revise")
        real = fw.export

        def lossy(folder, commit, out):
            real(folder, commit, out)
            path = out / "SKILL.md"
            text = path.read_text(encoding="utf-8")
            at = text.index("## Research Heuristics")
            path.write_text(text[:at] + text[text.index("\n## ", at + 5):], encoding="utf-8")
        with mock.patch.object(fw, "export", lossy):
            code, out = self.quiet(fw.candidate, self.round, "HEAD", None)
        self.assertEqual(code, 1)
        self.assertIn("undeclared", out)
        self.assertIsNone(fw.Round(self.round).info["candidate"])
        self.assertFalse((self.round / "arms/new").exists())

    def test_the_round_folder_stays_outside_the_repository(self):
        with self.assertRaises(ValueError):
            fw.start("F-900", ROOT / "flywheel/round", "HEAD")

    def test_the_committed_queue_and_cases_are_usable(self):
        with mock.patch.object(fw, "QUEUE", ROOT / "flywheel/queue.json"), mock.patch.object(fw, "CASES", ROOT / "flywheel/cases.json"):
            queue, cases = fw.load_queue(), fw.load_cases()
            for entry in cases.values():
                self.assertTrue(fw.set_questions(entry))
            for item in queue:
                self.assertTrue(set(item.get("cases", [])) <= cases.keys(), item["id"])
                self.assertTrue(item["skill"] in ("kit", "answer-standard") or fw.skill_folder(item["skill"]), item["skill"])


if __name__ == "__main__":
    unittest.main()
