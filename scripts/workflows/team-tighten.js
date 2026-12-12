export const meta = {
  name: 'team-tighten',
  description: 'T3.7 ledger move: at the user’s request, move evidence verbatim into references/research/09-evidence-ledger.md, then verify and fix the move',
  whenToUse: 'Run only when the user asks to move evidence into the ledger. For an over-long SKILL.md, use the layout first: migrate the member, then split any oversized part.',
  phases: [
    { title: 'Tighten', detail: 'back up both sources, then move only the requested evidence under explicit ledger anchors' },
    { title: 'Verify', detail: 'read-only skeptic: lossless (check_ledger.py), protected sections byte-identical, gates, still useful' },
    { title: 'Fix', detail: 'fix confirmed findings, retry failed checks once and independently recheck serious findings' },
  ],
}

/*
 * team-tighten.js · research-team kit, stage T3.7 (user-requested, lossless move of evidence into the ledger).
 * Launch:  Workflow({ scriptPath: '<repo>/scripts/workflows/team-tighten.js', args: { ... } })
 * For an over-long SKILL.md, use the layout first: run skill_layout.py migrate for an unlaid member,
 * then use skill_layout.py split for oversized parts. Never shorten or delete supported statements to reach a number.
 *
 * Args shared by all team workflows:
 *   args.repo     absolute path of the nuwa repo (has scripts/, references/)
 *   args.team     team folder relative to repo, e.g. "product/bandit-team" (holds team.json)
 *   args.scratch  absolute scratch dir for batch/chunk JSON files and backups (agents may write there)
 *   args.date     "YYYY-MM-DD" (scripts cannot call Date.now())
 *   args.members  array of member objects copied from team.json (slug, name, surname, living, hint, scholar,
 *                 dblp, orcid, homepage, chase_hints, student_mode); each member runs through pipeline()
 *                 independently (no barrier between members)
 *   args.request  required for a move: the user's own words asking for it (set with make_args.mjs --request)
 *
 * Args specific to team-tighten:
 *   args.move_to_ledger   boolean true only for an explicit request to move evidence into the ledger.
 *                         Otherwise, or without a nonblank request, skip before dispatching any agents.
 *   args.target_words reference SKILL.md size (default 11500), counted outside the Answer Standard block:
 *                     the first number of scripts/answer_standard.py --words
 *   args.max_words    SKILL.md limit to report (default 13000, independent of target_words)
 *   args.force        accepted for existing callers. A user-requested ledger move is allowed at any size.
 *   (old names targetWords / maxWords are still accepted, with a log line)
 *
 * Writes (per member): SKILL.md and references/research/09-evidence-ledger.md only.
 *   Baseline: <scratch>/<slug>.before-tighten-<date>/ (physical SKILL.md, logical sources and the old ledger).
 * Gates: scripts/check_ledger.py --verbatim --before <logical backup> --before-ledger <old ledger>, with NO --allow.
 *   Keep original evidence lines intact, protected sections unchanged and anchors resolvable.
 *   scripts/quality_check.py 12/12, scripts/check_links.py. Report the budget word count and any excess.
 * Next: commit per member; then team-integrate.js.
 * Cost baseline (worked example product/dfo-team/): ~3 agents and ~0.7M tokens per member.
 */

