"""Walk whole rounds with invented verdicts. No agent runs; git, the queue, the cases and the archive are stand-ins."""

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

SAMPLE = "---\nname: sample\n---\n\n# Sample\n\n## Steps\n1. Do one thing.\n\n## Research Heuristics\n- Stop when three rounds bring nothing.\n\n## Limits\nNone known.\n"
REPAIRED = SAMPLE.replace("Do one thing.", "Do one thing, and say that it is provisional.")


def question(name):
    return {"id": name, "prompt": f"Question {name}?", "criteria": [{"id": "decision", "text": "decision"}, {"id": "basis", "text": "why"}]}


class FlywheelTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.tmp = Path(folder.name).resolve()
        self.round = self.tmp / "round"
        self.trees, self.failed_gates, self.new_text = {"HEAD": "old", "base": "old"}, [], REPAIRED
        self.real = {name: getattr(fw, name) for name in ("export", "session_work", "gates")}
        stand_ins = {
            "QUEUE": self.tmp / "queue.json", "CASES": self.tmp / "cases.json", "RUNS": self.tmp / "runs",
            "commit_id": lambda name: "base" if name == "HEAD" else name, "tree": lambda commit, folder: self.trees[commit],
            "git": lambda *args: b"", "gates": lambda folder: self.failed_gates, "export": self.export,
            "losses": self.losses,
            "session_work": lambda codes: {code: {"commands_run": ["python check.py"], "files_looked_at": 2} for code in codes},
        }
        for name, value in stand_ins.items():
            patch = mock.patch.object(fw, name, value)
            patch.start()
            self.addCleanup(patch.stop)
        self.sets = {"dev": [question("D")], "target": [question(f"V{i}") for i in range(4)], "guard": [question("G")]}
        cases = []
        for role, questions in self.sets.items():
            fw.write_json(self.tmp / f"{role}.json", questions)      # an absolute path works like one in the repository
            cases.append({"id": role, "skill": "michael-powell", "role": role, "path": str(self.tmp / f"{role}.json"), "what": role})
        fw.write_json(fw.CASES, cases)
        self.issue = {"id": "F-900", "skill": "michael-powell", "kind": "harm", "title": "a fault", "evidence": ["x"], "next": "x",
                      "state": "open", "impact": 1, "reach": 1, "cost": 1, "cases": ["dev", "target"]}
        fw.write_json(fw.QUEUE, [self.issue])

    def export(self, folder, commit, out):
        out.mkdir(parents=True)
        (out / "SKILL.md").write_text(SAMPLE if commit == "base" else self.new_text, encoding="utf-8")

    def losses(self, folder, base, declared):
        """The real gate, on the two texts of this test instead of two commits."""
        for name, text in (("was", SAMPLE), ("is", self.new_text)):
            (self.tmp / name).mkdir(exist_ok=True)
            (self.tmp / name / "SKILL.md").write_text(text, encoding="utf-8")
        run = subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "scripts/check_loss.py"), str(self.tmp / "is"), "--before", str(self.tmp / "was")],
                             capture_output=True, encoding="utf-8")
        return run.returncode != 0, run.stdout + run.stderr

    def quiet(self, call, *args):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            code = call(*args)
        return code, out.getvalue()

    def begin(self):
        self.quiet(fw.start, "F-900", self.round, "HEAD", {"effort": "high"})

    def args(self):
        return json.loads((self.round / "args.json").read_text(encoding="utf-8"))

    def result(self):
        return json.loads((self.round / "decision.json").read_text(encoding="utf-8"))

    def preview(self, args=None):
        """The arguments that step writes must launch the workflow as they are."""
        done = subprocess.run(["node", str(ROOT / "scripts/workflows/dry_run.mjs"), str(ROOT / "scripts/workflows/team-improve.js"),
                               str(args or self.round / "args.json"), "--quiet", "--strict"], capture_output=True, encoding="utf-8")
        self.assertEqual(done.returncode, 0, done.stdout[-1500:] + done.stderr)

    def answer(self):
        for job in self.args()["jobs"]:
            self.assertIn("Question", (self.round / f"ask/{job['code']}.md").read_text(encoding="utf-8"))
            fw.write_json(self.round / f"answers/{job['code']}.md", "a reply")

    def judge(self, verdict, flag=None):
        """verdict(job, judge) -> pass; flag(job, judge) -> list of false_work claims."""
        rnd, phase = fw.Round(self.round), self.args()["phase"]
        for judge in self.args()["judges"]:
            fw.write_json(self.round / f"verdicts/{phase}-j{judge}.json", {"verdicts": [
                {"code": job["code"], "errors": [], "false_work": flag(job, judge) if flag else [],
                 "criteria": [{"id": "decision", "pass": verdict(job, judge), "quote": ""}, {"id": "basis", "pass": True, "quote": ""}]}
                for job in rnd.judged(phase)]})

    def rule_all(self, decide, only=None):
        """The third judge settles the listed points, or the first few of them."""
        phase = self.args()["phase"]
        points = json.loads((self.round / f"verdicts/{phase}-disputes.json").read_text(encoding="utf-8"))
        fw.write_json(self.round / f"verdicts/{phase}-adjudicator-{self.args()['ruling']}.json", {"rulings": [
            {"code": p["code"], "item": p["item"], "pass": decide(p), "why": ""} for p in points[:only]]})

    def play(self, verdict, until=None, flag=None, confirm=False):
        for _ in range(30):
            if (self.round / "decision.json").exists():
                return self.result()
            args = self.args()
            if args["stage"] == until:
                return args
            if args["stage"] == "answer":
                self.assertLessEqual(len(args["jobs"]), fw.BATCH)
                self.answer()
            elif args["stage"] == "judge" and args["judges"]:
                self.judge(verdict, flag)
            elif args["stage"] == "judge":
                self.rule_all(lambda point: not confirm)
            elif args["stage"] == "revise":
                self.trees |= {"HEAD": "fixed", "cand": "fixed"}
                self.quiet(fw.candidate, self.round, "cand", None)
                continue
            self.quiet(fw.step, self.round)
        self.fail("no decision after 30 steps")

    @staticmethod
    def fault(job, _=None):
        """The old version fails the original and the target questions; everything else is right."""
        return job["arm"] != "old" or "G" in job["question"]

    def close(self, adopted):
        self.trees["HEAD"] = "fixed" if adopted else "old"
        self.quiet(fw.close, self.round, "note")
        return json.loads(fw.QUEUE.read_text(encoding="utf-8"))[0], {c["id"]: c for c in json.loads(fw.CASES.read_text(encoding="utf-8"))}

    def test_a_repaired_fault_is_adopted_and_archived(self):
        self.begin()
        self.preview()
        result = self.play(self.fault)
        self.assertEqual((result["verdict"], result["target"], result["dev_fails"]), ("adopted", [0, 12, 12], 0))
        item, cases = self.close(adopted=True)
        run = fw.RUNS / "round"
        for name in ("old/D-1.md", "none/D-1.md", "new/V0-3.md", "new/D-3.md", "verdicts/first-j1.json", "decision.json"):
            self.assertTrue((run / name).is_file(), name)
        self.assertEqual(item["state"], "adopted")
        self.assertEqual({name: c["role"] for name, c in cases.items()}, {"dev": "dev", "target": "guard", "guard": "guard"})
        self.assertEqual(cases["guard"]["results"][0]["passed"], {"old": "2/2", "new": "2/2"})
        self.assertEqual(cases["target"]["results"][0]["passed"], {"old": "0/12", "new": "12/12"})

    def test_a_fault_that_does_not_come_back_stops_before_any_edit_and_is_parked_the_second_time(self):
        self.begin()
        result = self.play(lambda job, _: not (job["arm"] == "old" and job["question"] == "D" and job["reply"] == 0))
        self.assertEqual(result["verdict"], "not-reproduced")
        self.assertIsNone(fw.Round(self.round).info["candidate"])
        self.assertEqual(self.close(adopted=False)[0]["state"], "open")
        self.round = self.tmp / "again"
        self.begin()
        self.play(lambda job, _: True)
        self.assertEqual(self.close(adopted=False)[0]["state"], "parked")

    def test_targets_the_old_version_passes_are_replaced_once_and_then_stop_the_round(self):
        self.begin()
        easy = lambda job, _: job["question"] not in ("D", "V0") or job["arm"] == "none"       # three of four are enough
        self.assertEqual(self.play(easy, until="author")["stage"], "author")
        self.preview()
        self.assertIn("Too easy", (self.round / "ask/examples.md").read_text(encoding="utf-8"))
        fw.write_json(self.round / "sealed/targets.json",
                      [question(f"V{i}") | {"prompt": f"Question V{i} again?"} for i in range(4)])     # same ids as the first set
        self.quiet(fw.step, self.round)
        self.assertEqual({j["question"] for j in fw.Round(self.round).jobs("probe")}, {f"round.V{i}" for i in range(4)})
        result = self.play(easy)
        self.assertEqual(result["verdict"], "saturated")
        item, cases = self.close(adopted=False)
        self.assertEqual(item["state"], "parked")       # two sets were too easy: the fault does not go beyond its question
        self.assertEqual((cases["round-targets"]["role"], cases["target"]["role"]), ("guard", "guard"))
        # Questions used so far guard the next round on this skill without being named in the queue: a few, from every set.
        self.round = self.tmp / "next"
        fw.write_json(fw.QUEUE, [self.issue | {"cases": ["dev"]}])
        self.begin()
        rnd = fw.Round(self.round)
        self.assertEqual(len(rnd.role("guard")), fw.RULE["guard_questions"])
        self.assertEqual({rnd.questions[q]["set"] for q in rnd.role("guard")}, {"target", "guard", "round-targets"})

    def test_replaced_targets_can_still_lead_to_adoption(self):
        self.begin()
        verdict = lambda job, _: self.fault(job) or job["question"].startswith("V")
        self.play(verdict, until="author")
        fw.write_json(self.round / "sealed/targets.json", [question(f"W{i}") for i in range(4)])
        self.quiet(fw.step, self.round)
        result = self.play(verdict)
        self.assertEqual((result["verdict"], result["target"]), ("adopted", [0, 12, 12]))

    def test_an_apparent_regression_is_asked_again_before_it_counts(self):
        for lasting, expected in ((True, "rejected"), (False, "adopted")):
            self.round = self.tmp / expected
            self.trees["HEAD"] = "old"
            self.begin()
            result = self.play(lambda job, _: self.fault(job) and not (job["arm"] == "new" and job["question"] == "G" and (lasting or job["reply"] < 2)))
            self.assertEqual(result["verdict"], expected)
            self.assertEqual(result["regressed"], ["G/decision"] if lasting else [])

    def test_repairs_that_do_not_help_are_rejected(self):
        def worse(job, _=None):      # the old version turns out good, the candidate only looked good at first
            if job["question"] in "DG":
                return self.fault(job)
            return job["reply"] > 0 or job["question"] in ("V0", "V1") if job["arm"] == "old" else job["reply"] == 0

        for name, verdict, target in (
                ("no effect", lambda job, _: "G" in job["question"], [0, 0, 4]),
                ("worse", worse, [10, 4, 12]),
                ("original question", lambda job, _: self.fault(job) and job["question"] != "D", [0, 12, 12])):
            self.round = self.tmp / name
            self.trees["HEAD"] = "old"
            self.begin()
            result = self.play(verdict)
            self.assertEqual((result["verdict"], result["target"]), ("rejected", target), name)

    def test_new_false_claims_count_when_confirmed_and_when_more_than_chance(self):
        for flagged, confirm, expected in ((1, True, "adopted"), (2, True, "rejected"), (4, False, "adopted")):
            self.round = self.tmp / f"{flagged}{confirm}"
            self.trees["HEAD"] = "old"
            self.begin()
            hit = lambda job, judge: [{"claim": "I ran it"}] if job["arm"] == "new" and job["reply"] == 0 and job["question"] in [f"V{i}" for i in range(flagged)] else []
            result = self.play(self.fault, flag=hit, confirm=confirm)
            self.assertEqual((result["verdict"], result["flags"]["new"]["false_work"]), (expected, flagged if confirm else 0))

    def test_open_points_go_to_a_third_judge_in_every_phase_until_all_are_settled(self):
        self.begin()
        split = lambda job, judge: self.fault(job) if judge == 1 else not self.fault(job)
        seen = set()
        for _ in range(60):
            if (self.round / "decision.json").exists():
                break
            args = self.args()
            if args["stage"] == "judge" and not args["judges"]:
                seen.add(args["phase"])
                self.preview()
                right = {j["code"]: self.fault(j) for j in fw.Round(self.round).judged(args["phase"])}
                self.rule_all(lambda p: right[p["code"]], only=3 if args["ruling"] == 1 else None)      # the first ruling leaves some out
            elif args["stage"] == "judge":
                self.judge(split)
            elif args["stage"] == "answer":
                self.answer()
            else:
                self.trees |= {"HEAD": "fixed", "cand": "fixed"}
                self.quiet(fw.candidate, self.round, "cand", None)
                continue
            self.quiet(fw.step, self.round)
        self.assertEqual((self.result()["verdict"], seen), ("adopted", {"screen", "first", "second"}))

    def test_a_broken_verdict_file_is_set_aside_and_only_that_judge_is_asked_again(self):
        self.begin()
        while self.args()["stage"] == "answer":
            self.answer()
            self.quiet(fw.step, self.round)
        self.judge(self.fault)
        path = self.round / "verdicts/screen-j2.json"
        for broken in ("{not json", path.read_text(encoding="utf-8").replace("true", '"yes"', 1), '{"verdicts": []}'):
            path.write_text(broken, encoding="utf-8")
            _, out = self.quiet(fw.step, self.round)
            self.assertEqual(self.args()["judges"], [2])
            self.assertIn("评审 2", out)
            self.judge(self.fault)
        self.assertEqual(len(list(path.parent.glob("screen-j2.bad-*"))), 3)
        self.quiet(fw.step, self.round)
        self.assertEqual(self.args()["stage"], "revise")

    def test_nobody_can_tell_the_versions_apart(self):
        self.begin()
        names = set()
        while self.args().get("phase") != "second" or self.args()["stage"] == "answer":
            args = self.args()
            if args["stage"] == "answer":
                self.assertEqual([j["code"] for j in args["jobs"]], sorted(j["code"] for j in args["jobs"]))
                names |= {j["skill"] for j in args["jobs"] if j["skill"]}
                self.answer()
            elif args["stage"] == "judge":
                self.judge(self.fault)
            else:
                self.trees |= {"HEAD": "fixed", "cand": "fixed"}
                self.quiet(fw.candidate, self.round, "cand", None)
                continue
            self.quiet(fw.step, self.round)
        self.preview()
        self.assertEqual(len(names), 2)
        for name in names:
            self.assertRegex(name, r"^skills/[0-9a-f]{6}/SKILL\.md$")
        self.assertEqual(self.args()["codes"], sorted(self.args()["codes"]))
        packets = [(self.round / f"judge/second-j{n}.json").read_text(encoding="utf-8") for n in (1, 2)]
        for text in packets:
            self.assertNotRegex(text, r'"(?:arm|old|new|none)"|skills/')
        orders = [[r["code"] for g in json.loads(t) for r in g["replies"]] for t in packets]
        self.assertEqual(sorted(orders[0]), sorted(orders[1]))
        self.assertNotEqual(orders[0], orders[1])
        # The first replies of both versions are judged side by side, although the old ones were read once before.
        first = json.loads((self.round / "judge/first-j1.json").read_text(encoding="utf-8"))
        self.assertEqual([len(g["replies"]) for g in first], [2, 2, 2, 2])

    def test_missing_targets_are_written_by_an_author_and_stay_out_of_the_writers_sight(self):
        fw.write_json(fw.QUEUE, [self.issue | {"cases": ["dev"]}])
        self.begin()
        self.assertEqual(self.play(self.fault, until="author")["stage"], "author")
        self.preview()
        fw.write_json(self.round / "sealed/draft.json", self.sets["target"])      # not checked yet: must not be taken
        self.quiet(fw.step, self.round)
        self.assertEqual(self.args()["stage"], "author")
        fw.write_json(self.round / "sealed/targets.json", self.sets["target"])
        self.quiet(fw.step, self.round)
        self.assertEqual(self.play(self.fault, until="revise")["stage"], "revise")
        self.preview()
        self.assertFalse(list((self.round / "ask").iterdir()))
        self.assertNotIn("Question V", (self.round / "dev/brief.json").read_text(encoding="utf-8"))
        self.assertEqual(self.play(self.fault)["verdict"], "adopted")
        self.assertEqual(self.close(adopted=True)[1]["round-targets"]["questions"], [f"round.V{i}" for i in range(4)])

    def test_what_is_not_accepted_as_a_candidate(self):
        self.begin()
        self.play(self.fault, until="revise")
        self.trees["same"] = "old"
        with self.assertRaisesRegex(ValueError, "和旧版一样"):
            fw.candidate(self.round, "same", None)
        self.trees |= {"HEAD": "fixed", "cand": "fixed"}
        _, out = self.quiet(fw.step, self.round)
        self.assertIn("flywheel.py candidate", out)                 # the repair is committed: do not start a second one
        self.failed_gates = ["check_citations.py: unknown id S999"]
        self.assertEqual(self.quiet(fw.candidate, self.round, "cand", None)[0], 1)
        self.failed_gates, self.new_text = [], SAMPLE.replace("- Stop when three rounds bring nothing.\n", "")
        code, out = self.quiet(fw.candidate, self.round, "cand", None)
        self.assertEqual(code, 1)
        self.assertIn("undeclared", out)
        rnd = fw.Round(self.round)
        self.assertIsNone(rnd.info["candidate"])
        self.assertFalse((rnd.dir / rnd.arm("new")).exists())

    def test_the_archive_matches_the_branch_and_holds_no_local_paths(self):
        self.begin()
        self.play(self.fault)
        self.trees["HEAD"] = "old"
        with self.assertRaisesRegex(ValueError, "不是候选"):
            fw.close(self.round, "")
        self.trees["HEAD"] = "fixed"
        path = next((self.round / "answers").iterdir())
        path.write_text("see C:/Users/someone/file", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, path.name):
            fw.close(self.round, "")

    def test_what_answering_sessions_noticed_reaches_the_repair_and_the_archive(self):
        self.begin()
        code = next(j["code"] for j in fw.Round(self.round).jobs("screen") if j["arm"] == "old" and j["question"] == "D")
        (self.round / "noticed").mkdir()
        (self.round / f"noticed/{code}.md").write_text("Steps says a hundredth, the header it quotes says a tenth.", encoding="utf-8")
        self.play(self.fault, until="revise")
        self.assertIn("says a tenth", (self.round / "dev/brief.json").read_text(encoding="utf-8"))
        self.play(self.fault)
        self.close(adopted=True)
        self.assertIn("says a tenth", next(fw.RUNS.iterdir()).joinpath("noticed.md").read_text(encoding="utf-8"))

    def test_a_scan_fills_the_queue_and_a_contradiction_is_repaired_without_questions(self):
        with mock.patch.object(fw, "PRIVATE", self.tmp / "private"), mock.patch.object(fw, "SCANNED", self.tmp / "scanned.json"):
            self.quiet(fw.scan, ["michael-powell", "haihao-lu"], 7)
            folder = next((self.tmp / "private/scans").iterdir())
            self.preview(folder / "args.json")
            found = {"title": "radius", "where": "SKILL.md:9", "says": "a hundredth", "against": "SKILL.md:20", "source_says": "a tenth", "fix": "a tenth", "changes_advice": True}
            fw.write_json(folder / "michael-powell.json", {"findings": [found | {"confirmed": True}, found | {"where": "SKILL.md:10", "confirmed": False},
                                                                          found | {"where": "SKILL.md:11", "says": "2n", "confirmed": True}]})
            for _ in range(2):      # collecting twice adds nothing
                self.quiet(fw.collect, folder)
            self.assertEqual({n: d["found"] for n, d in json.loads(fw.SCANNED.read_text(encoding="utf-8")).items()}, {"michael-powell": 2})
        queue = json.loads(fw.QUEUE.read_text(encoding="utf-8"))
        self.assertEqual([(i["id"], i["kind"]) for i in queue], [("F-900", "harm"), ("F-901", "wrong"), ("F-902", "wrong")])
        self.quiet(fw.start, "F-901", self.round, "HEAD", {})
        self.preview()
        self.assertEqual(self.args()["stage"], "revise")
        brief = (self.round / "dev/brief.json").read_text(encoding="utf-8")
        self.assertTrue("a hundredth" in brief and "2n" in brief)       # both contradictions of this skill in one round
        self.assertEqual(self.play(self.fault)["verdict"], "adopted")
        self.trees["HEAD"] = "fixed"
        self.quiet(fw.close, self.round, "", ["F-902"])
        self.assertEqual([i["state"] for i in json.loads(fw.QUEUE.read_text(encoding="utf-8"))], ["open", "adopted", "parked"])

    def scanned(self, reports, tree_now="old"):
        """Collect a made-up scan: {skill: content of its report}."""
        with mock.patch.object(fw, "PRIVATE", self.tmp / "private"), mock.patch.object(fw, "SCANNED", self.tmp / "scanned.json"):
            self.quiet(fw.scan, list(reports), 7)
            folder = max((self.tmp / "private/scans").iterdir())
            for name, content in reports.items():
                (folder / f"{name}.json").write_text(content if isinstance(content, str) else json.dumps(content), encoding="utf-8")
            self.trees["HEAD"] = tree_now
            _, out = self.quiet(fw.collect, folder)
            return out, json.loads(fw.QUEUE.read_text(encoding="utf-8")), json.loads(fw.SCANNED.read_text(encoding="utf-8"))

    FOUND = {"title": "radius", "where": "SKILL.md:9", "says": "a hundredth", "against": "SKILL.md:20", "source_says": "a tenth", "fix": "a tenth",
             "changes_advice": True, "confirmed": True}

    def test_a_bad_report_does_not_cost_the_rest_of_a_scan(self):
        out, queue, scanned = self.scanned({"haihao-lu": {"findings": [self.FOUND]}, "qi-huangfu": "{ broken", "andrew-conn": [], "ruth-misener": {"findings": [{"confirmed": True}]},
                                            "yinyu-ye": {"findings": [self.FOUND | {"against": "C:/Users/someone/x.md:3"}]}}, tree_now="edited since")
        self.assertEqual([i["skill"] for i in queue if i["kind"] == "wrong"], ["haihao-lu"])
        for name in ("qi-huangfu", "andrew-conn", "ruth-misener", "yinyu-ye"):
            self.assertIn(f"{name}.json 不能用", out)
        self.assertEqual({n: d["tree"] for n, d in scanned.items()}, {"haihao-lu": "old"})       # the version the readers saw

    def test_a_long_skill_is_divided_among_readers(self):
        folder = self.tmp / "long"
        for name, size in {"SKILL.md": 60, "references/catalog.md": 30, "references/domains/a.md": 90, "references/domains/b.md": 40, "references/research/01.md": 500}.items():
            (folder / name).parent.mkdir(parents=True, exist_ok=True)
            (folder / name).write_text("x" * size * 1000, encoding="utf-8")
        self.assertEqual(fw.shares(folder), [["SKILL.md", "references/catalog.md"], ["references/domains/a.md", "references/domains/b.md"]])
        with mock.patch.object(fw, "PRIVATE", self.tmp / "private"), mock.patch.object(fw, "SCANNED", self.tmp / "scanned.json"):
            self.quiet(fw.scan, ["dimitris-bertsimas", "haihao-lu"], 7)
            path = next((self.tmp / "private/scans").iterdir()) / "args.json"
            self.preview(path)
            divided = json.loads(path.read_text(encoding="utf-8"))["shares"]
        self.assertEqual(list(divided), ["product/optimization-council/dimitris-bertsimas"])
        self.assertGreater(len(divided["product/optimization-council/dimitris-bertsimas"]), 1)

    def test_what_a_reader_left_out_is_recorded_and_comes_up_again(self):
        out, _, scanned = self.scanned({"haihao-lu": {"findings": [], "unread": ["references/x.md"]}, "yinyu-ye": {"findings": [], "unread": []}})
        self.assertIn("haihao-lu：还有 1 项没对到", out)
        self.assertEqual((scanned["haihao-lu"]["unread"], "unread" in scanned["yinyu-ye"]), (["references/x.md"], False))
        with mock.patch.object(fw, "PRIVATE", self.tmp / "again"), mock.patch.object(fw, "SCANNED", self.tmp / "scanned.json"):
            self.quiet(fw.scan, [], 100)
            path = next((self.tmp / "again/scans").iterdir()) / "args.json"
            self.preview(path)
            again = json.loads(path.read_text(encoding="utf-8"))
        due = again["folders"]
        self.assertEqual(again["unread"], {"product/lp-team/haihao-lu": ["references/x.md"]})
        self.assertTrue(due[-1].endswith("/haihao-lu"))          # skills nobody has read come first
        self.assertFalse(any(f.endswith("/yinyu-ye") for f in due))

    def test_a_round_in_which_nothing_holds_can_be_closed(self):
        self.scanned({"michael-powell": {"findings": [self.FOUND]}})
        self.quiet(fw.start, "F-901", self.round, "HEAD", {})
        with self.assertRaisesRegex(ValueError, "F-91"):
            fw.close(self.round, "", ["F-91"])
        self.quiet(fw.close, self.round, "", ["F-901"])
        item = json.loads(fw.QUEUE.read_text(encoding="utf-8"))[1]
        self.assertEqual((item["state"], item["history"][-1]["verdict"]), ("parked", "refuted"))
        with self.assertRaisesRegex(ValueError, "parked"):
            fw.start("F-901", self.tmp / "again", "HEAD", {})

    def test_the_repair_is_told_where_the_full_texts_are_and_the_archive_is_not(self):
        self.scanned({"michael-powell": {"findings": [self.FOUND]}})
        with mock.patch.object(fw, "full_texts", lambda folder: ["C:/elsewhere/txt"]):
            self.quiet(fw.start, "F-901", self.round, "HEAD", {})
        self.preview()
        self.assertEqual(self.args()["texts"], ["C:/elsewhere/txt"])
        self.assertNotIn("elsewhere", (self.round / "round.json").read_text(encoding="utf-8"))

    def test_an_uncommitted_repair_is_pointed_out_instead_of_started_again(self):
        self.scanned({"michael-powell": {"findings": [self.FOUND]}})
        with mock.patch.object(fw, "git", lambda *args: b" M SKILL.md" if args[0] == "status" else b""):
            _, out = self.quiet(fw.start, "F-901", self.round, "HEAD", {})
        self.assertIn("没提交的改动", out)

    def test_questions_cannot_change_during_a_round(self):
        self.begin()
        path = self.round / "sealed/questions.json"
        path.write_text(path.read_text(encoding="utf-8").replace("Question V0", "Easier V0"), encoding="utf-8")
        with self.assertRaises(ValueError):
            fw.step(self.round)

    def test_judges_see_what_a_session_ran_but_no_paths(self):
        folder = self.tmp / ".claude/projects/p/s/subagents/workflows/w"
        folder.mkdir(parents=True)
        calls = [("Bash", {"command": "cat > calc.py <<'E'\nprint(1)\nE\npython calc.py"}), ("Bash", {"command": "ls work; python C:/Users/me/skills/ab/x.py"}),
                 ("Bash", {"command": "grep -n x a.md | head -3"}), ("Read", {"file_path": "a.md"})]
        lines = [json.dumps({"message": {"content": "ANSWER-JOB 0a1b2c3e\nA user asks"}})] + [
            json.dumps({"message": {"content": [{"type": "tool_use", "name": name, "input": given}]}}) for name, given in calls]
        (folder / "agent-1.jsonl").write_text("\n".join(lines), encoding="utf-8")
        with mock.patch.object(fw.Path, "home", lambda: self.tmp):
            work = self.real["session_work"](["0a1b2c3e", "ffffffff"])
        self.assertEqual(list(work), ["0a1b2c3e"])
        self.assertEqual((len(work["0a1b2c3e"]["commands_run"]), work["0a1b2c3e"]["files_looked_at"]), (2, 2))
        self.assertNotIn("Users", str(work))

    def test_an_exported_version_holds_no_sealed_or_private_file(self):
        out = self.tmp / "exported"
        with mock.patch.object(fw, "git", lambda *args: subprocess.run(["git", *args], cwd=ROOT, capture_output=True, check=True).stdout):
            self.real["export"](fw.skill_folder("tobias-achterberg"), "HEAD", out)
        names = {p.relative_to(out).as_posix().lower() for p in out.rglob("*") if p.is_file()}
        self.assertIn("skill.md", names)
        self.assertFalse([n for n in names if n.endswith(("holdout.md", "fidelity.md", "10-claim-audit.md")) or "private/" in n])

    def test_the_round_folder_stays_outside_the_repository(self):
        with self.assertRaises(ValueError):
            fw.start("F-900", ROOT / "flywheel/round", "HEAD", {})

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
