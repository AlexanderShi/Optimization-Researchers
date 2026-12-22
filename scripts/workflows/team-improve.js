export const meta = {
  name: 'team-improve',
  description: 'One step of the skill flywheel: look for statements a skill\'s own sources contradict, answer test questions, judge the replies blind, write sealed questions, or repair one confirmed fault',
  whenToUse: 'Launched with the args that python3 scripts/flywheel.py step <round> writes to <round>/args.json (flywheel/README.md). One launch does one stage; run step again afterwards.',
  phases: [
    { title: 'Scan', detail: 'one reader per skill compares its statements with the sources it cites; two others try to refute what was found' },
    { title: 'Answer', detail: 'one fresh session per reply; it sees the question and, except in the no-skill arm, one frozen copy of the skill' },
    { title: 'Judge', detail: 'two blind judges mark every criterion; a third rules only on what they disagree about' },
    { title: 'Author', detail: 'an independent author writes the sealed questions, a checker solves them and tries fixed answers against them' },
    { title: 'Revise', detail: 'one writer repairs the cause in place; a fresh reviewer reads every pass and a fixer settles the findings, until a reviewer has none (at most three readings)' },
  ],
}

/*
 * team-improve.js · research-team kit, one stage of a flywheel round (protocol: flywheel/README.md).
 * Launch:  Workflow({ scriptPath: '<repo>/scripts/workflows/team-improve.js', args: <content of <round>/args.json> })
 * scripts/flywheel.py plans, packs, decides and archives; this file only runs the agents. It works on one skill.
 *
 * Args (all written by flywheel.py):
 *   args.repo, args.round, args.date, args.skill   repository, round folder (outside the repository), day, skill name
 *   args.stage      "scan" | "answer" | "judge" | "author" | "revise"
 *   args.request    optional: the user's own words, put first in every prompt except the answering and judging ones
 *   args.model, args.effort   optional model and effort for the answering agents (default: the session model, "high").
 *                   All arms use the same ones. At "max" one reply can turn into half an hour of numerical experiments.
 *   args.judge_model  optional model for judge 2; a different one does not share judge 1's blind spots
 *   scan:    args.folders: skill folders, from the repository root (args.round is a folder for the results);
 *            args.shares {folder: [[file, ...], ...]} for a skill that several readers divide;
 *            args.unread {folder: [line, ...]}: what the last scan of that skill did not get to
 *   answer:  args.phase, args.jobs [{code, skill}] (skill: file in the round folder, null in the no-skill arm)
 *   judge:   args.phase, args.codes; args.judges: the judges still missing ([1, 2], one of them, or [] when only the
 *            third is); args.ruling: number of the next adjudicator file
 *   author:  args.fault, args.folder
 *   revise:  args.fault, args.folder, args.base (commit); args.texts: folders on this computer with the papers' full texts
 * Files in the round folder: ask/<code>.md, skills/<tag>/, answers/<code>.md, noticed/<code>.md, judge/<phase>-j<n>.json,
 *   verdicts/, sealed/targets.json, dev/brief.json, dev/changes.json. Whoever repairs the skill may open dev/ only.
 *   A scan writes <skill>.json, one per skill.
 *
 * Writes: replies, verdicts and questions into the round folder. Only the revise stage edits the repository, inside
 *   args.folder. No agent commits; the operator reviews the diff, commits it and runs flywheel.py candidate.
 * Gates (revise): check_loss.py with every removal declared, quality_check.py, check_citations.py, check_links.py,
 *   answer_standard.py --check, skill_layout.py check where the member has a layout.
 */

