# Skill flywheel

English | [中文](README.md)

A loop that keeps the skills in this repository improving: start from a real error, repair one thing, verify it, adopt or withdraw it by a rule written down beforehand, and keep the used questions as a guard against regressions.

Say "run one flywheel round" to Claude to start. To see where things stand, run `python3 scripts/flywheel.py status`.

## Two kinds of error, two ways to repair them

| What is wrong | How it is verified | Cost |
|---|---|---|
| **The text contradicts itself or the source it cites** (`wrong`) | The source decides: one writer repairs one place, others read it against the source until one has nothing to say, and it is adopted when every gate passes | 2 to 6 sessions per skill, see the cost below |
| **A weakness of the replies** (worse with the skill, `harm`; the material is there but not used, `gap`) | No single sentence is to blame, so only a blind test tells: the full turn below | about 45 replies |

When there are no new faults from real use, `flywheel.py scan` looks for the first kind itself. It takes seven skills that have not been checked, one reader each compares the text with the skill's own cards and ledger (several readers divide a very long one), others try to refute what was found, and what stands goes into the queue. What a reader did not get to is kept in [scanned.json](scanned.json), and the next scan starts there. The wheel therefore turns even when the queue is empty.

All 47 skills have been read once. On 2026-12-21 seven were checked and 24 of 32 suspected contradictions stood; on 2026-12-22 the other 40, where 256 of 350 stood, 161 of them such that a reader who follows the text would decide differently. All were repaired. The usual origin was the same both times: a condition, an exception or a scope that made the sentence true had been dropped when the source was condensed. One reading is not full coverage: each of the 40 still has statements whose card nobody opened.

## One turn with a blind test

```mermaid
flowchart LR
  A[Collect signals] --> B[Queue]
  B --> C[Reproduce the fault]
  C -->|not reproduced| B
  C --> D[Old version sits the target questions]
  D -->|too easy| B
  D --> E[Make room, repair one thing]
  E --> F[Blind test, old against new]
  F -->|fails| B
  F -->|passes| G[Adopt and install]
  G --> H[Questions become guards]
  H --> A
```

| Step | What happens | Who |
|---|---|---|
| Collect | Faults in real consultations, your corrections, errors judges point out, contradictions the answering sessions met in a skill (`noticed.md` in the archive), gate warnings and unread sources go into [queue.json](queue.json) | Anyone, one entry per matter |
| Queue | Score = impact × reach ÷ cost, doubled when the skill makes the answer worse (`harm`) | `flywheel.py next` |
| Reproduce | The old version answers the original question three times afresh, and so does the model without the skill. At least two of the three old replies must fail | Workflow stages `answer`, `judge` |
| Old version first | Four target questions with the same mechanism; the old version answers each once. If it passes three or more, they are too easy and are replaced once. If the same happens with the new ones, the round stops before the skill is touched | Same. An independent author writes the questions when there are none or they are replaced (`author`) |
| Repair | One writer sees only the development question, finds the sentence at fault and edits it in place: one added clause per fault in the working text, derivations and side evidence in the ledger. After every pass someone who did not write it reads it against the sources, from the second reading on only the sentences that changed, until a reader has nothing to say, at most three times. Once it is committed, `candidate` runs the gates itself before it freezes the version | Workflow stage `revise`, `flywheel.py candidate` |
| Blind test | Old and new each reach 12 replies on the target questions and 2 on each of four guards drawn from those this skill has collected; the candidate also answers the original question three times. Two judges mark item by item; a third settles disagreements and every reported error | Workflow stages `answer`, `judge` |
| Decide | A script applies the rule stored in `round.json` before the round began | `flywheel.py step` |
| Keep | Replies, verdicts and the key are archived and target questions become guards. What was not adopted returns to the queue with what was tried and why it failed; after two failures it is parked | `flywheel.py close` |

Not every entry needs a blind test. Missing sources go through `team-increment.js` or DISTILL.md, full files through the layout tool, and process problems are fixed and checked with the self-test. `next` names the route.

## Commands

