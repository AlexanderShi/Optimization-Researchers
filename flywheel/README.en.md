# Skill flywheel

English | [中文](README.md)

A loop that keeps the skills in this repository improving: start from a real fault, repair one thing, test it blind, adopt or withdraw it by a rule written down beforehand, and keep the used questions as a guard against regressions. Every turn adds a set of questions, so the next change is safer and cheaper.

Say "run one flywheel round" to Claude to start. To see where things stand, run `python3 scripts/flywheel.py status`.

## One turn

```mermaid
flowchart LR
  A[Collect signals] --> B[Queue]
  B --> C[Reproduce the fault]
  C -->|not reproduced| B
  C --> D[Old version sits the target questions]
  D -->|passes all| B
  D --> E[Make room, repair one thing]
  E --> F[Blind test, old against new]
  F -->|fails| B
  F -->|passes| G[Adopt and install]
  G --> H[Questions become guards]
  H --> A
```

| Step | What happens | Who |
|---|---|---|
| Collect | Faults in real consultations, your corrections, errors judges point out, gate warnings and unread sources go into [queue.json](queue.json) | Anyone, one entry per matter |
| Queue | Score = impact × reach ÷ cost, doubled when the skill makes the answer worse (`harm`) | `flywheel.py next` |
| Reproduce | The old version answers the original question three times afresh, and so does the model without the skill. At least two of the three old replies must fail | Workflow stages `answer`, `judge` |
| Old version first | Four target questions with the same mechanism; the old version answers each once. If it passes all four, the questions cannot decide anything and the round stops before the skill is touched | Same. Without target questions an independent author writes them (`author`) |
| Repair | One writer sees only the development question, finds the sentence at fault and edits it in place. A second agent reviews read-only, a third settles the findings | Workflow stage `revise` |
| Blind test | Old and new each reach 12 replies on the target questions and 2 on every guard. Two judges mark item by item; a third settles disagreements | Workflow stages `answer`, `judge` |
| Decide | A script applies the rule stored in `round.json` before the round began | `flywheel.py step` |
| Keep | Replies, verdicts and the key are archived, target questions become guards, and the queue records what was tried and why it failed | `flywheel.py close` |

Not every entry needs a blind test. Missing sources go through `team-increment.js` or DISTILL.md, full files through the layout tool, and process problems are fixed and checked with the self-test. `next` names the route.

## Commands

```bash
python3 scripts/flywheel.py next                       # what to repair next
python3 scripts/flywheel.py start F-001                # freeze the old version, record question hashes and the rule
python3 scripts/flywheel.py step <round folder>        # what to do now; repeat until it states a result
python3 scripts/flywheel.py candidate <round folder>   # freeze the candidate once it is committed
python3 scripts/flywheel.py close <round folder>       # archive, update the queue and the question sets
python3 scripts/flywheel.py usage                      # which skills local sessions used, and which solver sessions used none
```

`step` prints the workflow to launch and its arguments; pass them to the Workflow tool unchanged. One launch starts at most nine answering sessions; run `step` again when it finishes. All state is in the files of the round folder, so after an interruption, in a new session or after a compaction the same command carries on.

Round folders live outside the repository (`~/.optimization-researchers/rounds/`). Whoever repairs the skill must not see `sealed/`, `arms/` or `answers/` in them.

## Decision rule

| Condition | Numbers |
|---|---|
| The fault is repaired | The candidate passes at least 10 of 12 target replies and at least 4 more than the old version |
| Nothing else broke | No guard item that the old version met in both replies is missed by the candidate in both. A tie passes |
| No new errors | Technical errors that would change the user's decision, and claims of work that was never run, are no more frequent than in the old version |
| Early stop | The old version passes every target question, or the candidate's first replies pass only one |

A reply passes a question only if it meets every criterion. In simulation a change without effect is adopted about 1%–4% of the time; one that raises the pass rate from 30% to 90% is adopted about 87% of the time, from 50% to 90% about 68%. A result holds only for the model used.

Every criterion is a yes/no matter of whether the reply contains something. Judges see neither the version nor each other's views, but they do see the commands each answering session really ran. Totals and rankings are only commentary: scoring the same replies twice changes them.

The first rule (2026-11-29) asked the candidate to beat the old version on a held-out question that the old version had already answered perfectly. A repair that both judges had confirmed was withdrawn, and the fault stayed in the skill for three weeks. Target questions now have to test the same mechanism, and guards only look for regressions.

## Content grows, it does not shrink

Every turn adds content. Once a file is full, the easiest way out is to shorten what is there, and that is where distortion comes from. Content can be lost in two places; each has its own mechanism:

| Where it is lost | Before | Now |
|---|---|---|
| While writing | A full file was reported and a person migrated it; no gate noticed when ordinary sentences were deleted | Before the edit `skill_layout.py ensure` moves records verbatim into part files or splits pages. Afterwards `check_loss.py` compares the whole folder sentence by sentence; anything gone, weakened, left only in research notes or renumbered needs a reason and evidence. **Length is not a reason** |
| After a conversation is compacted | Only the opening part of each used skill comes back. In roundtables and the Lead, the later protocol, the checkpoints and the plan template lie beyond it | Roundtable and Lead files open with a reading note: read the file again, then restate the problem, the seats, the decisions and the open points for you to correct. `answer_standard.py` writes and checks it. The comparison is in [answer-standard.md](../references/answer-standard.md) (in Chinese) |

Of 49 seeded edits `check_loss.py` reports 47; the other two lose nothing. The earlier gates pass most of them. T4 and T3.8 require it; in T3.6 the reviewer goes through its list.

## Where questions come from

In order of value:

1. **Real decisions with measured outcomes.** What was tried and measured in your own projects; ask the skill what it would have done. The answer does not depend on a judge's taste and the model cannot have seen it.
2. **Faults in real consultations and your corrections.**
3. **Errors that both judges point out.** Write the question and the cause up as a new development question. Sealed questions themselves are not used.
4. **Questions written from a member's own paper cards.** For skills that have none yet. Try them on the old version and without the skill, and drop those both answer.

`cases.json` records the role of each set: `dev` is the question that exposed a fault and may be seen by the writer; `target` is an unused question with the same mechanism; `guard` is a regression question. A target set is public after one use and becomes a `guard`: from then on it can show that nothing got worse, not that something got better.

**Private information stays out.** This repository is public. `usage --save` only notes where session files are, in `~/.optimization-researchers/usage/`. When a question comes from a real project, change sizes, names and numbers and make sure the source cannot be recognised before it enters a question set.

## When to stop

- Two candidates for one entry have failed: set it to `parked` and say what is missing.
- Three new realistic questions in a row expose no fault in a skill: move on to another skill.
- The same kind of fault appears in two or more skills: change the shared source (answer standard, template, workflow prompt) instead of each skill. `status` lists such cases.

## Limits

- For a change to a shared block, `start` can only use one skill for the target questions. Someone has to arrange one guard question for each other kind of skill.
- Roundtables and the Lead run as a single-model simulation in an answering session, without separate member agents. Results do not carry over directly to real multi-agent sessions.
- Judges and answerers from one model family share blind spots. `args.judge_model` gives the second judge another model.
- An adopted change has no effect until it is installed in `~/.claude/skills`. `status` reports the lag; installing is your decision.