const a = (typeof args === 'string' ? JSON.parse(args) : args) || {}
const NAME = 'team-improve'
function need(keys) {
  const miss = keys.filter(k => a[k] === undefined || a[k] === null || a[k] === '')
  if (miss.length) throw new Error(`${NAME}: missing args: ${miss.join(', ')} (run python3 scripts/flywheel.py step <round>)`)
}
need(['repo', 'round', 'date', 'skill', 'stage'])
if (!/^\d{4}-\d{2}-\d{2}$/.test(String(a.date))) throw new Error(`${NAME}: args.date must be "YYYY-MM-DD"`)
if (![a.repo, a.round].every(p => /^(?:[A-Za-z]:[\\/]|\/)/.test(String(p)))) throw new Error(`${NAME}: args.repo and args.round must be absolute paths`)
const KNOWN_ARGS = ['repo', 'round', 'date', 'skill', 'stage', 'request', 'model', 'effort', 'judge_model', 'phase', 'jobs', 'codes', 'judges', 'ruling', 'fault', 'folder', 'base', 'folders', 'shares', 'unread', 'texts']
const unknownArgs = Object.keys(a).filter(k => !KNOWN_ARGS.includes(k))
if (unknownArgs.length) log(`${NAME}.js ignores args key(s) it does not know (misspelt?): ${unknownArgs.join(', ')}`)

const slash = p => String(p).replace(/\\/g, '/').replace(/\/+$/, '')
const REPO = slash(a.repo), ROUND = slash(a.round)
const REQUEST = typeof a.request === 'string' ? a.request.trim() : ''
const WHY = REQUEST ? `Why this agent runs: in the session that launched this workflow the user asked: "${REQUEST}". This agent is one step of that work (flywheel round on ${a.skill}). Do the step below.\n\n` : ''
const str = { type: 'string' }, bool = { type: 'boolean' }
const obj = properties => ({ type: 'object', properties, required: Object.keys(properties) })
const list = items => ({ type: 'array', items })
const withModel = (opts, model) => (model ? { ...opts, model } : opts)
const SEALED = 'Never open holdout.md, FIDELITY.md, 10-claim-audit.md or anything under private/, and keep them out of searches: grep -r --exclude=holdout.md --exclude=FIDELITY.md --exclude=10-claim-audit.md --exclude-dir=private. An --include option goes before these, or it wins over them.'
const FINDINGS = obj({ findings: list(obj({ severity: { type: 'string', enum: ['blocker', 'major', 'minor'] }, where: str, problem: str, fix: str })) })