const a = (typeof args === 'string' ? JSON.parse(args) : args) || {}
function need(keys) {
  const miss = keys.filter(k => a[k] === undefined || a[k] === null || a[k] === '')
  if (miss.length) throw new Error(`team-tighten: missing args: ${miss.join(', ')} (see the header comment)`)
}
need(['repo', 'team', 'scratch', 'date', 'members'])
if (!Array.isArray(a.members) || !a.members.length) throw new Error('team-tighten: args.members must be a non-empty array of team.json member objects')
if (!/^\d{4}-\d{2}-\d{2}$/.test(String(a.date))) throw new Error('team-tighten: args.date must be "YYYY-MM-DD"')
a.members.forEach((m, i) => { if (!m || !/^[a-z0-9][a-z0-9-]*$/.test(m.slug || '') || !m.name) throw new Error(`team-tighten: members[${i}] needs a kebab-case slug and a name`) })
if (!/^(?:[A-Za-z]:[\\/]|\/)/.test(String(a.repo)) || !/^(?:[A-Za-z]:[\\/]|\/)/.test(String(a.scratch))) throw new Error('team-tighten: args.repo and args.scratch must be absolute paths')
if (String(a.team).startsWith('/')) throw new Error('team-tighten: args.team must be relative to args.repo, e.g. "product/<team>"')
// args keys this workflow reads (all snake_case); anything else is logged. Old camelCase names still work as aliases.
const KNOWN_ARGS = ['repo', 'team', 'scratch', 'date', 'members', 'request', 'move_to_ledger', 'target_words', 'max_words', 'force']
const RENAMED = { targetWords: 'target_words', maxWords: 'max_words' } // old camelCase name -> current name
const ALIAS_OF = Object.fromEntries(Object.entries(RENAMED).map(([o, k]) => [k, o]))
function arg(key) { return a[key] !== undefined ? a[key] : ALIAS_OF[key] ? a[ALIAS_OF[key]] : undefined }
for (const [old, key] of Object.entries(RENAMED)) {
  if (a[old] === undefined) continue
  log(a[key] === undefined
    ? `team-tighten.js: args.${old} is the old name of args.${key}; using it (rename it to ${key})`
    : `team-tighten.js: args.${old} ignored because args.${key} is also given (${old} is only an alias)`)
}
const unknownArgs = Object.keys(a).filter(k => !KNOWN_ARGS.includes(k) && !(k in RENAMED))
if (unknownArgs.length) log(`team-tighten.js ignores args key(s) it does not know (misspelt?): ${unknownArgs.join(', ')}; it reads ${KNOWN_ARGS.join(', ')}`)
if (a.force !== undefined) log('team-tighten.js: args.force is retained for compatibility and cannot enable a ledger move.')
const REQUEST = typeof a.request === 'string' ? a.request.trim() : ''
if (a.request !== undefined && a.request !== null && typeof a.request !== 'string') log(`team-tighten.js: args.request must be a string (the user's request in their own words), got ${Array.isArray(a.request) ? 'array' : typeof a.request}; ignored`)
const ENABLED = a.move_to_ledger === true && REQUEST.length > 0
const WHY = `Why this agent runs: in the session that launched this workflow the user asked: "${REQUEST}". This agent is one step of that work (research-team kit, team-tighten.js, stage T3.7). Do the step below.\n\n`

