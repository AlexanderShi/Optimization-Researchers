export const meta = {
  name: 'team-increment',
  description: 'T4 increment: per team member, optionally find new legitimate material (open book parts, new papers), card it, fold it conservatively into 07/08/09, SKILL.md and the reference files, then review and fix until the gates pass',
  whenToUse: 'After a team is finished, whenever new material appears: open parts of books (table of contents, front matter, errata, addenda, published reviews), new papers, or recorded talks of the member (research-team playbook, stage T4).',
  phases: [
    { title: 'Prepare', detail: 'find + register new material and plan its batches, or list a batch file prepared by hand' },
    { title: 'Read', detail: 'one agent per batch writes cards/<bid>.md + <bid>.digest.json; one retry per failed batch' },
    { title: 'Integrate', detail: 'make room, then a conservative update of 07/08/09, the operating core and layout files; quote and quality gates' },
    { title: 'Verify', detail: 'read-only skeptic: every new claim backed by a new card and the text; rules; gates' },
    { title: 'Fix', detail: 'apply confirmed findings; one more fix round if a gate still fails' },
  ],
}

/*
 * team-increment.js · research-team kit, stage T4 (fold new material into finished skills).
 * Launch:  Workflow({ scriptPath: '<repo>/scripts/workflows/team-increment.js', args: { ... } })
 *
 * Args shared by all team workflows:
 *   args.repo     absolute path of the nuwa repo (has scripts/, references/)
 *   args.team     team folder relative to repo, e.g. "product/bandit-team" (holds team.json)
 *   args.scratch  absolute scratch dir for batch/chunk JSON files and backups (agents may write there)
 *   args.date     "YYYY-MM-DD" (scripts cannot call Date.now())
 *   args.members  array of member objects copied from team.json (slug, name, surname, living, hint, scholar,
 *                 dblp, orcid, homepage, chase_hints, student_mode); each member runs through pipeline()
 *                 independently (no barrier between members)
 *   args.request  optional: the user's request in their own words; opens every agent prompt (set with make_args.mjs --request)
 *
 * Args specific to team-increment:
 *   args.label       short name of this increment, used in file names and the 08 section heading (default "inc-<date>")
 *   args.find        array, subset of ["book-parts", "new-papers", "talks"] (default []): the Prepare agent searches for that
 *                    material, registers it in works.json (+ files in papers/), runs validate_works.py,
 *                    acquire_fulltexts.py --only <new ids> and plan_reading_batches.py, writing the batch file.
 *                    "talks": recordings where the member speaks (scripts/find_talks.py lists YouTube candidates; the
 *                    agent checks the speaker of each, registers T rows and runs scripts/acquire_talks.py for the
 *                    timestamped caption transcripts); they are read in talk batches (mode "talk", bid t…)
 *   args.batch_files optional {slug: absolute path}: a batch file prepared by hand (plan_reading_batches.py after the
 *                    new rows are in works.json with a "note" each); a member listed here skips the search
 *                    default path: <scratch>/batches-<slug>-<label>.json
 *   args.round       optional reading-round number for plan_reading_batches.py (default: one more than the highest
 *                    round among the member's existing card files)
 *   args.since       optional "YYYY-MM-DD": new papers after this date (default: works.json "harvested")
 *   args.talk_cap    with find "talks": about how many new talks one member may register in this increment (default 12)
 *   args.what        optional {slug: "what the new material is"} (shown to every agent of that member)
 *   args.max_growth  guidance for net SKILL.md growth (default 400 budget words, first column of answer_standard.py --words)
 *   args.search_budget  WebSearch calls this run may use in total (default 10 per member, all for the find agent;
 *                    readers and later agents use curl/WebFetch only). The session has about 200 shared by every agent.
 *   args.from        optional first stage to run: "prepare" (default), "read" (skip the search; list the batch file),
 *                    "integrate" (list the batch file, skip reading: the cards exist), "verify" (alias "review"; review and fix only:
 *                    the integration is on disk, e.g. after a human fixed SKILL.md) or "fix" (only the gates and their
 *                    fixes). Stages that are skipped rebuild their state from disk; the pre-increment copy
 *                    <scratch>/<slug>.before-<label>/ must exist from the first run (same label).
 *   (old names batchFiles / maxGrowth are still accepted, with a log line)
 *   Per-member maps (batch_files, what) are keyed by member slug; a key that is not a member of this run is logged.
 *
 * Writes (per member): works.json/INDEX.md rows and files for new material (Prepare, only with args.find);
 *   cards/<bid>.md + .digest.json; 07 (regenerated by scripts/build_card_index.py), 08 (section "Increment <label>"), 09, SKILL.md, technique-catalog.md,
 *   RESOURCES.md, 01/05/06 where relevant (+ layout files for members with layout.json and student-mode files).
 *   Baseline: physical SKILL.md, logical sources and the old ledger.
 * Room: skill_layout.py ensure runs before the edit, so new evidence never competes with old text for space.
 * Loss: check_loss.py compares the whole member folder with the baseline; every removal carries a declared reason
 *   (<scratch>/<slug>.changes-<label>.json). Length is not a reason.
 * Deletion detector: check_ledger.py --before <logical backup> --before-ledger <09 backup> --allow frontmatter-date,activation-numbers (an increment changes
 *   only the researched: date and the values of existing numbers inside the quoted first-activation disclaimer in those protected parts).
 * Next: commit per member; then team-integrate.js so the team README / DEEP-READING.md / roundtable show the new coverage.
 * Cost baseline (worked example product/dfo-team/, open book material only): about 4 agents and about 1M tokens per book
 *   author (16 agents / 3.9M tokens over 4 book authors, measured with an earlier version); this version adds a reviewer,
 *   so expect 5-6 agents per member with one batch.
 */

const a = (typeof args === 'string' ? JSON.parse(args) : args) || {}
function need(keys) {
  const miss = keys.filter(k => a[k] === undefined || a[k] === null || a[k] === '')
  if (miss.length) throw new Error(`team-increment: missing args: ${miss.join(', ')} (see the header comment)`)
}
need(['repo', 'team', 'scratch', 'date', 'members'])
if (!Array.isArray(a.members) || !a.members.length) throw new Error('team-increment: args.members must be a non-empty array of team.json member objects')
if (!/^\d{4}-\d{2}-\d{2}$/.test(String(a.date))) throw new Error('team-increment: args.date must be "YYYY-MM-DD"')
a.members.forEach((m, i) => { if (!m || !/^[a-z0-9][a-z0-9-]*$/.test(m.slug || '') || !m.name) throw new Error(`team-increment: members[${i}] needs a kebab-case slug and a name`) })
if (!/^(?:[A-Za-z]:[\\/]|\/)/.test(String(a.repo)) || !/^(?:[A-Za-z]:[\\/]|\/)/.test(String(a.scratch))) throw new Error('team-increment: args.repo and args.scratch must be absolute paths')
if (String(a.team).startsWith('/')) throw new Error('team-increment: args.team must be relative to args.repo, e.g. "product/<team>"')
const FIND_KINDS = ['book-parts', 'new-papers', 'talks']
const FIND = Array.isArray(a.find) ? a.find : (a.find ? [String(a.find)] : [])
const badKinds = FIND.filter(k => !FIND_KINDS.includes(k))
if (badKinds.length) throw new Error(`team-increment: args.find accepts only ${FIND_KINDS.join(', ')}; got ${badKinds.join(', ')}`)
// args keys this workflow reads (all snake_case); anything else is logged. Old camelCase names still work as aliases.
const KNOWN_ARGS = ['repo', 'team', 'scratch', 'date', 'members', 'request', 'label', 'find', 'batch_files', 'round', 'since', 'what', 'max_growth', 'search_budget', 'from', 'talk_cap']
const RENAMED = { batchFiles: 'batch_files', maxGrowth: 'max_growth' } // old camelCase name -> current name
const ALIAS_OF = Object.fromEntries(Object.entries(RENAMED).map(([o, k]) => [k, o]))
function arg(key) { return a[key] !== undefined ? a[key] : ALIAS_OF[key] ? a[ALIAS_OF[key]] : undefined }
for (const [old, key] of Object.entries(RENAMED)) {
  if (a[old] === undefined) continue
  log(a[key] === undefined
    ? `team-increment.js: args.${old} is the old name of args.${key}; using it (rename it to ${key})`
    : `team-increment.js: args.${old} ignored because args.${key} is also given (${old} is only an alias)`)
}
const unknownArgs = Object.keys(a).filter(k => !KNOWN_ARGS.includes(k) && !(k in RENAMED))
if (unknownArgs.length) log(`team-increment.js ignores args key(s) it does not know (misspelt?): ${unknownArgs.join(', ')}; it reads ${KNOWN_ARGS.join(', ')}`)
// args.request (optional): the user's request in their own words. Workflow agents see only their prompt and the
// user's latest message in the launching session; when that message is a side question they may decline the step,
// so A() opens every prompt with the request.
const REQUEST = typeof a.request === 'string' ? a.request.replace(/\s+/g, ' ').trim() : ''
if (a.request !== undefined && a.request !== null && typeof a.request !== 'string') log(`team-increment.js: args.request must be a string (the user's request in their own words), got ${Array.isArray(a.request) ? 'array' : typeof a.request}; ignored`)
const WHY = REQUEST ? `Why this agent runs: in the session that launched this workflow the user asked: "${REQUEST}". This agent is one step of that work (research-team kit, team-increment.js, stage T4). Do the step below.\n\n` : ''