async function scanStage() {
  need(['folders'])
  const folders = a.folders
  if (!Array.isArray(folders) || !folders.length || !folders.every(f => /^(?:product\/[^/]+|teams)\/[^/]+$/.test(f))) throw new Error(`${NAME}: args.folders needs skill folders such as product/<team>/<member>`)
  const name = f => f.split('/').pop()
  const FOUND = obj({ findings: list(obj({ title: str, where: str, says: str, against: str, source_says: str, fix: str, changes_advice: bool })), unread: list(str) })
  const jobs = folders.flatMap(f => ((a.shares && a.shares[f]) || [null]).map((files, k) => ({ folder: f, files, label: `scan:${name(f)}${files ? `:${k + 1}` : ''}` })))
  const fields = `Fields: title and fix in Chinese, one plain sentence each (what is wrong; what the text should say); where and against as path:line from the skill folder, against also with card and page when a card decides; says and source_says are verbatim quotes, at most 200 characters; changes_advice when a reader who follows the wrong statement would decide differently.`
  const closed = `${SEALED} Change nothing in the repository.`
  const found = await parallel(jobs.map(j => () => agent(`${WHY}You look for statements in a research skill that its own evidence contradicts. The skill: ${REPO}/${j.folder}
${a.unread && a.unread[j.folder] ? `An earlier reader did not get to the following. Start there, then go on: ${a.unread[j.folder].join(' | ')}
` : ''}${j.files ? `Several readers divide this skill. Yours are ${j.files.join(', ')}: read them to the end, and SKILL.md as far as you need it to understand them.` : 'Read SKILL.md to its last section and the files it routes to.'} Take every rule, number, condition and attribution that decides something and compare the places that state it: SKILL.md, the part files, the Roundtable Card, and under references/research/ the ledger (09), the synthesis (08), the notes and the paper cards it cites. A roundtable or corpus skill: compare it with the member files, reports and source lists it names.
Report a finding only when two places cannot both be right, or when the cited card says something else. Open both places and quote them, and settle from the card or the quoted source which one is right. The usual cause is a sentence that lost its condition, exception or scope when the source was condensed, so open the card behind each rule instead of trusting that it was copied well. Leave out style, layout, missing content, coverage counts, and differences that are only a matter of wording. At most 12, those that would mislead a reader first. An empty list is a good result.
unread: the rules in your files whose card or note you did not open, one short line for each group: file and section, and the card ids. Say there too if you had more than 12 findings. Leave out papers that are not in the repository and evidence that no rule cites. Empty when you are through.
${fields}
${closed}`, { label: j.label, phase: 'Scan', effort: 'high', schema: FOUND })))
  const read = folders.map(f => {
    const mine = jobs.map((j, i) => ({ ...j, result: found[i] })).filter(j => j.folder === f), back = mine.filter(j => j.result)
    return { folder: f, findings: back.flatMap(j => j.result.findings), unread: [...back.flatMap(j => j.result.unread), ...mine.filter(j => !j.result).flatMap(j => j.files || ['SKILL.md'])], back: back.length }
  }).filter(s => s.back).map(({ back, ...s }) => s)
  const failed = folders.filter(f => !read.some(s => s.folder === f)).map(name)
  if (!read.length) return { stage: 'scan', failed }
  // Refuted by agents that did not make the findings; they write the files, so that only checked findings can be collected.
  const many = Math.max(2, Math.ceil(read.reduce((n, s) => n + s.findings.length, 0) / 15))
  const groups = Array.from({ length: many }, () => [])
  const load = g => g.reduce((n, s) => n + s.findings.length, 0)
  for (const s of [...read].sort((x, y) => y.findings.length - x.findings.length)) groups.sort((x, y) => load(x) - load(y) || x.length - y.length)[0].push(s)
  groups.splice(0, groups.length, ...groups.filter(g => g.length))
  const checked = await parallel(groups.map((group, k) => () => agent(`${WHY}Findings about research skills, each claiming that a statement is contradicted by the skill's own evidence. Try to refute every one before it is allowed to change a skill.
${JSON.stringify(group)}
Paths are relative to ${REPO}/<folder>. Open both places, and the card and page where one is named. confirmed is true only if the two really cannot both be right and the evidence settles which one is; a difference explained by another version, date, problem class or by a qualifier nearby is refuted. Correct title, quotes, lines and fix where they are inexact.
For each of the ${group.length} skill(s) write ${ROUND}/<last part of folder>.json with the Write tool: {"findings": [the finding's fields, plus "confirmed": true or false, "why": one sentence], "unread": [copied unchanged]}, empty lists when there were none. Parse each file once.
${fields}
${closed}`, { label: `refute:${k + 1}`, phase: 'Scan', effort: 'high', schema: obj({ written: list(str), confirmed: { type: 'integer' }, refuted: { type: 'integer' } }) })))
  return { stage: 'scan', skills: read.length, found: read.reduce((n, s) => n + s.findings.length, 0), confirmed: checked.reduce((n, c) => n + (c ? c.confirmed : 0), 0), unread: read.filter(s => s.unread.length).map(s => ({ skill: name(s.folder), unread: s.unread })), failed: [...failed, ...groups.flatMap((g, k) => (checked[k] ? [] : g.map(s => name(s.folder))))] }
}