const REPO = String(a.repo).replace(/\\/g, '/').replace(/\/+$/, '') // forward slashes: these paths go into Bash commands (P14)
const TEAM_REL = String(a.team).replace(/^\.\//, '').replace(/\/+$/, '')
const TEAM = `${REPO}/${TEAM_REL}`
const SCR = String(a.scratch).replace(/\\/g, '/').replace(/\/+$/, '') // forward slashes: these paths go into Bash commands (P14)
const DATE = a.date
const TARGET = Number(arg('target_words') || 11500)
// The budget does not count the Answer Standard block (scripts/answer_standard.py writes the same block into every
// skill; 2026-11-20): measure with this command and read the first number it prints.
const WC = sk => `python3 "${REPO}/scripts/answer_standard.py" --words "${sk}/SKILL.md"`
const MAXW = Number(arg('max_words') ?? 13000)
if (!Number.isSafeInteger(MAXW) || MAXW < 0) throw new Error('team-tighten: max_words must be a nonnegative integer')
const MEMBERS = a.members

function A(prompt, opts) {
  if (!opts || !opts.phase || !opts.label) throw new Error('A() needs opts.phase and opts.label')
  return agent(`${WHY}${prompt}`, opts)
}
function skillDir(m) { return `${TEAM}/${m.slug}` }
function baseline(m) { return `${SCR}/${m.slug}.before-tighten-${DATE}` }
function backup(m) { return `${baseline(m)}/SKILL.md` }
function ledgerGate(m) {
  return `python3 "${REPO}/scripts/check_ledger.py" "${skillDir(m)}" --verbatim --before "${baseline(m)}/logical/SKILL.md" --before-ledger "${baseline(m)}/09.md"`
}
function saveBaseline(m) {
  const sk = skillDir(m), dir = baseline(m)
  const assemble = `python3 "${REPO}/scripts/skill_layout.py" assemble --member "${sk}" --out "$tmp/logical"`
  const playbook = 'references/solver-developer-playbook.md'
  return `{ [ -d "${SCR}" ] || mkdir -p "${SCR}"; } && if [ ! -d "${dir}" ]; then tmp=$(mktemp -d "${dir}.XXXXXX") && cp "${sk}/SKILL.md" "$tmp/SKILL.md" && { if [ -f "${sk}/layout.json" ]; then ${assemble}; else mkdir "$tmp/logical" "$tmp/logical/references" && cp "$tmp/SKILL.md" "$tmp/logical/SKILL.md" && { [ ! -f "${sk}/${playbook}" ] || cp "${sk}/${playbook}" "$tmp/logical/${playbook}"; }; fi; } && if [ -e "${ledger(m)}" ]; then cp "${ledger(m)}" "$tmp/09.md"; else : > "$tmp/09.md"; fi && mv -Tn "$tmp" "${dir}"; fi && [ -f "${dir}/SKILL.md" ] && [ -f "${dir}/logical/SKILL.md" ] && [ -f "${dir}/09.md" ]`
}
function compareBaseline(m, before = baseline(m)) {
  return `Use the logical/ directory under ${before} for content comparisons. For a laid-out member, run python3 "${REPO}/scripts/skill_layout.py" assemble --member "${skillDir(m)}" --out "$(mktemp -d '${SCR}/${m.slug}.after.XXXXXX')" and compare both assembled sources against their corresponding baselines, including all changed material from parts. For an unlaid member compare the physical source files against those same baselines. Also compare 09 against its saved copy. Verify moves verbatim and review each changed or removed passage for loss. Use the physical SKILL.md copies for word counts.`
}
function ledger(m) { return `${skillDir(m)}/references/research/09-evidence-ledger.md` }

const RULES = `House rules (non-negotiable):
- Move only whole evidence passages requested for this member. Preserve every original line verbatim, including conditions, qualifiers, corrections, quotes and citations. Keep related lines together and in order. Leave passages with relative links that would break in the ledger in SKILL.md. Add pointers on separate new lines. Preserve existing ledger entries. Never rewrite text to meet a word count.
- Privacy: never open, read or quote anything under a references/sources/private/ folder.
- Sealed material: the member's references/research/holdout.md lists test items for a later validation (items under an "Unsealed" heading are free); none of a sealed item's points, quotes or decisions may enter SKILL.md, the ledger or the technique catalog in this step.
- Scope: only SKILL.md and references/research/09-evidence-ledger.md may change in the member folder. Scratch files go under ${SCR}/. Do not git commit, push, stash, reset or checkout (the operator commits after the stage). Stop a process by its exact PID, never with pkill -f <pattern>.`

function protectedList(m) {
  return `frontmatter, How to Use (except a pointer to the ledger and technique catalog), Activation Rules, ${m.student_mode ? 'Student Mode, ' : ''}Research Integrity Rules, the method numbering and headings, the Honest Boundary facts and coverage numbers, and the Roundtable Card content (in a skill written in another language, the equivalent sections, e.g. 激活规则, 研究诚信规则, 诚实边界)`
}

function ctx(m) {
  const SK = skillDir(m)
  return `Team: ${TEAM}/ (read ${TEAM}/team.json for the field and the language of the skills). Today is ${DATE}.
${m.name}'s research-craft skill is ${SK}/SKILL.md. It was updated from a full-text reading of the researcher's works (cards in references/research/cards/, index 07-paper-cards.md, synthesis 08-deep-reading-synthesis.md, technique catalog references/technique-catalog.md; possibly a first 09-evidence-ledger.md). Report size issues separately for allocation under ${REPO}/references/skill-layout.md. Do not migrate, split or rework layout parts in this workflow.

${RULES}`
}

function tightenPrompt(m) {
  const SK = skillDir(m)
  return `${ctx(m)}

Your job (TIGHTEN, lossless): check the user's own words first. If they do not ask to move evidence from this member's SKILL.md into the ledger, or if the requested move cannot preserve complete passages and an executable core, change nothing, return skipped=true and explain why in summary. Requests for a shorter reply, a better layout or a smaller file do not authorize this move.
0. Before editing save the baseline:
${saveBaseline(m)}
Only a new snapshot may record an absent ledger as an empty 09.md. If the command fails, change nothing and return skipped=true with the reason. If an existing snapshot lacks 09.md, report the missing baseline for recovery from the same pre-move revision. Never create a placeholder in an existing snapshot.
1. Measure the physical core before and after with ${WC(baseline(m))} and ${WC(SK)}. The first number counts words outside the Answer Standard block. Leave that block, between its two marker lines, exactly as it is. Honor a user-requested ledger move at any size.
2. Create or extend ${ledger(m)}, one section per SKILL.md item, each preceded by an explicit anchor line (<a id="method-1"></a>, then "## Method 1: <name>"; likewise heuristic-N, taste-marks, taste-warnings, anatomy-<short-name>, corrections, card-key). Move the requested evidence verbatim with its conditions and citations. For a general request, candidates include long evidence lists, per-work cases, say–do tallies, variant and contradiction explanations, and supporting details from anatomy tables. Start the ledger with a short Contents list of its anchors.
3. In SKILL.md keep each method's One line, Steps, Applies to stage, Different from standard practice, Limitations and enough context to execute the method. Keep the strongest evidence visible alongside claims where appropriate. Where evidence moved, include a pointer such as "(full evidence: references/research/09-evidence-ledger.md#method-N)". Keep corrections visible and keep all remaining supported prose verbatim.
4. Do NOT change: ${protectedList(m)}. Do not add new claims.
5. Every quotation left in SKILL.md stays verbatim. Every card id in SKILL.md exists in 07-paper-cards.md.
6. Link the ledger on a new line in the sources appendix if the appendix is in SKILL.md.
7. Gates: python3 ${REPO}/scripts/quality_check.py ${SK}/SKILL.md → 12/12 (the checker counts method headings, steps, say–do marks, taste items, workflows with checkpoints, anatomies, honest-boundary items, tensions and verifiable ids — keep enough of each); ${ledgerGate(m)} (no --allow: tightening changes neither the frontmatter nor Activation Rules) → lossless (card ids, page references and quotes of the pre-tighten copy all in SKILL.md or the ledger; frontmatter, Activation Rules, Research Integrity Rules${m.student_mode ? ', Student Mode' : ''} byte-identical) and every anchor resolves; python3 ${REPO}/scripts/check_citations.py ${SK} → 0 problems (card citations moved into the ledger still resolve); python3 ${REPO}/scripts/check_links.py ${SK} → 0 broken. Report budget words before and after using the first column of answer_standard.py --words. If the core is still above ${MAXW}, report FULL and point to the layout.
Edit only SKILL.md and 09-evidence-ledger.md.`
}

function verifyPrompt(m, t) {
  const SK = skillDir(m)
  return `${ctx(m)}

SKILL.md has just been tightened (report: ${JSON.stringify(t)}); the pre-tighten snapshot is ${baseline(m)} and the moved material is in ${ledger(m)}. You are a READ-ONLY reviewer: do not edit files.
${compareBaseline(m)}
Check with scripts:
1. Lossless: ${ledgerGate(m)} (no --allow; every "✗" line it prints is a finding, none is excused by judgement). Verify every moved passage against the user's request for this member. Check that conditions, corrections and citations stayed together, every SKILL.md → ledger anchor resolves and each method's corrections remain visible in SKILL.md.
2. Frontmatter, Activation Rules, Research Integrity Rules${m.student_mode ? ' and Student Mode' : ''} are byte-identical to the pre-tighten copy (check_ledger.py --before checks this; the equivalent headings in another language count); the method numbering and headings, the Honest Boundary facts and coverage numbers and the Roundtable Card are unchanged in substance, and How to Use changed at most by a pointer (diff them).
3. python3 ${REPO}/scripts/quality_check.py ${SK}/SKILL.md is 12/12; python3 ${REPO}/scripts/check_links.py ${SK} is clean; every 09-evidence-ledger.md#anchor linked from SKILL.md exists; python3 ${REPO}/scripts/check_citations.py ${SK} reports 0 problems. Report the first number from ${WC(SK)} and flag FULL if it is above ${MAXW}. Compare the prose with the backups to verify each move verbatim and report any supported statement that was lost or shortened.
4. Usefulness: read the new SKILL.md end to end. Is each method still executable (steps intact), and is the strongest evidence still visible next to each claim? Is anything important now only in the ledger that should be back in SKILL.md?
Report findings with severity (blocker = information lost or a protected section changed; major = gate failing or a method no longer usable; minor = polish) and a concrete fix each.`
}

function fixPrompt(m, findings, round) {
  const SK = skillDir(m)
  return `${ctx(m)}

SKILL.md was tightened (evidence moved to ${ledger(m)}; pre-tighten snapshot at ${baseline(m)}). ${round === 1 ? 'A read-only reviewer reported:' : 'After the first fix round some gates still fail:'} ${JSON.stringify(findings)}
Your job (FIX${round > 1 ? ', round ' + round : ''}): verify each finding, apply the ones you confirm (blockers and majors always); restore anything lost from the pre-tighten copy (into SKILL.md or the ledger); restore protected sections byte for byte. Do not modify the pre-tighten copy.
${compareBaseline(m)}
Then run every gate and report each in gates (name as listed below, full command, passed, detail):
- lossless: ${ledgerGate(m)} → no problems. Run and report this exact command as printed, without --allow. If unavailable, report the gate as failed. In the summary, give each moved passage's source and destination and confirm the passage bytes match.
- citations: python3 ${REPO}/scripts/check_citations.py ${SK} → 0 problems
- quality_check: python3 ${REPO}/scripts/quality_check.py ${SK}/SKILL.md → 12/12
- links: python3 ${REPO}/scripts/check_links.py ${SK} → 0 broken
- words: Record the first numbers from ${WC(baseline(m))} and ${WC(SK)}. A count above ${MAXW} is reported as FULL with a pointer to references/skill-layout.md. Preserve the supported statements in full.
Keep the words gate informational. Never modify text to fix a FULL report.
Edit only SKILL.md and 09-evidence-ledger.md. Report words before/after, the gates and what you declined.`
}

const TIGHT = {
  type: 'object',
  properties: {
    skipped: { type: 'boolean' },
    words_before: { type: 'number' },
    words_after: { type: 'number' },
    ledger_sections: { type: 'number' },
    quality_check: { type: 'string' },
    summary: { type: 'string' },
  },
  required: ['skipped', 'words_before', 'words_after', 'ledger_sections', 'quality_check', 'summary'],
}
const FINDINGS = {
  type: 'object',
  properties: { findings: { type: 'array', items: { type: 'object', properties: { severity: { type: 'string', enum: ['blocker', 'major', 'minor'] }, problem: { type: 'string' }, fix: { type: 'string' } }, required: ['severity', 'problem', 'fix'] } } },
  required: ['findings'],
}
const FIX = {
  type: 'object',
  properties: {
    applied: { type: 'number' },
    declined: { type: 'array', items: { type: 'string' } },
    gates: { type: 'array', items: { type: 'object', properties: { name: { type: 'string' }, command: { type: 'string' }, passed: { type: 'boolean' }, detail: { type: 'string' } }, required: ['name', 'command', 'passed', 'detail'] } },
    words_before: { type: 'number' },
    words_after: { type: 'number' },
    summary: { type: 'string' },
  },
  required: ['applied', 'declined', 'gates', 'words_before', 'words_after', 'summary'],
}

async function tightenStage(m) {
  const t = await A(tightenPrompt(m), { label: `tighten:${m.slug}`, phase: 'Tighten', schema: TIGHT })
  if (!t) { log(`${m.slug}: tighten agent returned nothing; member stopped`); return { slug: m.slug, stopped: 'tighten agent failed' } }
  if (t.skipped) { log(`${m.slug}: ledger move skipped (${t.summary})`); return { slug: m.slug, skipped: true, tighten: t } }
  log(`${m.slug}: ${t.words_before} → ${t.words_after} words; ledger sections ${t.ledger_sections}; quality ${t.quality_check}`)
  return { slug: m.slug, tighten: t }
}

async function verifyStage(s, m) {
  if (s.stopped || s.skipped) return s
  const v = await A(verifyPrompt(m, s.tighten), { label: `verify-tighten:${m.slug}`, phase: 'Verify', schema: FINDINGS })
  if (!v) log(`${m.slug}: missing independent review. Run the gates but withhold the commit recommendation.`)
  const findings = v ? v.findings : []
  log(`${m.slug}: ${findings.length} findings (${findings.filter(f => f.severity === 'blocker').length} blockers)`)
  return { ...s, findings, reviewed: !!v }
}

function failedGates(fix, m) {
  const checks = fix?.gates || []
  const failed = checks.filter(g => g.passed !== true && g.name !== 'words')
  for (const name of ['lossless', 'citations', 'quality_check', 'links']) {
    const rows = checks.filter(g => g.name === name)
    if (rows.length !== 1) failed.push({ name, detail: 'expected one gate result' })
    else if (name === 'lossless' && rows[0].passed === true) {
      if (rows[0].command?.trim().replace(/\\/g, '/') !== ledgerGate(m)) {
        failed.push({ name, detail: 'expected the verbatim check for this member and both snapshots from this run' })
      }
    }
  }
  return failed
}

async function fixStage(s, m) {
  if (s.stopped || s.skipped) return s
  let fix = await A(fixPrompt(m, s.findings, 1), { label: `fix-tighten:${m.slug}`, phase: 'Fix', schema: FIX })
  let failing = failedGates(fix, m)
  let rounds = 1
  if (failing.length) {
    log(`${m.slug}: gate(s) still failing: ${failing.map(g => g.name).join(', ')}; one more fix round`)
    const fix2 = await A(fixPrompt(m, failing.map(g => ({ severity: 'blocker', problem: `${g.name} failed: ${g.detail}`, fix: `Restore any lost material and rerun the ${g.name} gate.` })), 2), { label: `fix2-tighten:${m.slug}`, phase: 'Fix', schema: FIX })
    rounds = 2
    if (fix2) { fix = fix2; failing = failedGates(fix2, m) }
    if (failing.length) log(`${m.slug}: STILL failing after two fix rounds: ${failing.map(g => `${g.name} (${g.detail})`).join('; ')}; needs a human look (backup: ${backup(m)})`)
  }
  const gates_failing = failing.map(g => g.name)
  if (!s.reviewed) gates_failing.push('review')
  const serious = f => f.severity === 'blocker' || f.severity === 'major'
  let recheck = null
  if (!gates_failing.length && s.findings.some(serious)) {
    recheck = await A(`${verifyPrompt(m, s.tighten)}
Review the files after the fix. Check that each serious finding is resolved, including any the fixer declined. Report remaining issues only.
Original findings: ${JSON.stringify(s.findings.filter(serious))}`,
      { label: `recheck-tighten:${m.slug}`, phase: 'Fix', schema: FINDINGS })
    if (!recheck || recheck.findings.some(serious)) gates_failing.push('review')
  }
  return { ...s, fix, recheck, fix_rounds: rounds, gates_failing }
}

if (!ENABLED) log('T3.7 skipped before dispatch. A ledger move requires move_to_ledger: true and the user’s nonblank request for the move.')
const results = ENABLED ? await pipeline(MEMBERS, tightenStage, verifyStage, fixStage)
  : MEMBERS.map(m => ({ slug: m.slug, skipped: true }))
const members = results.map((r, i) => r || { slug: MEMBERS[i].slug, stopped: 'a stage threw; this member was dropped (see the run transcript)' })
const done = members.filter(r => r.gates_failing?.length === 0).map(r => r.slug)
return {
  stage: 'T3.7 tighten',
  date: DATE,
  target_words: TARGET,
  members: members.map(r => ({
    slug: r.slug,
    stopped: r.stopped || null,
    skipped: !!r.skipped,
    backup: r.skipped || r.stopped ? null : backup(r),
    tighten: r.tighten || null,
    findings: r.findings ? r.findings.length : null,
    recheck: r.recheck || null,
    fix: r.fix || null,
    fix_rounds: r.fix_rounds || 0,
    gates_failing: r.gates_failing || null,
  })),
  next: done.length ? [
    `Commit the checked ledger moves for ${done.join(', ')} (SKILL.md + references/research/09-evidence-ledger.md).`,
    'Then team-integrate.js (team README, DEEP-READING.md, roundtable) once every member is synthesised.',
  ] : [],
}