const REPO = String(a.repo).replace(/\\/g, '/').replace(/\/+$/, '') // forward slashes: these paths go into Bash commands (P14)
const TEAM_REL = String(a.team).replace(/^\.\//, '').replace(/\/+$/, '')
const TEAM = `${REPO}/${TEAM_REL}`
const SCR = String(a.scratch).replace(/\\/g, '/').replace(/\/+$/, '') // forward slashes: these paths go into Bash commands (P14)
const DATE = a.date
const LABEL = String(a.label || `inc-${DATE}`).replace(/[^A-Za-z0-9._-]+/g, '-')
const GROWTH = Number(arg('max_growth') || 400)
const WORDS = file => `python3 "${REPO}/scripts/answer_standard.py" --words "${file}"`
const LAYOUT_CHECK = sk => `python3 "${REPO}/scripts/skill_layout.py" check --member "${sk}"`
const LAYOUT_STATUS = sk => `python3 "${REPO}/scripts/skill_layout.py" status --member "${sk}" --json`
const TALK_CAP = Number.isInteger(a.talk_cap) && a.talk_cap > 0 ? a.talk_cap : 12
const ALLOW = 'frontmatter-date,activation-numbers' // check_ledger.py --allow: what an increment changes by design
const MEMBERS = a.members
const RUN_SLUGS = MEMBERS.map(m => m.slug)
for (const key of ['batch_files', 'batchFiles', 'what']) {
  const v = a[key]
  if (v === undefined || v === null) continue
  if (typeof v !== 'object' || Array.isArray(v)) throw new Error(`team-increment: args.${key} must be an object keyed by member slug, e.g. {"${RUN_SLUGS[0]}": ...}`)
  const unknown = Object.keys(v).filter(k => !RUN_SLUGS.includes(k))
  if (unknown.length) log(`team-increment.js: args.${key} has entries for member(s) not in this run, ignored: ${unknown.join(', ')} (misspelt slug?)`)
}
const STAGES = ['prepare', 'read', 'integrate', 'verify', 'fix']
const FROM = STAGES.indexOf(a.from === 'review' ? 'verify' : (a.from || 'prepare'))
if (FROM < 0) throw new Error(`team-increment: args.from must be one of ${STAGES.join(', ')}`)
if (FROM > 0) log(`args.from = "${STAGES[FROM]}": ${STAGES.slice(0, FROM).join(', ')} skipped; their state is read from disk`)
const BUDGET = Number.isInteger(a.search_budget) && a.search_budget >= 0 ? a.search_budget : 10 * MEMBERS.length
const SHARE = Math.floor(BUDGET / MEMBERS.length)
const SUFFIX = /^(jr|sr|ii|iii|iv)\.?$/i
// family name for author checks and queries: team.json "family_name", else the last word of "name" ("surname" is the
// lens label and may read "N. Higham" when two members share a family name)
function fam(m) { if (m.family_name) return m.family_name; const w = String(m.name).trim().split(/\s+/).filter(x => !SUFFIX.test(x)); return w.length ? w[w.length - 1] : m.name }

function A(prompt, opts) {
  if (!opts || !opts.phase || !opts.label) throw new Error('A() needs opts.phase and opts.label')
  return agent(`${WHY}${prompt}`, opts)
}
function list(x) { return Array.isArray(x) && x.length ? x.join('; ') : '' }
function skillDir(m) { return `${TEAM}/${m.slug}` }
function cardsDir(m) { return `${skillDir(m)}/references/research/cards` }
function handFile(m) { const bf = arg('batch_files'); return bf && bf[m.slug] }
function batchFile(m) { return handFile(m) || `${SCR}/batches-${m.slug}-${LABEL}.json` }
function baseline(m) { return `${SCR}/${m.slug}.before-${LABEL}` }
function backup(m) { return `${baseline(m)}/SKILL.md` }
function ledgerGate(m) {
  return `python3 "${REPO}/scripts/check_ledger.py" "${skillDir(m)}" --before "${baseline(m)}/logical/SKILL.md" --before-ledger "${baseline(m)}/09.md" --allow ${ALLOW}`
}
function changes(m) { return `${SCR}/${m.slug}.changes-${LABEL}.json` }
// A snapshot taken before 2026-12-21 has no folder/. The operator commits after every stage, so HEAD is the next best baseline.
function lossGate(m) { return `python3 "${REPO}/scripts/check_loss.py" "${skillDir(m)}" $([ -d "${baseline(m)}/folder" ] && echo --before "${baseline(m)}/folder" || echo --base HEAD)` }
function saveBaseline(m) {
  const sk = skillDir(m), dir = baseline(m)
  const assemble = `python3 "${REPO}/scripts/skill_layout.py" assemble --member "${sk}" --out "$tmp/logical"`
  const playbook = 'references/solver-developer-playbook.md'
  return `{ [ -d "${SCR}" ] || mkdir -p "${SCR}"; } && if [ ! -d "${dir}" ]; then tmp=$(mktemp -d "${dir}.XXXXXX") && cp "${sk}/SKILL.md" "$tmp/SKILL.md" && { if [ -f "${sk}/layout.json" ]; then ${assemble}; else mkdir "$tmp/logical" "$tmp/logical/references" && cp "$tmp/SKILL.md" "$tmp/logical/SKILL.md" && { [ ! -f "${sk}/${playbook}" ] || cp "${sk}/${playbook}" "$tmp/logical/${playbook}"; }; fi; } && { [ ! -f "${sk}/references/research/09-evidence-ledger.md" ] || cp "${sk}/references/research/09-evidence-ledger.md" "$tmp/09.md"; } && mkdir "$tmp/folder" && tar -C "${sk}" --exclude=private --exclude=txt --exclude='*.pdf' --exclude=holdout.md --exclude=FIDELITY.md -cf - . | tar -C "$tmp/folder" -xf - && mv -Tn "$tmp" "${dir}"; fi`
}
function compareBaseline(m, before = baseline(m)) {
  return `Use the logical/ directory under ${before} for content comparisons. For a laid-out member, run python3 "${REPO}/scripts/skill_layout.py" assemble --member "${skillDir(m)}" --out "$(mktemp -d '${SCR}/${m.slug}.after.XXXXXX')" and compare the assembled sources against their baselines, including all changed material from parts. Review any new assembled source in full. For an unlaid member compare the physical source files against those same baselines. Also compare 09 against its saved copy. Verify moves verbatim and review each changed or removed passage for loss. Use the physical SKILL.md copies for word counts.`
}
function layoutEdit(sk) {
  return `For a member with layout.json, read ${REPO}/references/skill-layout.md and follow the Parts Map. Correct the sentence that owns the claim in place, following the pointer from SKILL.md to the actual file and entry, including continuation pages. Add a measured effect with its conditions or a qualifier in the entry of the component it belongs to. Append a new anatomy to the end of its component file, or to references/anatomies.md for a standalone anatomy when no component exists. Write a new method with its full Evidence and Steps in SKILL.md. Keep operating text such as Inner Tensions and the Roundtable Card in SKILL.md. Edit the complete member folder in place. After additions or updates to reference definitions, run python3 "${REPO}/scripts/skill_layout.py" refresh --member "${sk}". It moves new method evidence to the records, registers edited headings and new parts, updates routing and reference copies, and runs check. Require it to pass.`
}
function what(m) { return a.what && a.what[m.slug] ? a.what[m.slug] : '' }

function teamCtx(m) {
  return `Team: ${TEAM}/. Read ${TEAM}/team.json first: "field" is the research field, "language" the language of the member skills, "roundtable" the roundtable folder, "chase_hints" field-wide open repositories, and "members" the researchers (hint, student_mode, chase_hints). The team was built with the nuwa kit in ${REPO} (rules and templates in ${REPO}/references/, tools in ${REPO}/scripts/). Today is ${DATE}.
Member: ${m.name} (slug ${m.slug}${m.hint ? `; ${m.hint}` : ''}). Skill folder: ${skillDir(m)}/. Where this prompt and the member's entry in team.json differ, team.json wins.
If team.json has "card_dimensions" (e.g. {"D3": "...", "D4": "...", "D5": "..."}), those are what the listed dimensions mean in this field: use them in every card; the digest field names stay the same.`
}

const RULES = `House rules (non-negotiable):
- Preserve supported passages in place on reruns. Add new evidence where it belongs. If a read is truncated, resume at the next line or heading. A growth target or FULL result never calls for rewriting to fit or transferring existing evidence to the ledger.
- Evidence: every claim carries a page ("p. 7") or section reference from the [[page N]] markers of the extracted text ("abstract" for an abstract; a talk: a time "12:34" from the [[t M:SS]] markers of its transcript), or card ids with pages (a talk: [T003 12:34]) in the skill files. Quotes are copied verbatim (line breaks collapsed to single spaces); never put a paraphrase inside quotation marks. If you did not read something, write "not read"; never guess.
- Sources: only public, legitimate material (open access, author-hosted copies, institutional repositories, free proceedings, publisher pages that are openly served). Never Sci-Hub, LibGen, any paywall circumvention, or scraping behind a login. Book bodies are almost never open: use only their legitimately open parts.
- Privacy: never open, read or quote anything under a references/sources/private/ folder. Never put the user's e-mail address (or any personal address) into a request to an outside service; Crossref needs none, and where a service insists on one (Unpaywall) use nuwa-skill@users.noreply.github.com, the address scripts/acquire_fulltexts.py uses.
- Sealed material: the member's references/research/holdout.md lists test items for a later validation (items under an "Unsealed" heading are free). Open it only to learn what to leave out: none of a sealed item's points, quotes or decisions may appear in SKILL.md, 08-deep-reading-synthesis.md, 09-evidence-ledger.md, the technique catalog or any other file SKILL.md tells its user to open, not even where a card or another work states the same point; they wait for the validation that unseals them.
- Scope: edit only the files this step names as its outputs; scratch files go under ${SCR}/. Do not git commit, push, stash, reset or checkout (the operator commits after the stage). Stop a process by its exact PID, never with pkill -f <pattern> (that can kill your own shell).`

function ctx(m) {
  const SK = skillDir(m)
  const w = what(m)
  return `${teamCtx(m)}

Context: ${m.name}'s research-craft skill is ${SK}/SKILL.md. It was already distilled from a full-text reading of the researcher's works: cards in references/research/cards/ (*.md + *.digest.json), index references/research/07-paper-cards.md, synthesis 08-deep-reading-synthesis.md, evidence ledger 09-evidence-ledger.md (SKILL.md links its <a id> anchors), technique catalog references/technique-catalog.md${m.student_mode ? ', student-mode files references/proof-playbook.md, open-problems.md, reading-path.md' : ''}. This is increment "${LABEL}": new material is being carded and folded in.${w ? ` Operator's description of the new material: ${w}` : ''}
House rules for the update: ${REPO}/references/paper-reading-card.md (card format D1–D8, talk cards in its section 五; quotes must pass python3 ${REPO}/scripts/verify_card_quotes.py ${SK}) and its section 三 (conservative update: only add, mark contradictions, a new core method needs ≥3 distinct works plus the four-way validation of ${REPO}/references/research-extraction-framework.md section 三; book material alone never promotes a method, and neither do talks alone: a talk is what the researcher says, the papers show what they do). Those files are in Chinese; their rules apply as written.

${RULES}`
}

// verbatim from team-harvest.js (the DFO harvest's WebFetch prompt): TOTAL counts the rows ON THE PAGE, so a
// truncated WebFetch answer shows up as a mismatch
const SCHOLAR_ROW_PROMPT = 'Return EVERY article row on this page as JSON lines, one per row, in page order, with keys: title, authors, venue, year, cites. Copy text exactly as shown (keep the \'...\' if the author list is truncated). Use null for missing fields. After the rows, on the last line, write TOTAL=<number of rows on this page>. Do not summarise, skip or merge rows.'

const BOOK_PARTS = `BOOK PARTS: start from references/sources/papers/book-leads.json if it exists ({"<work id>": [{"part", "url"}]}: the open parts team-chase.js already found; check each URL still serves what it says) and search only for the books it does not cover. For each book, monograph or thesis in works.json whose body has no open text, look for its legitimately open parts: the table of contents and front matter / preface that the publisher or the authors host, errata lists and addenda on the authors' pages, sample chapters the publisher serves openly, and published reviews that are openly readable (open-access journals, the reviewer's or a society's page). Register each as a B row (next free B number; venue "book material"; kind book-toc, errata, book-addendum or review, and "other" for front matter, a preface or a sample chapter, with the note saying which; these are the kinds scripts/validate_works.py accepts). The book body itself is never fetched.`

// Talk batches (mode "talk"): how to read a recording's caption transcript, verbatim from team-read.js (TALK_TEXT).
const TALK_TEXT = name => `- This is a TALK batch: recordings where ${name} speaks (talks, lectures, panels, podcasts, recorded interviews). Each text file is a caption transcript: "# " header lines (title, URL, channel, upload date, the kind of captions, duration, a caveat), then paragraphs that each start with a [[t M:SS]] marker, the time that paragraph starts in the recording. Read the WHOLE transcript, the question-and-answer part included.
- Speaker check first: from the header, the host's introduction, the self-introduction and what is said, confirm that ${name} is speaking. Captions rarely name speakers: in a panel or an interview attribute a turn to ${name} only where the context makes it clear, and write "speaker unclear" otherwise. If ${name} does not speak, mark the card "unreadable" and add "WRONG-TEXT <id>: <who speaks>" to problems.
- A talk is the researcher's own voice: it shows what they STATE (aims, reasons, judgements, stories, advice); their papers show what they practise. Write the card for what the talk adds beyond the papers, with the dimensions read this way (team.json "card_dimensions" still wins where it is set): D1 why this problem, as they tell it (motivation, origin story, who or what prompted it); D2 the idea as they explain it to this audience (what they emphasise, the intuition or picture they use); D3 assumptions and limits they admit aloud (where the method fails, what they would not claim); D4 explanation devices (analogies, examples, pictures, proof sketches; digest field proof_devices); D5 results and anecdotes cited in the talk, including failed attempts and numbers they mention (digest field experiments); D6 how they position themselves: views of other methods, communities and people, attributed exactly; D7 how they talk: the structure of the talk, recurring phrases, how they handle questions; D8 open problems, predictions, advice to students or the field, and what they say changed their mind. Answers in the Q&A often show the reasoning better than the prepared part: give them their own line.
- Locations are times, never pages: every claim carries the time of the nearest [[t M:SS]] marker before it ("12:34", or a range "12:34–15:10"). In the card heading give the event and the URL: "### <ID> · <title> (<event> <year>, <URL>)".
- Captions: the header's "Captions" line says whether the track was uploaded (made by a person) or is automatic speech recognition. Automatic captions mishear names and technical terms (e.g. "shantanu day" for Santanu Dey, "complexification" for convexification). Copy quotes exactly as the transcript has them; correct a misheard word only inside square brackets ("the [L-BFGS] update"): verify_card_quotes.py skips bracketed text and checks that each quote sits near its time "t". Prefer quotes whose words are clearly right; never present a garbled sentence as their words.
- Read level: full = the whole transcript; partial = part of it (say which minutes); unreadable = the wrong speaker, or a transcript too garbled to use (add "RECAPTION <id>" to problems: a better caption track or a supplied transcript is needed).
- Method links as for papers, with the relation judged on what is SAID: a talk that states a method the skill has supports its Stated evidence; a talk that contradicts what the papers show is a contradiction to report, not to resolve.`

function talksText(m) {
  const SK = skillDir(m)
  return `TALKS (recordings where ${m.name} speaks: talks, lectures, panels, podcasts, recorded interviews and oral histories):
- Candidates: python3 ${REPO}/scripts/find_talks.py ${SK} --out ${SCR}/talks-${m.slug}-${LABEL}.json (YouTube searches on the name through yt-dlp; it lists candidates and marks those already registered, those with the family name in the title and short clips; it decides nothing). Add --query "<name> <topic or event>" for the member's own topics, and look beyond YouTube where the field records talks: Simons Institute, IPAM, Fields, BIRS, ICERM, SLMath (MSRI), IMA, Isaac Newton Institute, INFORMS / SIAM / ISMP / IPCO plenaries and tutorials, summer schools, the "Subject to" podcast and other interview series, oral-history projects, departmental colloquium pages, and the member's homepage list of talks.
- Speaker check for every candidate before it is registered: the title, the description (yt-dlp -J --skip-download <url>, with the command find_talks.py found: $YTDLP, yt-dlp, python3 -m yt_dlp or uvx yt-dlp; or the event page) and the channel must show that ${m.name} (family name ${fam(m)}) speaks: as the speaker, a panellist or the interviewee. Leave out talks ABOUT their work given by others, homonyms, and clips under about five minutes unless they hold a stated view. A talk that only repeats another registered recording (the same talk uploaded twice) is one work: register one and mark the other dup_of.
- Register each as a T row (next free T number, T001 if none): kind "talk" (or "interview" for a podcast, recorded interview or oral history), title as the event lists it, authors "${m.name}" (plus co-speakers of a panel), venue = the event (e.g. "ICM 2026 invited lecture"), year, cites null, doi null, arxiv null, urls [the recording's URL first, then the event page or slides], dup_of null, sources ["youtube"] or the archive's name, and a "note" saying what it is and whose voice it is ("plenary talk, his voice throughout; Q&A from 41:10" or "podcast interview: host's questions, her answers"). Never reuse or renumber an id.
- Transcripts: python3 ${REPO}/scripts/acquire_talks.py ${SK} --only <new T ids> (the uploaded caption track if there is one, otherwise the original-language speech recognition; never a machine-translated track; it writes papers/txt/<slug>.txt with [[t M:SS]] markers and records the caption kind and duration in the row's "talk" key). A row it reports as no-captions stays registered (it gets a metadata card); if the event or podcast publishes its own transcript, save it with [[t M:SS]] markers and give it with --file <id>=<path>.
- Budget: register the talks that add most beyond the papers first (interviews, plenary and prize lectures, tutorials, panels, recent talks); about ${TALK_CAP} new talks per member in one increment, and say in problems which candidates you left for later.`
}

function newPapersText(m) {
  return `NEW PAPERS since ${a.since || 'the "harvested" date in works.json'}:
${m.scholar ? `- Google Scholar has no API and blocks curl, so use WebFetch on https://scholar.google.com/citations?user=${m.scholar}&hl=en&view_op=list_works&sortby=pubdate&cstart=N&pagesize=50 (N = 0, 50, …; newest first) with this prompt, verbatim (the one the harvest uses): "${SCHOLAR_ROW_PROMPT}" If a page looks truncated or the number of JSON lines disagrees with TOTAL, refetch that range with pagesize=20 (cstart=N, N+20, N+40). Stop paging once the rows are older than the cut-off date.` : '- Google Scholar: this member has no Scholar id in team.json, so rely on the sources below.'}
- DBLP: ${m.dblp ? `python3 ${REPO}/scripts/dblp_works.py --pid ${m.dblp} --out ${SCR}/dblp-${m.slug}-${LABEL}.json` : `find the pid with python3 ${REPO}/scripts/dblp_works.py --name "${m.name}" (or --scholar / --orcid), then python3 ${REPO}/scripts/dblp_works.py --pid <pid> --out ${SCR}/dblp-${m.slug}-${LABEL}.json`} (it queries https://sparql.dblp.org/sparql; the dblp.org search/pid REST API sits behind a bot wall).${m.orcid ? `\n- ORCID ${m.orcid}: https://pub.orcid.org/v3.0/${m.orcid}/works with Accept: application/json.` : ''}
- arXiv: the HTML search https://arxiv.org/search/?query=${encodeURIComponent(fam(m))}&searchtype=author (export.arxiv.org answers 406 to cloud IPs).
- DOIs: Crossref https://api.crossref.org/works?query.bibliographic=<title>&query.author=${encodeURIComponent(fam(m))}&rows=3, never with an e-mail or mailto parameter; DataCite has arXiv DOIs (10.48550/arXiv.<id>); OpenAlex only if OPENALEX_API_KEY is set (shared cloud IPs get 429).
- A row is new only if no works.json row has the same normalised title, DOI or arXiv id; a preprint and its published version are one work (mark the duplicate with dup_of as the existing rows do). New Scholar rows get the next free S number; others D (bibliographic database only), H (homepage or CV only), R (report-series item) or X (external document about the researcher, e.g. an interview).`
}

function findPrompt(m, bf) {
  const SK = skillDir(m)
  return `${ctx(m)}

Your job (FIND + PREPARE for increment "${LABEL}"): find new, legitimately open material for ${m.name}'s skill and prepare it for carding. Wanted: ${FIND.join(' and ')}.
Existing state: ${SK}/references/sources/publications/works.json (keys researcher, scholar_user, harvested, works[]), ${SK}/references/sources/papers/INDEX.md (a Read value other than "—" means already carded), ${cardsDir(m)}/.
Leads: this member's chase_hints${list(m.chase_hints) ? ` (${list(m.chase_hints)})` : ' (none given)'}; the team's "chase_hints" in team.json;${m.homepage ? ` the homepage ${m.homepage};` : ''} author and coauthor homepages, institutional repositories, technical-report series, arXiv, HAL, free proceedings, publisher open-access pages, Semantic Scholar / CORE open PDFs. Use curl against these first: the WebSearch tool has a small per-session budget shared by every agent, so keep it for the hard cases. WebSearch allowance for this task: ${SHARE > 0 ? `at most ${SHARE} call(s)` : 'none (curl and WebFetch only)'}; report the number in searches_used. If WebFetch or WebSearch is not loaded, load it with ToolSearch "select:WebFetch,WebSearch".

${FIND.includes('book-parts') ? BOOK_PARTS + '\n\n' : ''}${FIND.includes('new-papers') ? newPapersText(m) + '\n\n' : ''}${FIND.includes('talks') ? talksText(m) + '\n\n' : ''}Register each new item:
- Add a works.json row in the shape of the existing rows (id, title, authors, venue, year, cites, doi, arxiv, urls, kind, dup_of, sources) plus a "note": what the item is, whose voice it is (a review is the reviewer's), and how to read it (e.g. "table of contents: read every line; do not invent chapter content beyond the titles"). plan_reading_batches.py copies the note into the batch file and the reader follows it. Never reuse or renumber an existing id.
- Save a downloaded PDF at ${SK}/references/sources/papers/<slug>.pdf, with <slug> exactly as acquire_fulltexts.py computes it: python3 -c "import sys;sys.path.insert(0,'${REPO}/scripts');import acquire_fulltexts as q;print(q.slug({'id':'B006','year':2011,'title':'<title>'}))". For an item that exists only as a web page (e.g. a review), save its text as papers/txt/<slug>.txt starting with a "[[page 1]]" line (more markers if it is paginated). Check the first page of every file: the right title, and ${m.name} (family name ${fam(m)}) or the book's authors among the authors; delete wrong files.
- python3 ${REPO}/scripts/validate_works.py ${SK} → 0 errors.${FIND.includes('talks') ? `\n- Talks: run python3 ${REPO}/scripts/acquire_talks.py ${SK} --only <new T ids> before acquire_fulltexts.py (it writes the transcripts that acquire_fulltexts.py then indexes, with Pages = minutes).` : ''}
- python3 ${REPO}/scripts/acquire_fulltexts.py ${SK} --only <new ids, comma-separated> (extracts text with [[page N]] markers, OCR fallback for scans with OMP_THREAD_LIMIT=1, adds INDEX.md rows, keeps existing Role/Read values). Exit code 3 means some of these works were rate-limited (HTTP 429): INDEX.md marks them "ratelimited" (not no-oa) and a later plain run retries them; put the "retry:" command it printed in problems and do not start another download beside it.
- python3 ${REPO}/scripts/plan_reading_batches.py ${SK} --round N --core-ids <new ids> > ${bf}, where N is ${a.round ? a.round : 'one more than the highest round among the existing card files (c01 → 1, c2-01 → 2, …)'}. It plans only rows whose Read column is still "—"; if it also plans older unread rows, keep them and name them in problems.
If nothing new and legitimate turns up, change no file and return an empty batches list.
Edit only: works.json, new files under papers/ (and txt/), ${FIND.includes('talks') ? 'raw caption files under talks/ through acquire_talks.py, ' : ''}INDEX.md and abstracts.json through acquire_fulltexts.py, and ${bf}.
Return the new ids, the batch file, its batches (bid, mode, number of works) and problems.`
}

function planPrompt(m, bf) {
  return `${teamCtx(m)}

Your job (PLAN, read-only): list the reading batches of increment "${LABEL}" in the batch file ${bf} (JSON from scripts/plan_reading_batches.py: {"summary", "batches": [{"bid", "mode", "papers": [...]}]}). With python report, for each batch, bid, mode and number of works; new_ids = all work ids in the file. For every non-abstract batch check that each work's "txt" file exists (relative paths are relative to ${REPO}); add "MISSING-TXT <bid> <id>" to problems for each one missing. If the file is missing or invalid, return batch_file_ok false and say why. Do not edit any file.`
}

function readPrompt(m, b, bf, retry) {
  const SK = skillDir(m), CARDS = cardsDir(m), PAP = `${SK}/references/sources/papers`
  const isAbs = b.mode === 'abstract'
  return `${ctx(m)}

Your job (READ, increment "${LABEL}"): write cards for every item of batch ${b.bid} (mode ${b.mode}). Print the items with:
  python3 -c "import json;b=[x for x in json.load(open('${bf}'))['batches'] if x['bid']=='${b.bid}'][0];[print(p) for p in b['papers']]"
Relative "txt" paths are relative to ${REPO}. Read ${REPO}/references/paper-reading-card.md (card format) and the core research methods, heuristics, taste and Honest Boundary sections of ${SK}/SKILL.md first. Use no WebSearch in this step (the find step spent this member's allowance); curl and WebFetch are fine.
If the skill has a Parts Map, open the files it names for the question before using their steps, quotations or numbers.
How to read:
- Every item's "note", when present, says what it is, whose voice it is and how to read it: follow it. A published review is the reviewer's voice, never the authors'. A table of contents is "title only": infer the book's architecture (what comes first, what gets a whole chapter, what is left out) and label inferences as such; never invent chapter content. Errata and addenda are the authors' public self-correction: record what they correct, with pages.
${isAbs ? `- This is an abstract batch (no open text): use abstracts.json; for a missing abstract try Crossref (https://api.crossref.org/works/<doi>, no e-mail parameter), https://arxiv.org/abs/<id> or the publisher landing page, and record a found abstract verbatim in ${PAP}/abstracts-chase-${b.bid}.json (keyed by the work ids of this batch exactly as listed, plus "<id>__src" with the URL; never a DOI, a title or an invented id: scripts/merge_chase.py keeps back a whole file that holds an id missing from works.json / INDEX.md). Write compact abstract-level cards (D1, D2, D8; "inferred from title" for metadata-only items).` : b.mode === 'talk' ? TALK_TEXT(m.name) : `- Full-text items: core → whole text, all of D1–D8; supplement → abstract, introduction, method statement, main results, evaluation setup, conclusion (short card); books over 150 pages → chapter level with a "Chapter map". Check the first page first: the right title and ${m.name} (family name ${fam(m)}) or the book's authors among the authors; otherwise mark "unreadable" with "WRONG-TEXT <id>" in problems. Garbled or empty text → "unreadable" with "REOCR <id>".`}
Write ${CARDS}/${b.bid}.md (batch header "Batch intent / Focus dimensions / Material roles", with the intent naming increment "${LABEL}"; then one card per item, heading "### <ID> · <title> (<venue> <year>, <DOI/arXiv or URL>)", read level under it, "**Method links**:", "**Transferable techniques**:", "**Quotes**:" ≤2 verbatim with page, or with time for a talk) and ${CARDS}/${b.bid}.digest.json (a JSON array in the same object shape as the other digest files in that folder: id, year, title, read_level, contribution, problem_entry, key_idea, assumptions, proof_devices, experiments, positioning, writing, limits_future, method_links, new_pattern_candidates, transferable, coauthors, quotes; method_links[].method written "Method N"; a talk's quotes are {"text", "t": "12:34"} and its pages fields hold times).
Link each card to the skill's existing Method N / heuristics / research taste / Honest Boundary items it supports, varies or contradicts. Card language: the language of the texts read.
Then run python3 ${REPO}/scripts/verify_card_quotes.py ${SK} and fix any failing quote of THIS batch (exact text or no quotation marks; for a talk, a "[TIME …]" line means "t" is missing or off: set it to the [[t M:SS]] marker before the words) until it exits 0.
Edit no file other than the two card files${isAbs ? ` and abstracts-chase-${b.bid}.json` : ''}.${retry ? '\nA previous attempt at this batch died or wrote no cards; files it left may exist. Overwrite them.' : ''}
Return the structured status (bid "${b.bid}").`
}

function integratePrompt(m, s) {
  const SK = skillDir(m)
  const reports = s.batches.map((b, i) => s.reports[i] ? { bid: b.bid, cards_written: s.reports[i].cards_written, unreadable: s.reports[i].unreadable, problems: s.reports[i].problems } : { bid: b.bid, agent: FROM >= STAGES.indexOf('integrate') ? 'not run in this invocation (args.from): the cards are on disk' : 'died' })
  return `${ctx(m)}
The new cards are written: ${s.batches.map(b => `cards/${b.bid}.md`).join(', ')} (+ .digest.json). Readers' reports: ${JSON.stringify(reports)}

Your job (INTEGRATE, conservative): fold the new cards into the skill.
0. Make room first: python3 "${REPO}/scripts/skill_layout.py" ensure --member "${SK}" --reserve ${GROWTH}. It moves records out verbatim when the core or a part is nearly full and does nothing otherwise. If it exits 1, go on without shortening anything and report its message. Then, before editing, save the baseline: ${saveBaseline(m)}. Keep the first snapshot, including an absent 09. Stop before editing if the snapshot fails. If any papers/abstracts-chase-*.json was written, merge it with python3 ${REPO}/scripts/merge_chase.py ${SK} (merges abstracts without overwriting, then reruns acquire_fulltexts.py; --no-acquire if the network is down). Run python3 ${REPO}/scripts/verify_card_quotes.py ${SK}: every quote must be exact before anything is folded in (fix failing quotes in the new cards).
1. 07-paper-cards.md: regenerate it from the digests with python3 ${REPO}/scripts/build_card_index.py ${SK} --date ${DATE} (rows for the new cards, coverage row from team_status.py; do not edit rows by hand). If the script refuses (exit 2: this 07 was built by hand or by an older script, in its own format), keep that format: add rows for the new card ids like the neighbouring rows and update the coverage numbers in its header from this member's row of python3 ${REPO}/scripts/team_status.py ${TEAM} --coverage.
2. 08-deep-reading-synthesis.md: add a section "Increment ${LABEL} (${DATE})": what the new material adds or changes per existing method / heuristic / taste item, with card ids and pages; for book material also what the book's own organisation (table of contents, preface), the errata/addenda and the external reviews show; record rejected updates. New papers can support a promotion only if the pattern now appears in ≥3 distinct works (old and new cards together) and passes all four checks; say so explicitly. scripts/quality_check.py requires 3–7 core methods. If a qualifying promotion would exceed seven, record its procedure and evidence in 08 as a qualified candidate held for the method count and report it in the summary. Book material alone never promotes, and neither do talks alone. For talks also record what they add that the papers do not: stated reasons and origin stories, views of other methods and people, advice, predictions, and where what they say differs from what the papers show (a say–do gap to report, not to resolve).
3. Add only what the material genuinely supports. For SKILL.md alone, use about ${GROWTH} budget words of growth as guidance for what belongs in the core. Measure the before and after counts using the first column of ${WORDS(backup(m))} and ${WORDS(SK + '/SKILL.md')}. Preserve supported content in full regardless of growth. If the core would exceed 13,000 budget words, report it as FULL and follow the size instructions below.
   ${layoutEdit(SK)} Keep existing ledger anchors and the card key current.
   For a member without layout.json, apply the update in SKILL.md and put supporting detail in 09-evidence-ledger.md under the matching anchors. Typical additions, in the appropriate files, include a Stated-evidence line where a book's structure or preface, or a talk, states a method's priority or its reason (a talk is cited by time: [T003 12:34]); an evidence line for public self-correction (errata) where a heuristic or taste item covers it; a reception / peer-view line from a review, attributed to the reviewer by name; and a Research Trajectory "Latest" line for a new edition or new work. Update the Honest Boundary to say exactly what new material was read (and, for books, that the body was not; for talks, how many recordings, and that automatic captions were read, not the audio). Do not change the frontmatter (except "researched:" → ${DATE}), Activation Rules (except the values of existing coverage numbers inside the quoted first-activation disclaimer; preserve its wording, punctuation, quote marks and all text outside them), ${m.student_mode ? 'Student Mode, ' : ''}Research Integrity Rules or the method numbering.
4. references/technique-catalog.md: any transferable device from the new cards (card ids, pages). references/sources/RESOURCES.md: rows for the new sources (✅ verified, URL from works.json). references/research/05-peer-critique.md: published reviews (reviewer's voice). references/research/01-publications.md and 06-trajectory.md: new works.${m.student_mode ? ' Student mode: reading-path.md (a book-based stage from a table of contents is labelled "from the table of contents; chapters not read"), proof-playbook.md (proof devices from addenda or new papers, with pages), open-problems.md (open problems the new works state).' : ''}
5. Gates: python3 ${REPO}/scripts/mark_read_from_cards.py ${SK}; python3 ${REPO}/scripts/verify_card_quotes.py ${SK} → exit 0 (all exact, no TIME problem); python3 ${REPO}/scripts/quality_check.py ${SK}/SKILL.md → 12/12; python3 ${REPO}/scripts/check_ledger.py ${SK} → every SKILL.md → ledger anchor resolves; python3 ${REPO}/scripts/check_citations.py ${SK} → 0 problems (the new cards' ids and pages resolve; a substitute version is cited as [ID TR pp. …]); python3 ${REPO}/scripts/check_links.py ${SK} → 0 broken; python3 ${REPO}/scripts/answer_standard.py --check ${SK}/SKILL.md → 0 ✗ (the Answer Standard placement sentence stays verbatim at the end of the disclaimer line).
    If layout.json exists, run ${LAYOUT_CHECK(SK)}. For every member run ${LAYOUT_STATUS(SK)} and report FULL and both SPLIT severities in the summary. Report size issues for the operator and keep supported content in full.
    Last, ${lossGate(m)} --stub "${changes(m)}" lists every sentence that is gone, cut short or lost a number, source or qualifier. Put back what can stay. For the rest fill in reason and evidence in that file (python3 ${REPO}/scripts/check_loss.py --help); an updated coverage count is "superseded" with the command that printed it, new wording that still says all of it is "kept". Then ${lossGate(m)} --declared "${changes(m)}" → exit 0.
Edit only: 07, 08, 09, SKILL.md, technique-catalog.md, RESOURCES.md, 01/05/06${m.student_mode ? ', the student-mode files' : ''}, the layout files for a member with layout.json, quote fixes in the new cards, INDEX.md via mark_read_from_cards.py, abstracts.json via merge_chase.py.
Report files changed, the SKILL.md budget word count before/after, and what you decided not to add based on the evidence.`
}

function verifyPrompt(m, integ) {
  const SK = skillDir(m)
  return `${ctx(m)}
The new material was carded and integrated (integration report: ${integ ? JSON.stringify(integ) : 'not available: this run resumed at the review (args.from), so read the files and the diff'}). You are a READ-ONLY reviewer: do not edit files. Use git -C ${REPO} diff -- ${TEAM_REL}/${m.slug} plus the untracked new card files. ${compareBaseline(m)} Check:
1. Every new claim in SKILL.md, the layout files, 08, 09, technique-catalog, RESOURCES, 01/05/06${m.student_mode ? ', reading-path, proof-playbook, open-problems' : ''} is supported by a new card and by the text at the cited page or, for a talk, at the cited time (open the txt files). Reviews are attributed to the reviewer, never the authors; table-of-contents inferences are labelled (no invented chapter content); a talk's statement is labelled as stated (what they say), not as practice, and no method is promoted on talks alone.
2. python3 ${REPO}/scripts/verify_card_quotes.py ${SK} exits 0 (all exact, no TIME problem); python3 ${REPO}/scripts/quality_check.py ${SK}/SKILL.md is 12/12; frontmatter (except "researched:"), Activation Rules (except for updating existing numeric values inside the quoted first-activation disclaimer; check its words, punctuation and placement sentence verbatim), ${m.student_mode ? 'Student Mode, ' : ''}Research Integrity Rules unchanged (item 4's check_ledger.py run checks exactly this). Compare the first columns of ${WORDS(backup(m))} and ${WORDS(SK + '/SKILL.md')} to report SKILL.md growth. Treat ${GROWTH} budget words as guidance for placement and check that no supported content was cut or compressed to meet it.
3. For each new core method, confirm ≥3 distinct works and all four checks in 08. Confirm the 3–7 core methods gate in scripts/quality_check.py and that 08 preserves each qualifying candidate held for the method count with its procedure and evidence. Confirm those candidates are reported and contradictions are marked.
4. Every card id cited exists in 07-paper-cards.md; every ledger anchor linked from SKILL.md exists and nothing of the pre-increment SKILL.md was lost: ${ledgerGate(m)} (the --allow items are the researched: date and existing numeric values inside the quoted first-activation disclaimer; the script prints them as "~ allowed" lines, and every "✗" line is a finding, never excused by judgement); ${lossGate(m)} --declared "${changes(m)}" exits 0 (without --declared if that file does not exist), and each declared reason holds when you open its evidence: content that could have stayed is a finding; python3 ${REPO}/scripts/check_links.py ${SK} is clean; python3 ${REPO}/scripts/check_citations.py ${SK} reports 0 problems; INDEX.md's Read column is filled for the new ids.
5. Run ${LAYOUT_STATUS(SK)}. FULL and SPLIT go to the operator through the fixer's status result. Omit size findings from the fix list. If layout.json exists, run ${LAYOUT_CHECK(SK)} and check that the increment is in the relevant files in full.
Report findings with severity (blocker = unsupported claim or broken rule; major = misleading or gate failing; minor = polish) and a concrete fix each.`
}

function fixPrompt(m, findings, round) {
  const SK = skillDir(m)
  return `${ctx(m)}
${round > 1 ? 'After the first fix round some gates still fail.' : FROM >= STAGES.indexOf('fix') ? 'This run resumed at the fix stage (args.from), after a human edit: there are no reviewer findings; run every gate below and fix what fails.' : 'A reviewer checked the increment.'} Findings: ${JSON.stringify(findings)}
Your job (FIX${round > 1 ? ', round ' + round : ''}): verify each finding against the files and texts, apply the ones you confirm (blockers and majors always). Leave supported content as it is when status reports FULL or SPLIT, even if a reviewer asks for a size fix. Keep the baseline intact.
${layoutEdit(SK)}
${compareBaseline(m)}
Then run every gate and report each in gates (name, command, passed, detail):
- quotes: python3 ${REPO}/scripts/verify_card_quotes.py ${SK} → exit 0 (all exact, no TIME problem)
- quality_check: python3 ${REPO}/scripts/quality_check.py ${SK}/SKILL.md → 12/12
- citations: python3 ${REPO}/scripts/check_citations.py ${SK} → 0 problems
- ledger: ${ledgerGate(m)} → no "✗" line (anchors resolve, nothing lost; the researched: date and existing numeric values inside the quoted disclaimer show as "~ allowed")
- loss: ${lossGate(m)} --declared "${changes(m)}" → exit 0 (leave out --declared if nothing is declared). Restore a passage before you declare it gone; length is never a reason
- links: python3 ${REPO}/scripts/check_links.py ${SK} → 0 broken
- answer_standard: python3 ${REPO}/scripts/answer_standard.py --check ${SK}/SKILL.md → 0 ✗ (preserve wording and punctuation, including the placement sentence at line end; update only existing numeric values inside the quote)
- growth: Compare the first columns of ${WORDS(backup(m))} and ${WORDS(SK + '/SKILL.md')}. Report the net increase in SKILL.md in detail. The ${GROWTH}-word figure is guidance and exceeding it does not fail this gate.
- layout: when layout.json exists, run ${LAYOUT_CHECK(SK)} → exit 0. Otherwise report layout_absent after running test ! -e "${SK}/layout.json" → exit 0. Return exactly one of these two results.
- status: always run ${LAYOUT_STATUS(SK)}. Copy its complete stdout JSON into detail and set passed from exit 0. The workflow prints every FULL and SPLIT result with the operator action. Leave supported content as it is.
For any missing script other than skill_layout.py, do the equivalent check with Python and say so in detail. If status or check cannot run, report that gate as failed.
Edit only the files the integration step owns and the new cards. Report what you changed and declined.`
}

const PREP = {
  type: 'object',
  properties: {
    batch_file_ok: { type: 'boolean' },
    batch_file: { type: 'string' },
    new_ids: { type: 'array', items: { type: 'string' } },
    batches: { type: 'array', items: { type: 'object', properties: { bid: { type: 'string' }, mode: { type: 'string' }, papers: { type: 'number' } }, required: ['bid', 'mode', 'papers'] } },
    problems: { type: 'array', items: { type: 'string' } },
    searches_used: { type: 'number' },
  },
  required: ['batch_file_ok', 'batch_file', 'new_ids', 'batches', 'problems'],
}
const STATUS = {
  type: 'object',
  properties: {
    bid: { type: 'string' },
    cards_written: { type: 'number' },
    unreadable: { type: 'array', items: { type: 'string' } },
    problems: { type: 'array', items: { type: 'string' } },
  },
  required: ['bid', 'cards_written', 'unreadable', 'problems'],
}
const OUT = {
  type: 'object',
  properties: {
    files_changed: { type: 'array', items: { type: 'string' } },
    words_before: { type: 'number' },
    words_after: { type: 'number' },
    not_added: { type: 'array', items: { type: 'string' } },
    summary: { type: 'string' },
    problems: { type: 'array', items: { type: 'string' } },
  },
  required: ['files_changed', 'words_before', 'words_after', 'not_added', 'summary', 'problems'],
}
const FINDINGS = {
  type: 'object',
  properties: { findings: { type: 'array', items: { type: 'object', properties: { severity: { type: 'string', enum: ['blocker', 'major', 'minor'] }, file: { type: 'string' }, problem: { type: 'string' }, fix: { type: 'string' } }, required: ['severity', 'problem', 'fix'] } } },
  required: ['findings'],
}
const FIX = {
  type: 'object',
  properties: {
    applied: { type: 'number' },
    declined: { type: 'array', items: { type: 'string' } },
    gates: { type: 'array', items: { type: 'object', properties: { name: { type: 'string' }, command: { type: 'string' }, passed: { type: 'boolean' }, detail: { type: 'string' } }, required: ['name', 'command', 'passed', 'detail'] } },
    summary: { type: 'string' },
  },
  required: ['applied', 'declined', 'gates', 'summary'],
}

async function prepareStage(m) {
  const bf = batchFile(m)
  if (FROM >= STAGES.indexOf('verify')) return { slug: m.slug, bf, batches: [], resumed: true }
  const search = FIND.length && !handFile(m) && FROM === 0
  if (FIND.length && handFile(m)) log(`${m.slug}: batch file given in args.batch_files; no search for this member`)
  else if (FIND.length && FROM > 0) log(`${m.slug}: args.from skips the search; listing ${bf}`)
  const p = search
    ? await A(findPrompt(m, bf), { label: `find:${m.slug}`, phase: 'Prepare', schema: PREP })
    : await A(planPrompt(m, bf), { label: `plan:${m.slug}`, phase: 'Prepare', schema: PREP, effort: 'low' })
  if (!p) { log(`${m.slug}: prepare agent returned nothing; member skipped`); return { slug: m.slug, stopped: 'prepare agent failed' } }
  if (!p.batch_file_ok || !p.batches.length) {
    log(`${m.slug}: nothing to read (${search ? 'no new legitimate material found' : `batch file ${bf} missing, invalid or empty`}${p.problems.length ? `; ${list(p.problems)}` : ''}); member skipped`)
    return { slug: m.slug, stopped: 'nothing to read', prepare: p }
  }
  if (p.problems.length) log(`${m.slug}: prepare reported ${p.problems.length} problem(s), e.g. ${p.problems.slice(0, 3).join('; ')} (full list in the result)`)
  const noTxt = new Set(p.problems.filter(x => /^MISSING-TXT\s/.test(x)).map(x => x.split(/\s+/)[1]))
  const batches = p.batches.filter(b => !noTxt.has(b.bid))
  if (batches.length < p.batches.length) log(`${m.slug}: skipping ${p.batches.length - batches.length} batch(es) whose text files are missing (${[...noTxt].join(', ')}); run python3 scripts/acquire_fulltexts.py ${TEAM_REL}/${m.slug} first`)
  if (!batches.length) return { slug: m.slug, stopped: 'text files missing', prepare: p }
  log(`${m.slug}: ${p.new_ids.length} new item(s) in ${batches.length} batch(es)`)
  return { slug: m.slug, bf: p.batch_file || bf, batches, prepare: p }
}

async function readStage(s, m) {
  if (s.stopped) return s
  if (FROM >= STAGES.indexOf('integrate')) return { ...s, reports: [], failed: [] }
  const run = (b, retry) => A(readPrompt(m, b, s.bf, retry), { label: `read:${m.slug}:${b.bid}${retry ? ':retry' : ''}`, phase: 'Read', schema: STATUS })
  const reports = await parallel(s.batches.map(b => () => run(b, false)))
  const bad = () => s.batches.filter((b, i) => !reports[i] || !(reports[i].cards_written > 0))
  const failed1 = bad()
  if (failed1.length) {
    log(`${m.slug}: retrying ${failed1.length} batch(es) once: ${failed1.map(b => b.bid).join(', ')}`)
    const again = await parallel(failed1.map(b => () => run(b, true)))
    failed1.forEach((b, j) => { if (again[j]) reports[s.batches.indexOf(b)] = again[j] })
  }
  const failed = bad().map(b => b.bid)
  if (failed.length === s.batches.length) { log(`${m.slug}: no batch produced cards; integration skipped`); return { ...s, reports, stopped: 'no cards written' } }
  if (failed.length) log(`${m.slug}: no cards for ${failed.join(', ')}; integrating the rest, rerun later with a batch file holding only those`)
  return { ...s, reports, failed }
}

async function integrateStage(s, m) {
  if (s.stopped) return s
  if (FROM >= STAGES.indexOf('verify')) return { ...s, integ: null }
  const integ = await A(integratePrompt(m, s), { label: `integrate:${m.slug}`, phase: 'Integrate', schema: OUT })
  if (!integ) { log(`${m.slug}: integrate agent returned nothing; member stopped before review`); return { ...s, stopped: 'integrate agent failed' } }
  log(`${m.slug}: SKILL.md ${integ.words_before} → ${integ.words_after} budget words (guidance +${GROWTH}); ${integ.files_changed.length} file(s) changed`)
  return { ...s, integ }
}

async function verifyStage(s, m) {
  if (s.stopped) return s
  if (FROM >= STAGES.indexOf('fix')) return { ...s, findings: [] }
  const v = await A(verifyPrompt(m, s.integ), { label: `verify:${m.slug}`, phase: 'Verify', schema: FINDINGS })
  if (!v) log(`${m.slug}: reviewer returned nothing; the fix agent will still run every gate`)
  const findings = v ? v.findings : []
  log(`${m.slug}: ${findings.length} findings (${findings.filter(f => f.severity === 'blocker').length} blockers)`)
  return { ...s, findings }
}

// Workflow scripts run standalone. Keep this result handling aligned with the other member workflow.
function evaluateGates(fix, m) {
  const sk = skillDir(m)
  const missing = (name, detail) => ({ name, detail, command: '' })
  const checks = Array.isArray(fix?.gates) ? fix.gates.filter(g => g && typeof g.name === 'string') : []
  const required = ['quality_check', 'quotes', 'ledger', 'loss', 'citations', 'links', 'answer_standard', 'growth']
  const retry = required.flatMap(name => {
    const rows = checks.filter(g => g.name === name)
    if (rows.length !== 1) return [missing(name, 'expected one gate result')]
    return rows[0].passed === true ? [] : rows
  })
  const layouts = checks.filter(g => g.name === 'layout' || g.name === 'layout_absent')
  if (layouts.length !== 1) retry.push(missing('layout', 'expected a check result or a verified layout_absent result'))
  else if (layouts[0].passed !== true) retry.push(layouts[0])

  const statuses = checks.filter(g => g.name === 'status')
  let files
  if (statuses.length === 1) {
    try { files = JSON.parse(statuses[0].detail) } catch { /* malformed or missing stdout */ }
  }
  const valid = files?.['SKILL.md'] && Number.isInteger(files['SKILL.md'].budget_words) &&
    Object.entries(files).every(([path, info]) => {
      if (info?.verdict === 'OK') return info.severity === 'ok'
      if (path === 'SKILL.md') return typeof info?.verdict === 'string' && info.verdict.startsWith('FULL:') && info.severity === 'error'
      return /^references\/[^/]+\.md$/.test(path) && typeof info?.verdict === 'string' &&
        info.verdict.startsWith('SPLIT:') && ['warning', 'error'].includes(info.severity)
    })
  const size = valid ? Object.entries(files).filter(([, info]) => info.severity !== 'ok') : []
  const sizeError = size.some(([, info]) => info.severity === 'error')
  if (!valid) retry.push({ ...missing('status', 'expected one status result with its JSON output'), command: LAYOUT_STATUS(sk) })
  else if (!sizeError && statuses[0].passed !== true) retry.push(statuses[0])

  const shell = value => "'" + value.replace(/'/g, "'\\''") + "'"
  const cli = `python3 scripts/skill_layout.py`
  const member = `${TEAM_REL}/${m.slug}`
  const notes = size.map(([path, info]) => {
    if (path === 'SKILL.md') {
      const action = layouts.length === 1 && layouts[0].passed === true && layouts[0].name === 'layout_absent'
        ? `Checkpoint the complete reviewed member in git, then run ${cli} migrate --member ${shell(member)} as a pure move.`
        : 'Move records out verbatim using references/skill-layout.md. Confirm the layout first if its gate result is missing.'
      return `FULL: ${member}/${path} (${info.budget_words} budget words). ${action}`
    }
    const action = /^references\/(?:profile|sources)\.md$/.test(path) || info.verdict.includes('needs allocation by a person')
      ? 'Needs a person to allocate this file verbatim and update the layout.'
      : `Run ${cli} split --member ${shell(member)} --file ${shell(path)}.`
    return `SPLIT (${info.severity}): ${member}/${path}. ${action}`
  })
  return { retry, failing: [...new Set([...retry.map(g => g.name), ...(sizeError ? ['status'] : [])])], notes }
}

async function fixStage(s, m) {
  if (s.stopped) return s
  let fix = await A(fixPrompt(m, s.findings, 1), { label: `fix:${m.slug}`, phase: 'Fix', schema: FIX })
  let result = evaluateGates(fix, m)
  let rounds = 1
  if (result.retry.length) {
    log(`${m.slug}: gate(s) missing or failing: ${result.retry.map(g => g.name).join(', ')}; one more fix round`)
    const findings = result.retry.map(g => ({
      severity: 'blocker', file: 'gate', problem: `${g.name}: ${g.detail}`,
      fix: g.command ? `Rerun ${g.command} and report the result.` : `Run and report the required ${g.name} gate.`,
    }))
    const fix2 = await A(fixPrompt(m, findings, 2), { label: `fix2:${m.slug}`, phase: 'Fix', schema: FIX })
    rounds = 2
    if (fix2) { fix = fix2; result = evaluateGates(fix, m) }
  }
  if (result.failing.length) log(`${m.slug}: gates still failing: ${result.failing.join(', ')}`)
  return { ...s, fix, fix_rounds: rounds, gates_failing: result.failing, gate_retries: result.retry, size_notes: result.notes }
}

const results = await pipeline(MEMBERS, prepareStage, readStage, integrateStage, verifyStage, fixStage)
const members = results.map((r, i) => r || { slug: MEMBERS[i].slug, stopped: 'a stage threw; this member was dropped (see the run transcript)' })
const ready = members.filter(r => r.gates_failing?.length === 0).map(r => r.slug)
const searches = members.reduce((s, r) => s + ((r.prepare && r.prepare.searches_used) || 0), 0)
if (FIND.length && FROM === 0) log(`WebSearch calls reported by the find agents: ${searches} (budget ${BUDGET})`)
const retry = members.filter(r => r.gate_retries?.length).map(r => r.slug)
// talks folded in: the quoted first-activation disclaimer may still say that no talk was read, and this workflow may change
// only the numbers inside it (check_ledger.py --allow activation-numbers); found in the first talk increment (2026-12-03)
const talked = members.filter(r => r.integ && (r.batches || []).some(b => b.mode === 'talk')).map(r => r.slug)
return {
  stage: 'T4 increment',
  label: LABEL,
  date: DATE,
  members: members.map(r => ({
    slug: r.slug,
    stopped: r.stopped || null,
    batch_file: r.bf || null,
    new_ids: r.prepare ? r.prepare.new_ids : [],
    searches_used: r.prepare ? r.prepare.searches_used || 0 : 0,
    prepare_problems: r.prepare ? r.prepare.problems : [],
    batches_failed: r.failed || [],
    integrate: r.integ || null,
    findings: r.findings ? r.findings.length : null,
    fix: r.fix || null,
    fix_rounds: r.fix_rounds || 0,
    gates_failing: r.gates_failing || null,
    size_notes: r.size_notes || [],
  })),
  next: [
    ...(retry.length ? [`Gates missing or still failing for ${retry.join(', ')}: resolve the listed gates, then rerun with args.from: "fix" (gates and fixes only) or "verify" (review again), same label.`] : []),
    ...members.flatMap(r => r.size_notes || []),
    'Report each qualified candidate held in 08 for the method count.',
    ...(members.some(r => r.size_notes?.length) ? ['Rerun the member gates after allocation with args.from: "fix", same label.'] : []),
    ...(talked.length ? [`Talks were folded into ${talked.join(', ')}: read the quoted first-activation disclaimer in each SKILL.md's Activation Rules. If it still says that no talk or transcript was read, change those words by hand (this workflow may change only the numbers inside the quote), keep the Answer Standard placement sentence, rerun python3 scripts/answer_standard.py --check, and record the hand edit in teams/DISTILLATION_LOG.md (check_ledger.py --before then reports that one edit as ✗).`] : []),
    ...(ready.length ? [`Claim audit of the increment, before you commit it (references/claim-audit.md): python3 scripts/audit_claims.py ${TEAM_REL}/<slug> --sample --n 10 --since HEAD --files SKILL.md,references/research/09-evidence-ledger.md --out ${SCR}/audit-<slug>-${LABEL}.json. For a member with layout.json, add the changed layout Markdown files to the comma-separated --files list. Sample only claims this increment added or changed (after a commit, give --since the commit before it). Two fresh auditors (labels A, B) judge it alone; --disputes <A.json> <B.json> --packet <packet> --out ${SCR}/adjudicate-<slug>-${LABEL}.json; a third fresh agent rules on the disputes; then --report <A.json> <B.json> [--adjudicator <C.json>] --packet <packet> (unsupported must be 0).`,
      `Commit ${ready.join(', ')}: bash scripts/team_commit.sh ${TEAM_REL}/<slug> "increment(<slug>): ${LABEL}" (works.json, INDEX.md, abstracts, cards, 07–09, SKILL.md and reference files; never PDFs, txt/ or private/).`] : ['No member is ready to commit.']),
    'After the increment gates pass, run team-integrate.js so the team README, DEEP-READING.md coverage and roundtable reflect the increment.',
  ],
}