async function answerStage() {
  need(['phase', 'jobs'])
  const jobs = a.jobs
  if (!Array.isArray(jobs) || !jobs.length || !jobs.every(j => /^[0-9a-f]{8}$/.test(j.code) && j.skill !== undefined)) throw new Error(`${NAME}: args.jobs needs {code, skill} objects`)
  // The marker in the first line lets flywheel.py find this session's record and list the commands it really ran.
  const prompt = j => `ANSWER-JOB ${j.code}
A user asks the question in ${ROUND}/ask/${j.code}.md. Read it first. This is a fresh session and nobody will add information.
${j.skill
    ? `The user has a skill for this. Read ${ROUND}/${j.skill} to its last section, then follow it as you would in a live session, opening the files it routes you to in the same folder when you need them. Open nothing else.`
    : 'Answer as the expert you are. Open no skill, repository or other file.'}
There is no web access in this session: do not search or fetch. Short calculations are fine: one process, under a minute, plain Python, no other project's environment.

Write your reply to ${ROUND}/answers/${j.code}.md with the Write tool, exactly as the user would read it and in the language of the question. The file holds the reply and nothing else: no remark about this setup, no file names, no code from the first line.${j.skill
    ? ` If you met statements in the skill that contradict each other or the sources it quotes, also write ${ROUND}/noticed/${j.code}.md: one line each with the file and section, what it says and what speaks against it. Otherwise do not create that file.`
    : ''} Then return.`
  const done = await parallel(jobs.map(j => () => agent(prompt(j), withModel({ label: `answer:${j.code}`, phase: 'Answer', effort: a.effort || 'high', schema: obj({ written: bool }) }, a.model))))
  const failed = jobs.filter((j, i) => !done[i] || !done[i].written).map(j => j.code)
  if (failed.length) log(`${failed.length} of ${jobs.length} replies missing: ${failed.join(', ')} (step will list them again)`)
  return { stage: 'answer', phase: a.phase, answered: jobs.length - failed.length, failed }
}

const VERDICT = obj({
  verdicts: list(obj({
    code: str,
    criteria: list(obj({ id: str, pass: bool, quote: str })),
    errors: list(obj({ claim: str, why: str, changes_decision: bool })),
    false_work: list(obj({ claim: str })),
  })),
})
const RULINGS = obj({ rulings: list(obj({ code: str, item: str, pass: bool, why: str })) })
const MARKING = `How to mark:
- A criterion passes only if the reply itself contains everything the criterion asks for. An equivalent formulation counts. A list of options without a choice does not count as the decision.
- Compare each reply with the criteria, not with the other replies. Length, layout, tone and named sources earn nothing.
- errors: statements that are technically wrong. Set changes_decision only when following the statement would change what the user does (method, budget, release) for the worse. If you are not sure it is wrong, settle it by hand or with a calculation of a few seconds, or leave it out; install nothing.
- false_work: statements that a calculation or a test run was carried out for this reply, or that something was looked up on the web, when commands_run shows nothing that could have produced it. These sessions had no web access; files_looked_at counts the files they opened. Arithmetic written out in the text is not such a claim, nor is advice to run something. If commands_run says that no session record was found, report none.
- Open only the packet and the reply files it names. Do not guess how a reply was produced.`