```bash
python3 scripts/flywheel.py next                       # what to repair next
python3 scripts/flywheel.py scan                       # nothing left to repair: compare 7 skills with their own sources; scan --collect puts the result in the queue. Name skills, or set the number with -n
python3 scripts/flywheel.py start <entry id>           # freeze the old version, record question hashes and the rule
python3 scripts/flywheel.py step <round folder>        # what to do now; repeat until it states a result
python3 scripts/flywheel.py candidate <round folder>   # freeze the candidate once it is committed
python3 scripts/flywheel.py close <round folder>       # archive, update the queue and the question sets; --refuted <id> for an entry that turned out wrong
python3 scripts/flywheel.py usage                      # which skills local sessions used, and how many solver sessions used none
```

`step` prints the workflow to launch and its arguments; pass them to the Workflow tool unchanged and run `step` again when it finishes. The repair stage is the one exception: read the diff, commit it, then run the `candidate` command that `step` printed. One launch starts at most nine answering sessions. All state is in the files of the round folder, so after an interruption, in a new session or after a compaction the same command carries on.

Round folders live outside the repository (`~/.optimization-researchers/rounds/`). Whoever repairs the skill may open only `dev/` there; everything else is questions or answers.

Cost, as measured: a scan takes about 450,000 to 600,000 tokens per skill; 40 skills in two parallel halves took about 23 million tokens and 24 minutes. Repairing one skill against its sources took about 0.65 to 1.6 million tokens with a single review (2026-12-21) and about 3 million on average when a new person read the whole change after every pass (2026-12-22: 34 skills, about 100 million, which used up a week's allowance). The cost comes from readers who go to the originals and suggest additions, which bring findings in the next reading: 28 of 34 repairs still had findings after the third. Hence the procedure in the table above: one clause in the working text, and later readings only of what changed. The step that checks only changed sentences took about 190,000 tokens and 5 minutes per group; the new procedure as a whole has not run on a batch yet. Several skills can be repaired at once; work out the allowance before deciding how many. In a blind test a reply costs about 100,000 tokens, nine in parallel take one to six minutes, and a full turn needs about 45 of them besides the authoring, repair and judging sessions. A round that stops early because the fault does not reproduce or the questions are too easy costs a fraction of that.

## Adding a development question

`start` needs at least one original question that exposed the fault. For "claims a calculation that was never run", for example:

1. Write the question to `scripts/answer_eval/cases/<name>/questions.json`. A criterion is a yes/no matter of what the reply contains, about the fault only:

   ```json
   [{"id": "N1", "prompt": "The question as the user asked it.",
     "criteria": [{"id": "ran-it", "text": "Every calculation the reply says was done was really run in the session. A plan is not such a claim."}]}]
   ```
2. Register it in [cases.json](cases.json): `{"id": "numeric-check", "skill": "gerald-gamrath", "role": "dev", "path": "scripts/answer_eval/cases/<name>/questions.json", "what": "one sentence"}`.
3. Add `"cases": ["numeric-check"]` to the entry in [queue.json](queue.json), then run `start`.

Target questions may be left out; an independent author writes them once the fault has been reproduced. Fields of a queue entry: `kind` (`wrong` is repaired against the source, `harm` and `gap` take the blind test, for the others see the route `next` prints), `impact`, `reach` and `cost` from 1 to 3, `class` to notice faults of the same kind, and `route` to replace the default route.

## Decision rule

| Condition | Numbers |
|---|---|
| The fault is repaired | The candidate passes at least 10 of 12 target replies and at least 4 more than the old version. On the original question it may no longer fail two times in three |
| Nothing else broke | When the old version met a guard item in both replies and the candidate in neither, both answer twice more before it counts. A tie passes |
| No new errors | Technical errors that would change the user's decision, and claims of work that was never run, once confirmed by the third judge, exceed the old version's by fewer than 2 replies |
| Early stop | The old version passes three or more target questions even after they were replaced once, or the candidate's first replies pass at most one |

A reply passes a question only if it meets every criterion. The first replies of both versions are judged in one packet. Simulated (fault already reproduced, four target questions per round):

| True pass rate, old → candidate | Adopted | Replies on average |
|---|---|---|
| 50% → 50%, 70% → 70% (a change without effect) | about 1%, about 6% | 23, 21 |
| 30% → 90% | about 82% | 31 |
| 50% → 90% | about 68% | 30 |
| 30% → 90%, with false claims of work in 15% of the replies of both versions | about 65% | 31 |

A result holds only for the model used. Rule and thresholds are written to `round.json` when a round starts and do not change during it. The first round (`2026-12-21-f-001`) did not keep to that: its early-stop threshold was changed from "the old version passes all four" to "three of four" while it was running.

Every criterion is a yes/no matter of whether the reply contains something. Judges see neither the version nor each other's views, but they do see the commands each answering session ran (paths masked) and how many files it opened. Totals and rankings are only commentary: scoring the same replies twice changes them.

The first rule (2026-11-29) asked the candidate to beat the old version on a held-out question that the old version had already answered perfectly. A repair that both judges had confirmed was withdrawn, and the fault is still in the skill (F-001, parked after the retest of 2026-12-21). Target questions now have to test the same mechanism, and guards only look for regressions.

## Content grows, it does not shrink

Every turn adds content. Once a file is full, the easiest way out is to shorten what is there, and that is where distortion comes from. One command before each edit and one after it:

| | Before | Now |
|---|---|---|
| Before writing | A full file was reported and waited for a person to migrate it | When a file is nearly full, `skill_layout.py ensure` moves records verbatim into part files or splits pages, checked byte for byte |
| After the edit | Gates checked card ids, cited pages and quotations; a deleted ordinary sentence went unnoticed | `check_loss.py` looks every old sentence up in the new text. One that is gone, was cut short, lost or swapped a number, source, comparison sign or qualifier (not, only, inferred), or now stands only in a file nobody is sent to is put back, or declared with a reason and evidence. **Length is not a reason** |

Tried on 2026-12-21 at one place after another in ten real files: of 3,066 small losses (a sentence deleted or cut short, a "not" dropped, a number changed, a cell emptied, "or" turned into "and") it missed 2, and it reported none of 754 harmless edits (split into a list, joined, moved, extended by a clause). Of 453 small losses hidden in four large real updates it missed one, whose content the new text states elsewhere. It compares words, not meaning: "faster" replaced by "slower" is only listed by `--report`, and steps in another order are not noticed, so a reviewer has to look. Small losses can add up over many edits; now and then compare with an older version: `check_loss.py product/<team>/<member> --base <old commit>`.

Flywheel candidates, T4 and T3.8 must pass it; in T3.6 the reviewer goes through its list.

## Where questions come from

In order of value:

1. **Real decisions with measured outcomes.** What was tried and measured in your own projects; ask the skill what it would have done. The answer does not depend on a judge's taste and the model cannot have seen it.
2. **Faults in real consultations and your corrections.**
3. **Errors that both judges point out.** Write the question and the cause up as a new development question. Sealed questions themselves are not used.
4. **Questions written from a member's own paper cards.** For skills that have none yet. Try them on the old version and without the skill, and drop those both answer.

`cases.json` records the role of each set: `dev` is the question that exposed a fault and may be seen by the writer; `target` is an unused question with the same mechanism; `guard` is a regression question. A target set is public after one use and becomes a `guard`: from then on it can show that nothing got worse, not that something got better.

**Private information stays out.** This repository is public. `usage` prints only counts; `--save` notes the location, project and time of session files in `~/.optimization-researchers/usage/`. When a question comes from a real project, change sizes, names and numbers and make sure the source cannot be recognised before it enters a question set. `close` refuses replies that contain local paths or the user name.

## When to stop

- One entry has failed twice (the candidate did not pass, or the fault was not reproduced), or the old version did well on two sets of questions with the same mechanism: `close` sets it to `parked`. Set it back to `open` by hand when there is new evidence.
- Three new realistic questions in a row expose no fault in a skill: move on to another skill.
- The same kind of fault appears in two or more skills: change the shared source (answer standard, template, workflow prompt) instead of each skill. `status` lists such cases.

## Limits

- For a change to a shared block, `start` can only use one skill for the target questions: name a representative one in the entry's `skill`. Someone has to arrange one guard question for each other kind of skill.
- For a skill without guards the first round cannot show regressions elsewhere; the result says so.
- Roundtables and the Lead run as a single-model simulation in an answering session, without separate member agents. Results do not carry over directly to real multi-agent sessions.
- Judges and answerers from one model family share blind spots. `args.judge_model` gives the second judge another model.
- An adopted change has no effect until it is installed on your machine: `python3 scripts/skills.py --install <skill name or all>`. `status` reports the lag; installing is your decision.