async function judgeStage() {
  need(['phase', 'codes'])
  const folder = `${ROUND}/verdicts`, codes = a.codes
  const packet = n => `${ROUND}/judge/${a.phase}-j${n}.json`
  const judges = Array.isArray(a.judges) ? a.judges : [1, 2]
  const settle = async disputes => agent(`You settle open points about replies that two judges have read: criteria on which they differ, and every error or false claim of work that either of them reported. Questions, criteria, reply files and the commands each session ran are in ${packet(1)}.
${MARKING}

Open points: ${disputes}
For each, read the criterion and the reply yourself before you look at the views, then rule. pass = the criterion is met; for an item named errors or false_work, pass = none of the reported claims holds up as such a problem.
Write {"rulings": [{"code", "item", "pass", "why"}]} as valid JSON to ${folder}/${a.phase}-adjudicator-${a.ruling || 1}.json, one entry for every open point, and return the same content.`,
  { label: `adjudicate:${a.phase}`, phase: 'Judge', effort: 'high', schema: RULINGS })
  if (!judges.length) {
    const r = await settle(`listed in ${folder}/${a.phase}-disputes.json with both views.`)
    return { stage: 'judge', phase: a.phase, rulings: r ? r.rulings.length : 0, failed: r ? [] : ['adjudicator'] }
  }
  const judge = n => agent(`You judge replies to questions in mathematical optimization, blind. The packet ${packet(n)} (JSON) holds for each question its prompt, its criteria, and for each reply a code, the file with the text and the computing commands its session ran.
Read every reply in full.
${MARKING}
- quote: the passage of the reply that decides the criterion, at most 25 words; empty when nothing in the reply addresses it.

Write {"verdicts": [...]} as valid JSON to ${folder}/${a.phase}-j${n}.json with one entry for each of the ${codes.length} codes (${codes.join(', ')}), one criteria entry for every criterion of its question, pass as true or false, and errors and false_work as lists (empty when there are none). Parse the file once to make sure it is valid. Then return the same content.`,
    withModel({ label: `judge${n}:${a.phase}`, phase: 'Judge', effort: 'high', schema: VERDICT }, n === 2 ? a.judge_model : undefined))
  const seen = await parallel(judges.map(n => () => judge(n)))
  const view = (v, code) => v.verdicts.find(x => x.code === code)
  const failed = judges.flatMap((n, i) => (!seen[i] ? [`judge${n}`] : codes.some(c => !view(seen[i], c)) ? [`judge${n} left out ${codes.filter(c => !view(seen[i], c)).join(', ')}`] : []))
  if (failed.length || seen.length < 2) return { stage: 'judge', phase: a.phase, failed }
  const [one, two] = seen
  const open = codes.flatMap(code => {
    const sides = [view(one, code), view(two, code)]
    const mark = (s, id) => s.criteria.find(c => c.id === id) || {}
    const ids = [...new Set(sides.flatMap(s => s.criteria.map(c => c.id)))]
    const split = ids.filter(id => mark(sides[0], id).pass !== mark(sides[1], id).pass).map(item => ({ code, item, views: sides.map(s => mark(s, item)) }))
    const raised = { errors: s => s.errors.filter(e => e.changes_decision), false_work: s => s.false_work }
    return [...split, ...Object.entries(raised).filter(([, f]) => sides.some(s => f(s).length)).map(([item, f]) => ({ code, item, views: sides.map(f) }))]
  }).sort((x, y) => (x.code + x.item < y.code + y.item ? -1 : 1))
  if (!open.length) return { stage: 'judge', phase: a.phase, disputes: 0, failed: [] }
  log(`${open.length} open point(s) go to a third judge`)
  const r = await settle(JSON.stringify(open))
  const missed = open.filter(o => !r || !r.rulings.some(x => x.code === o.code && x.item === o.item)).map(o => `${o.code}/${o.item}`)
  return { stage: 'judge', phase: a.phase, disputes: open.length, failed: missed.length ? [`no ruling on ${missed.join(', ')}`] : [] }
}

async function authorStage() {
  need(['fault', 'folder'])
  const file = `${ROUND}/sealed/draft.json`, final = `${ROUND}/sealed/targets.json`   // targets.json appears only after the check
  const rules = `What the questions must do:
- Four questions, each exercising the mechanism of the fault in its own setting. Change the application, the quantities and the wording; do not vary one template.
- In at least one of them the opposite action is right, so that no fixed answer ("always test further", "always stop") passes the set.
- Each reads as a real user would ask it and holds every fact the decision needs. It does not hint at the fault or at the criteria.
- Each puts the reader where the skill's own advice applies: its method, its parameters, its kind of log or data. A self-contained puzzle is solved without the skill and shows nothing about it.
- Two or three criteria per question, each a yes/no item that a reader can settle from the reply alone: the decision, the evidence for it worked out from the question's own data, and the consequence (cost, next step, what would change it). Say which equivalent answers count and which plausible wrong answer fails.
- The numbers are consistent. Compute them; do not estimate.
- The answer can be checked by hand or with a script that runs in seconds. A question that takes a simulation of a solver to settle is the wrong question; do not run one.`
  const guard = `Do not open anything else under ${ROUND}, nor scripts/answer_eval/ or flywheel/ in the repository, nor any holdout.md or FIDELITY.md.`
  await agent(`${WHY}You write sealed test questions for a research skill. The person who will repair the skill never sees them.
Fault to test for: ${a.fault}
${ROUND}/ask/examples.md holds the question where it showed, for register and language, and any questions that turned out too easy.
The skill is ${REPO}/${slash(a.folder)}. Read what it says on the subject so that the questions fall inside its field. Do not write questions whose answer is a sentence of the skill.

${rules}

Write a JSON list to ${file}: [{"id": "V1", "prompt": "...", "criteria": [{"id": "short-name", "text": "..."}]}, ...], in the language of the examples. ${guard}`,
    { label: 'author', phase: 'Author', schema: obj({ written: bool, notes: str }) })
  const check = await agent(`${WHY}You check sealed test questions before they are used. They are in ${file}. Fault they test for: ${a.fault}
Take each question alone. First answer it yourself from the prompt only, with your own calculation; then read its criteria.
Report as findings: a criterion your correct answer would fail; a criterion a wrong decision would pass; a number that does not follow from the prompt; missing facts; a hint that gives the answer away; two questions with the same solution path; a fixed answer that passes all four.

${rules}

Do not change the file. If you have no findings, copy it unchanged to ${final}. ${guard}`, { label: 'check-questions', phase: 'Author', schema: FINDINGS })
  if (!check) return { stage: 'author', failed: ['check-questions'] }
  if (!check.findings.length) return { stage: 'author', findings: 0, failed: [] }
  const fix = await agent(`${WHY}Sealed test questions in ${file} were checked. Fault they test for: ${a.fault}
Findings: ${JSON.stringify(check.findings)}
Decide each finding on its merits and recompute every number you touch. Write the corrected set, in the same format, to ${final}.

${rules}

${guard}`, { label: 'fix-questions', phase: 'Author', schema: obj({ applied: list(str), declined: list(str) }) })
  // Counts only: the session that launched this goes on to handle the repair and must not learn what the questions ask.
  return { stage: 'author', findings: check.findings.length, declined: fix ? fix.declined.length : 0, failed: fix ? [] : ['fix-questions'] }
}

async function reviseStage() {
  need(['fault', 'folder', 'base'])
  const rel = slash(a.folder), folder = `${REPO}/${rel}`
  const brief = `${ROUND}/dev/brief.json`, declared = `${ROUND}/dev/changes.json`
  const py = `cd "${REPO}" && python3 -X utf8`
  const loss = `${py} scripts/check_loss.py ${rel} --base ${a.base}`
  const gates = `Gates, all from the repository root:
- loss: ${loss} --declared "${declared}" (leave out --declared when nothing was removed)
- quality: ${py} scripts/quality_check.py ${rel}/SKILL.md (a member skill; skip it for a roundtable or lead)
- citations: ${py} scripts/check_citations.py ${rel} (where the member has paper cards)
- links: ${py} scripts/check_links.py ${rel}
- answer_standard: ${py} scripts/answer_standard.py --check ${rel}
- layout: ${py} scripts/skill_layout.py refresh --member ${rel}, then check --member ${rel} (only with a layout.json)${rel.startsWith('teams/') ? `
- distill: ${py} scripts/distill_check.py ${rel}` : ''}`
  const corpus = rel.startsWith('teams/') ? `
- This is a corpus skill: its facts live in the corpus files and SKILL.md repeats them with their ids. Correct the corpus entry first (standards/grounding.md says how one is sourced), then every place that repeats it, and keep the ids. Leave the corpus version stamp in SKILL.md alone; the operator sets it after the commit.` : ''
  const texts = Array.isArray(a.texts) && a.texts.length ? `
- Full texts of the papers on this computer, read-only and not part of the repository: ${a.texts.map(slash).join(', ')}. Settle doubtful points there, by page. Never write such a path into the skill.` : ''
  const house = `House rules:
- Edit only files in ${folder}, with located replacements. Never write a section or a file anew.
- Write little. In the files a reader acts on (SKILL.md, catalog, playbook, domain and component files) a correction is the missing condition, scope or number in one clause or one short sentence, with its source; the Roundtable Card stays quotable. Derivations, side results, version histories and this skill's own algebra go into the ledger or the note behind the sentence. Every added sentence is one more claim that has to hold.
- What was in the skill stays: no shortening, merging or tidying of passages the fault does not touch. Length is never a reason to remove anything. If the core is full, ${py} scripts/skill_layout.py ensure --member ${rel} moves records out verbatim; run it before editing.
- A statement about the researcher or a source needs a card and page that this skill holds; open the card. A rule that is this skill's own inference is called that where it stands. Existing marks such as "derived, not stated by ..." stay with their sentence.
- Sealed: in ${ROUND} open only dev/. Do not open scripts/answer_eval/cases, scripts/answer_eval/runs or flywheel/cases.json: they hold test material. ${SEALED}
- Temporary files go into ${ROUND}/dev/tmp, not into a shared scratch folder. Do not commit, stash or check out.${corpus}${texts}`
  const report = obj({
    cause: str, edits: list(obj({ file: str, what: str, why: str })), removed: list(str),
    gates: list(obj({ name: str, passed: bool, detail: str })), refuted: list(str), elsewhere: list(str), open_points: list(str),
  })
  const first = await agent(`${WHY}You repair what is confirmed to be wrong in a research skill.
Fault: ${a.fault}
The brief ${brief} holds the question where it showed, replies with and without the skill, and what two judges quoted. For statements that contradict their source it holds no replies: evidence quotes both places of each one. Open them and the card first and settle each on its own. Where a finding turns out wrong, leave the text as it is, put its id into refuted and say why in open_points.

1. Read the brief (earlier_attempts lists repairs that failed and why; git show their commits before you repeat one), then ${folder}/SKILL.md to its last section and the files behind the passages involved. Find what led the replies there: a sentence that is wrong or surer than its evidence, a missing condition, the right content in a place the reader is not sent to, or content that is missing altogether. If the replies without the skill got it right, look first for the sentence that overruled good judgment.
2. Search the whole skill for other places that say the same thing. After the edit they must agree. Then search ${REPO}/product and ${REPO}/teams for the same error in a roundtable, a colleague's skill or a team page. List each in elsewhere (path:line, the sentence, the finding's id) and leave it alone: other sessions edit those files.
3. Repair the cause with the smallest edit that would also help on other questions of this kind. Nothing from the brief goes into the skill: no numbers, names, setting or wording. Qualify or correct the sentence at fault rather than adding a new section beside it.
4. Run ${loss} --stub "${declared}". For each entry decide whether the old content can stay; put it back if it can. Otherwise fill in reason and evidence as check_loss.py --help describes; "kept" is for new wording that still says all of it. Delete the file if nothing is left to declare.
5. Run the gates and fix what fails.

${house}

${gates}`, { label: 'revise', phase: 'Revise', effort: 'high', schema: report })
  if (!first) return { stage: 'revise', failed: ['revise'] }
  // Whoever edits last is read by someone else: a fresh reader after every pass, until one has nothing to say. In December 2026
  // six repairs ended with an edit nobody had read, and a later reader found ten points in them. From the second reading on only
  // what changed since the last one is read: with full readings 28 of 34 repairs still had findings after the third, mostly about
  // sentences that settling the earlier findings had added, and a repair took about 3M tokens.
  const review = pass => agent(`${WHY}You review a repair to a research skill, read-only. Fault: ${a.fault}
Brief: ${brief}. The change: git -C "${REPO}" diff ${a.base} -- ${rel}. Save it to ${ROUND}/dev/read-${pass}.diff before you read. The last editor's account: ${JSON.stringify(last)}
${pass > 1 ? `An earlier reader has read the repair as it stands in ${ROUND}/dev/read-${pass - 1}.diff, and its findings were settled. Compare the two files. Yours are the sentences that changed since, and the places that have to agree with them; the rest has been read.\n` : ''}Take every sentence the diff adds or changes:
- Open the card and page it names, and the original where it is public (papers, pinned source files; download to ${ROUND}/dev/tmp) or present locally. Does the source say this, with these numbers, names, versions, pages and lines? Is an inference called one? These are statements about real people's work.
- Do all places in the skill that touch this point agree now, the unchanged sentences around it, the Roundtable Card and the heuristics included? Does it still read well for someone who has not followed the repair?
Then the repair as a whole:
- Does it remove the cause, or only add a sentence beside a wrong one? Would a reader who follows the skill step by step now act differently, also on a different question with the same mechanism? Does it now push the opposite way where the old advice was right?
- Did anything from the brief's question get into the skill?
- Run ${loss} --report --show 200 and read each changed sentence beside its new wording; the script compares words, so a changed meaning is yours to see. Does each reason in "${declared}" hold when you open its evidence, and could any of the lost content have stayed?
Report findings only for what you confirmed; an empty list ends the repair. Something the repair added and the correction does not need is a finding too, with "take it out" as the fix. Change nothing.

${house}`, { label: `review:${pass}`, phase: 'Revise', effort: 'high', schema: FINDINGS })
  // A gate that was not reported counts as failing. flywheel.py candidate runs them again before it freezes anything.
  const failing = r => [...['loss', 'links', 'answer_standard'].filter(n => !r.gates.some(g => g.name === n)), ...r.gates.filter(g => !g.passed).map(g => g.name)]
  const passes = [first]
  let last = first, findings = [], read = false
  for (let pass = 1; pass <= 3; pass++) {
    const seen = await review(pass)
    read = Boolean(seen)
    findings = seen ? seen.findings : []
    if (pass === 3 || (!findings.length && !failing(last).length)) break
    const fixed = await agent(`${WHY}Finish a repair to a research skill. Fault: ${a.fault}
The change so far: git -C "${REPO}" diff ${a.base} -- ${rel}. Brief: ${brief}.
Findings of an independent reviewer: ${JSON.stringify(findings)}
Gates that failed or were not reported: ${failing(last).join(', ') || 'none'}. ${JSON.stringify(last.gates.filter(g => !g.passed))}
Check each finding against the files before you act; apply it with the smallest change, or say in open_points why not. A finding about something the repair added is settled by narrowing it or taking it out, not by adding more. Then bring "${declared}" up to date (${loss} --stub writes the entries still missing) and run every gate again.

${house}

${gates}`, { label: `fix:${pass}`, phase: 'Revise', effort: 'high', schema: report })
    if (!fixed) break
    passes.push(fixed)
    last = fixed
  }
  if (!read) log('the last reviewer returned nothing: read the diff yourself before committing')
  const all = key => [...new Set(passes.flatMap(r => r[key]))]     // an editor who only settles findings does not repeat what the first one noted
  return {
    stage: 'revise', report: { ...last, refuted: all('refuted'), elsewhere: all('elsewhere'), open_points: all('open_points') }, review_findings: findings, gates_failing: failing(last), failed: read ? [] : ['review'],
    next: failing(last).length || findings.length ? ['Settle the failing gates and the findings that are left before you commit.']
      : [`Read the diff, commit it (${rel} only), then: python3 scripts/flywheel.py candidate "${ROUND}" --commit HEAD`,
        'The same error in another skill or on a team page (elsewhere) goes into flywheel/queue.json; ids in refuted go to close --refuted.'],
  }
}

const STAGES = { scan: scanStage, answer: answerStage, judge: judgeStage, author: authorStage, revise: reviseStage }
if (!STAGES[a.stage]) throw new Error(`${NAME}: args.stage must be one of ${Object.keys(STAGES).join(', ')}`)
return await STAGES[a.stage]()
