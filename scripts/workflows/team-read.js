export const meta = {
  name: 'team-read',
  description: 'T3.5 deep reading: per team member, read each planned batch of open full texts or abstracts into D1-D8 paper cards, then gate the round (cards complete, quotes verbatim, Read column filled)',
  whenToUse: 'After plan_reading_batches.py has written a batch file for each member (research-team playbook, stage T3.5). For throughput launch one workflow per member in parallel.',
  phases: [
    { title: 'Plan', detail: 'list the batches in each member batch file (or the bids args.batches gives) and take their on-disk inventory: skip batches already carded, keep cards that lack a digest, find missing texts' },
    { title: 'Read', detail: 'one agent per batch writes cards/<bid>.md + <bid>.digest.json; one retry per failed batch' },
    { title: 'Gate', detail: 'per member: cards complete, merge_chase, verify_card_quotes all exact, mark_read_from_cards, team_status' },
  ],
}

/*
 * team-read.js · research-team kit, stage T3.5 (deep reading into paper cards).
 * Launch:  Workflow({ scriptPath: '<repo>/scripts/workflows/team-read.js', args: { ... } })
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
 * Args specific to team-read:
 *   args.round       reading round number (default 1); only used to build the default batch-file path
 *   args.batch_files optional {slug: absolute path}: the batch JSON of each member, written by
 *                      python3 scripts/plan_reading_batches.py <team>/<slug> --out-dir <scratch> [--no-abstract]
 *                    (it writes <scratch>/batches-<slug>-r<N>.json, the default path below, and prints N)
 *                    default: <scratch>/batches-<slug>-r<round>.json (old name batchFiles still accepted, with a log line)
 *   args.batches     optional {slug: [{bid, mode}]}: run this batch list instead of every batch of the batch file. The Plan
 *                    agent still runs, for these bids only: the same on-disk inventory as without args.batches (cards and
 *                    digest present, cards without digest, MISSING-TXT); a bid the batch file lacks is a failure
 *   args.only        optional {slug: [bid, ...]}: run only these batches of that member (the others are logged as skipped)
 *   args.overwrite   default false: a batch whose cards/<bid>.md and <bid>.digest.json both exist is skipped (resume), and
 *                    one whose <bid>.md exists without <bid>.digest.json is not re-read either (re-reading would overwrite
 *                    the cards): it is reported as "cards present, digest missing". true re-reads both kinds.
 * Status (the return value's "status", also per member): "complete" (every batch run now passed the Gate: cards
 *   complete, ids match the plan, quotes all exact), "already_complete" (nothing to read: every batch listed already
 *   had cards and digest, or none was listed), "pending" (batches left: texts missing, cards without digest, batches
 *   left out by args.only) or "failed" (no batch file or Plan agent, readers that wrote no cards, a Gate that returned
 *   nothing, incomplete cards, id mismatches, quotes not found). "next" moves on to the next round only after
 *   "complete" or "already_complete"; otherwise it lists what to fix first.
 *   args.retry       default true: re-run a batch once when its agent died or wrote no cards
 *   args.search_budget  WebSearch calls this run may use in total (default 8 per member). Only abstract batches search
 *                    (full-text batches read files); each abstract batch gets an equal share. The session has about 200
 *                    WebSearch calls shared by every agent (research-team playbook §六).
 *   Per-member maps (batch_files, batches, only) are keyed by member slug. A key that is not a member of this run is
 *   logged; for "only" it stops the run when a member of the run has no entry (a misspelt slug would otherwise read
 *   every batch of that member again, and with overwrite: true overwrite its cards).
 *
 * Writes (per member): <team>/<slug>/references/research/cards/<bid>.md + <bid>.digest.json;
 *   abstract batches may add papers/abstracts-chase-<bid>.json and open PDFs they found; the Gate merges the
 *   abstracts (scripts/merge_chase.py), fixes failing quotes and fills INDEX.md's Read column.
 * Next (the return value's "next" gives the exact commands): commit the member's references/ (PDFs and txt/ are
 *   git-ignored); REOCR ids → acquire_fulltexts.py --reocr, WRONG-TEXT ids → --drop, then plan_reading_batches.py
 *   --out-dir <scratch> --reread <ids> and a further round; new open texts → a further round; then team-synthesize.js.
 * Concurrency is min(16, CPUs-2) agents per workflow, so one workflow per member in parallel is faster than one big run.
 * Batch sizing that worked (plan_reading_batches.py defaults): core ≤110 pp and ≤5 works, supplement ≤220 pp and ≤8, a book
 *   (>150 pp) alone, abstract batches of 30; plan_reading_batches.py --out-dir excludes the plans of the other rounds
 *   (in flight or not) that it finds in the scratch folder, so no work is dispatched twice.
 * Cost baseline (worked example product/dfo-team/, 5 members, 795 cards): ~22 agents and ~5.8M tokens per member.
 * Talk batches (mode "talk", bid t01, t2-01, …; 2026-12): recordings where the member speaks (T### rows, caption
 *   transcripts with [[t M:SS]] markers from scripts/acquire_talks.py); ≤180 minutes and ≤4 talks a batch. Their
 *   readers get TALK_TEXT: speaker check, the talk dimensions, times instead of pages, bracketed caption corrections.
 */

const a = (typeof args === 'string' ? JSON.parse(args) : args) || {}
function need(keys) {
  const miss = keys.filter(k => a[k] === undefined || a[k] === null || a[k] === '')
  if (miss.length) throw new Error(`team-read: missing args: ${miss.join(', ')} (see the header comment)`)
}
need(['repo', 'team', 'scratch', 'date', 'members'])
if (!Array.isArray(a.members) || !a.members.length) throw new Error('team-read: args.members must be a non-empty array of team.json member objects')
if (!/^\d{4}-\d{2}-\d{2}$/.test(String(a.date))) throw new Error('team-read: args.date must be "YYYY-MM-DD"')
a.members.forEach((m, i) => { if (!m || !/^[a-z0-9][a-z0-9-]*$/.test(m.slug || '') || !m.name) throw new Error(`team-read: members[${i}] needs a kebab-case slug and a name`) })
if (!/^(?:[A-Za-z]:[\\/]|\/)/.test(String(a.repo)) || !/^(?:[A-Za-z]:[\\/]|\/)/.test(String(a.scratch))) throw new Error('team-read: args.repo and args.scratch must be absolute paths')
if (String(a.team).startsWith('/')) throw new Error('team-read: args.team must be relative to args.repo, e.g. "product/<team>"')
// args keys this workflow reads (all snake_case); anything else is logged. Old camelCase names still work as aliases.
const KNOWN_ARGS = ['repo', 'team', 'scratch', 'date', 'members', 'request', 'round', 'batch_files', 'batches', 'only', 'overwrite', 'retry', 'search_budget']
const RENAMED = { batchFiles: 'batch_files' } // old camelCase name -> current name
const ALIAS_OF = Object.fromEntries(Object.entries(RENAMED).map(([o, k]) => [k, o]))
function arg(key) { return a[key] !== undefined ? a[key] : ALIAS_OF[key] ? a[ALIAS_OF[key]] : undefined }
for (const [old, key] of Object.entries(RENAMED)) {
  if (a[old] === undefined) continue
  log(a[key] === undefined
    ? `team-read.js: args.${old} is the old name of args.${key}; using it (rename it to ${key})`
    : `team-read.js: args.${old} ignored because args.${key} is also given (${old} is only an alias)`)
}
const unknownArgs = Object.keys(a).filter(k => !KNOWN_ARGS.includes(k) && !(k in RENAMED))
if (unknownArgs.length) log(`team-read.js ignores args key(s) it does not know (misspelt?): ${unknownArgs.join(', ')}; it reads ${KNOWN_ARGS.join(', ')}`)
// args.request (optional): the user's request in their own words. Workflow agents see only their prompt and the
// user's latest message in the launching session; when that message is a side question they may decline the step,
// so A() opens every prompt with the request.
const REQUEST = typeof a.request === 'string' ? a.request.replace(/\s+/g, ' ').trim() : ''
if (a.request !== undefined && a.request !== null && typeof a.request !== 'string') log(`team-read.js: args.request must be a string (the user's request in their own words), got ${Array.isArray(a.request) ? 'array' : typeof a.request}; ignored`)
const WHY = REQUEST ? `Why this agent runs: in the session that launched this workflow the user asked: "${REQUEST}". This agent is one step of that work (research-team kit, team-read.js, stage T3.5). Do the step below.\n\n` : ''

const REPO = String(a.repo).replace(/\\/g, '/').replace(/\/+$/, '') // forward slashes: these paths go into Bash commands (P14)
const TEAM_REL = String(a.team).replace(/^\.\//, '').replace(/\/+$/, '')
const TEAM = `${REPO}/${TEAM_REL}`
const SCR = String(a.scratch).replace(/\\/g, '/').replace(/\/+$/, '') // forward slashes: these paths go into Bash commands (P14)
const DATE = a.date
const ROUND = Number(a.round || 1)
const RETRY = a.retry !== false
const OVERWRITE = a.overwrite === true
const MEMBERS = a.members
const RUN_SLUGS = MEMBERS.map(m => m.slug)
// per-member maps: keys must be member slugs of this run; a misspelt key in "only" would run (and, with overwrite, redo)
// every batch of the member it was meant for, so that stops the run
for (const [key, strict] of [['only', true], ['batches', false], ['batch_files', false], ['batchFiles', false]]) {
  const v = a[key]
  if (v === undefined || v === null) continue
  if (typeof v !== 'object' || Array.isArray(v)) throw new Error(`team-read: args.${key} must be an object keyed by member slug, e.g. {"${RUN_SLUGS[0]}": ...}`)
  const unknown = Object.keys(v).filter(k => !RUN_SLUGS.includes(k))
  if (!unknown.length) continue
  const uncovered = RUN_SLUGS.filter(k => !(k in v))
  if (strict && uncovered.length) throw new Error(`team-read: args.${key} names ${unknown.join(', ')}, not a member of this run (${RUN_SLUGS.join(', ')}); ${uncovered.join(', ')} would then read every batch${OVERWRITE ? ' and overwrite its cards' : ''}. Fix the slug.`)
  log(`team-read.js: args.${key} has entries for member(s) not in this run, ignored: ${unknown.join(', ')}`)
}
const BUDGET = Number.isInteger(a.search_budget) && a.search_budget >= 0 ? a.search_budget : 8 * MEMBERS.length
const SHARE = Math.floor(BUDGET / MEMBERS.length)
const SUFFIX = /^(jr|sr|ii|iii|iv)\.?$/i
// family name for author checks and queries: team.json "family_name", else the last word of "name" ("surname" is the
// lens label and may read "N. Higham" when two members share a family name)
function fam(m) { if (m.family_name) return m.family_name; const w = String(m.name).trim().split(/\s+/).filter(x => !SUFFIX.test(x)); return w.length ? w[w.length - 1] : m.name }
function authorCheck(m) { return `${m.name} (family name ${fam(m)})` }

function A(prompt, opts) {
  if (!opts || !opts.phase || !opts.label) throw new Error('A() needs opts.phase and opts.label')
  return agent(`${WHY}${prompt}`, opts)
}
function list(x) { return Array.isArray(x) && x.length ? x.join('; ') : '' }
function searchLine(n) { return n > 0 ? `at most ${n} WebSearch call(s) for this whole batch` : 'no WebSearch calls for this batch (its share of args.search_budget is 0)' }
function skillDir(m) { return `${TEAM}/${m.slug}` }
function cardsDir(m) { return `${skillDir(m)}/references/research/cards` }
function batchFile(m) { const bf = arg('batch_files'); return (bf && bf[m.slug]) || `${SCR}/batches-${m.slug}-r${ROUND}.json` }

function teamCtx(m) {
  return `Team: ${TEAM}/. Read ${TEAM}/team.json first: "field" is the research field, "language" the language of the member skills, "roundtable" the roundtable folder, "chase_hints" field-wide open repositories, and "members" the researchers (hint, student_mode, chase_hints). The team was built with the nuwa kit in ${REPO} (rules and templates in ${REPO}/references/, tools in ${REPO}/scripts/). Today is ${DATE}.
Member: ${m.name} (slug ${m.slug}${m.hint ? `; ${m.hint}` : ''}). Skill folder: ${skillDir(m)}/. Where this prompt and the member's entry in team.json differ, team.json wins.
If team.json has "card_dimensions" (e.g. {"D3": "...", "D4": "...", "D5": "..."}), those are what the listed dimensions mean in this field: use them in every card; the digest field names stay the same.`
}

const RULES = `House rules (non-negotiable):
- Evidence: every claim carries a page ("p. 7") or section ("§3.2") reference taken from the [[page N]] markers of the extracted text ("abstract" for an abstract; for a talk, a time "12:34" from the [[t M:SS]] markers of its transcript). Quotes are copied verbatim, character for character (line breaks collapsed to single spaces), so a script can find them; never put a paraphrase inside quotation marks. If you did not read something, write "not read"; never guess.
- Sources: only public, legitimate material (open access, author-hosted copies, institutional repositories, free proceedings). Never Sci-Hub, LibGen, any paywall circumvention, or scraping behind a login.
- Privacy: never open, read or quote anything under a references/sources/private/ folder. Never put the user's e-mail address (or any personal address) into a request to an outside service; Crossref needs none, and where a service insists on one (Unpaywall) use nuwa-skill@users.noreply.github.com, the address scripts/acquire_fulltexts.py uses.
- Scope: edit only the files this step names as its outputs; scratch files go under ${SCR}/. Do not git commit, push, stash, reset or checkout (the operator commits after the stage). Stop a process by its exact PID, never with pkill -f <pattern> (that can kill your own shell).`

function cardRules(m) {
  return `Card rules (non-negotiable):
- Follow ${REPO}/references/paper-reading-card.md: dimensions D1–D8, material roles, the card-file layout and digest fields of its section 四, and the quote rules. That file is written in Chinese; its rules apply as written.
- Every claim in a card carries a page or section reference from the [[page N]] markers (a talk: a time from the [[t M:SS]] markers).
- Quotes: at most 2 per card, copied EXACTLY from the text file (or from abstracts.json for an abstract) so that scripts/verify_card_quotes.py finds them; give the page (a talk: the time "t" instead).
- Link each card to the skill: "Method N" of ${m.slug}/SKILL.md (evidence ✅ / variant ⚠ / contradiction ✗) or "new-pattern candidate: <short name>". In the digest, method_links[].method is always written "Method N" (N = the number in the SKILL.md heading, whatever language the skill is written in) so that scripts can count it.
- A "transferable technique" is something a PhD student in this field could copy into their own work tomorrow (a proof device, an algorithm- or study-design move, an experiment or evaluation protocol, a writing move). Leave the line out rather than write a platitude.
- The D1–D8 dimensions were written for mathematical and computational research; team.json "card_dimensions", when present, redefines them for this field. Where a dimension is still meaningless for a work (for example no proofs), write "n/a" instead of forcing it.
- Card language: write the cards in the language of the texts you read (English texts → English cards) so that notes and verbatim quotes sit side by side; the skill itself follows team.json "language".`
}

const DIGEST_SHAPE = `{"id","year","title","read_level":"full|partial|abstract|metadata|unreadable","contribution":"one sentence","problem_entry":"how the problem was entered (D1, one line)","key_idea":"(D2, one line)","assumptions":"(D3, one line)","proof_devices":["named devices with pages"],"experiments":"(D5, one line or 'none')","positioning":"(D6, one line)","writing":"(D7, one line)","limits_future":"(D8, one line)","method_links":[{"method":"Method 3","relation":"evidence|variant|contradiction","note":"...","pages":"pp. 4-6"}],"new_pattern_candidates":[{"pattern":"short name","evidence":"...","pages":"..."}],"transferable":["..."],"coauthors":"...","quotes":[{"text":"verbatim","page":7}]}` + ' (a talk: quotes [{"text":"verbatim","t":"12:34"}] and method_links[].pages holds times such as "12:34-15:10")'

// Talk batches (mode "talk"): how to read a recording's caption transcript. team-increment.js carries the same text.
const TALK_TEXT = name => `- This is a TALK batch: recordings where ${name} speaks (talks, lectures, panels, podcasts, recorded interviews). Each text file is a caption transcript: "# " header lines (title, URL, channel, upload date, the kind of captions, duration, a caveat), then paragraphs that each start with a [[t M:SS]] marker, the time that paragraph starts in the recording. Read the WHOLE transcript, the question-and-answer part included.
- Speaker check first: from the header, the host's introduction, the self-introduction and what is said, confirm that ${name} is speaking. Captions rarely name speakers: in a panel or an interview attribute a turn to ${name} only where the context makes it clear, and write "speaker unclear" otherwise. If ${name} does not speak, mark the card "unreadable" and add "WRONG-TEXT <id>: <who speaks>" to problems.
- A talk is the researcher's own voice: it shows what they STATE (aims, reasons, judgements, stories, advice); their papers show what they practise. Write the card for what the talk adds beyond the papers, with the dimensions read this way (team.json "card_dimensions" still wins where it is set): D1 why this problem, as they tell it (motivation, origin story, who or what prompted it); D2 the idea as they explain it to this audience (what they emphasise, the intuition or picture they use); D3 assumptions and limits they admit aloud (where the method fails, what they would not claim); D4 explanation devices (analogies, examples, pictures, proof sketches; digest field proof_devices); D5 results and anecdotes cited in the talk, including failed attempts and numbers they mention (digest field experiments); D6 how they position themselves: views of other methods, communities and people, attributed exactly; D7 how they talk: the structure of the talk, recurring phrases, how they handle questions; D8 open problems, predictions, advice to students or the field, and what they say changed their mind. Answers in the Q&A often show the reasoning better than the prepared part: give them their own line.
- Locations are times, never pages: every claim carries the time of the nearest [[t M:SS]] marker before it ("12:34", or a range "12:34–15:10"). In the card heading give the event and the URL: "### <ID> · <title> (<event> <year>, <URL>)".
- Captions: the header's "Captions" line says whether the track was uploaded (made by a person) or is automatic speech recognition. Automatic captions mishear names and technical terms (e.g. "shantanu day" for Santanu Dey, "complexification" for convexification). Copy quotes exactly as the transcript has them; correct a misheard word only inside square brackets ("the [L-BFGS] update"): verify_card_quotes.py skips bracketed text and checks that each quote sits near its time "t". Prefer quotes whose words are clearly right; never present a garbled sentence as their words.
- Read level: full = the whole transcript; partial = part of it (say which minutes); unreadable = the wrong speaker, or a transcript too garbled to use (add "RECAPTION <id>" to problems: a better caption track or a supplied transcript is needed).
- Method links as for papers, with the relation judged on what is SAID: a talk that states a method the skill has supports its Stated evidence; a talk that contradicts what the papers show is a contradiction to report, not to resolve.`

function specLine(b, bf) {
  return `Your work list (ids, years, titles, venues, roles, pages, DOIs/arXiv ids, authors, notes and the path of each extracted text file) is batch "${b.bid}" in ${bf}. Print it with:
  python3 -c "import json;b=[x for x in json.load(open('${bf}'))['batches'] if x['bid']=='${b.bid}'][0];[print(p) for p in b['papers']]"
Relative "txt" paths in that file are relative to ${REPO}.`
}

function leads(m) {
  const mh = list(m.chase_hints)
  return `Leads, in this order: this member's chase_hints${mh ? ` (${mh})` : ' (none given)'}; the team's "chase_hints" in team.json;${m.homepage ? ` the homepage ${m.homepage};` : ''} then the generic open sources: author and coauthor homepages, institutional repositories, department technical-report series, arXiv (arxiv.org/abs/<id>; export.arxiv.org answers 406 to cloud IPs), HAL, free proceedings, publisher open-access versions, Semantic Scholar / CORE open PDFs.`
}

function modeText(b, m) {
  if (b.mode === 'talk') return TALK_TEXT(m.name)
  if (b.mode === 'book') {
    return `- This is a book, monograph, thesis or long report (read at chapter level). Read the preface, the table of contents, the introduction of every chapter, and the chapters that carry the author's method (where the method is stated, analysed, applied and evaluated) and the concluding chapter. Write ONE long card with D1–D8 filled at chapter level, plus a "Chapter map" (one line per chapter: what it teaches, pages). Say which chapters you did not read.`
  }
  if (b.mode === 'supplement') {
    return `- supplement works: read the abstract, introduction and contributions paragraph, the method/algorithm statement, the assumptions and main result statements (with a look at how the key argument is made), the experiment or evaluation setup and the conclusion. Write a SHORT card: D1, D2, D3, D4 (brief), D5 (one line if there are experiments), D8.`
  }
  return `- core works: read the WHOLE work (appendices may be skimmed; say which). Write a FULL card: D1–D8 all filled.${b.mode !== 'core' ? ` (This batch has mode "${b.mode}"; read each item as its "role" and "note" say, and treat items without a note as core.)` : ''}`
}

function readPrompt(m, b, bf, retry) {
  const SK = skillDir(m), CARDS = cardsDir(m)
  return `${teamCtx(m)}

You are deep-reading research works by ${m.name} to deepen the research-craft skill at ${SK}/ (the user asked to read all of ${m.name}'s works on the publication list and distil them into the skill).

Before reading, read:
1. ${REPO}/references/paper-reading-card.md (card format).
2. ${SK}/SKILL.md, at least the core research methods, research heuristics and research taste sections (in a Chinese skill: 核心研究方法, 研究启发式, 研究品味), so that you can link cards to Method N.

Batch ${b.bid} (mode ${b.mode}).
${specLine(b, bf)}

How to read (the text files have [[page N]] markers, a talk transcript [[t M:SS]] markers; page through long files with the Read tool's offset/limit and locate sections with grep -n; everything you need is in the files, so use no WebSearch in this batch):
${modeText(b, m)}
- If a work entry carries a non-empty "note", follow it: it says what the item is, whose voice it is and how to read it. A published review is the reviewer's voice, never the authors'; a table of contents is "title only" (never invent chapter content).
- Before reading a text, check its first page: the title AND ${authorCheck(m)} among the authors (report series and title matching can yield other people's work; for a talk, the speaker check above). If it is not the work named, mark it "unreadable" and add "WRONG-TEXT <id>: <what the file really is>" to problems.
- If a text is garbled (mostly non-words, e.g. a broken font layer) or nearly empty (a scan without a text layer), mark it "unreadable" and add "REOCR <id>" to problems.

Output files (mkdir -p ${CARDS} first):
A) ${CARDS}/${b.bid}.md. Start with the three-line batch header from the card spec ("Batch intent / Focus dimensions / Material roles"; state the intent yourself after looking at the titles) and one line on how file pages map to printed pages. Then one card per work, heading "### <ID> · <title> (<venue> <year>, <DOI or arXiv>)" with the work's id from the list (e.g. "### S012 · ..."), and right under it the read level (full / partial / unreadable, with the parts read). After the dimensions add "**Method links**:", "**Transferable techniques**:" (bullets) and "**Quotes**:" (≤2 verbatim, with page).
B) ${CARDS}/${b.bid}.digest.json: a JSON array, one object per work, in this shape:
${DIGEST_SHAPE}
Every work of the batch gets a card and a digest object, including unreadable ones.

${cardRules(m)}

${RULES}
Edit no file other than the two output files.${retry ? '\nA previous attempt at this batch died or wrote no cards; files it left may exist. Overwrite them.' : ''}

Return the structured status (bid "${b.bid}").`
}

function absPrompt(m, b, bf, retry) {
  const SK = skillDir(m), CARDS = cardsDir(m), PAP = `${SK}/references/sources/papers`
  return `${teamCtx(m)}

You are cataloguing works of ${m.name} that have no open full text on disk (or are non-research items) for the research-craft skill at ${SK}/. The user asked to read all of ${m.name}'s works; for these only metadata and, where available, abstracts can be read.

Read first: ${REPO}/references/paper-reading-card.md (card format) and the core research methods section of ${SK}/SKILL.md.
Abstracts: ${PAP}/abstracts.json (keyed by work id). Metadata: ${SK}/references/sources/publications/works.json.

Batch ${b.bid} (mode abstract).
${specLine(b, bf)}

If the WebFetch or WebSearch tools are not loaded, load them with ToolSearch "select:WebFetch,WebSearch".
For a work with no abstract in abstracts.json, try (curl first; the WebSearch tool has a small per-session budget shared by every agent, so use it only when the curl leads are exhausted: ${searchLine(b.search)}, and at most 2 per work):
- Crossref: curl -s "https://api.crossref.org/works/<doi>" (the "abstract" field) — never add an e-mail or mailto parameter;
- the arXiv abstract page https://arxiv.org/abs/<id>; DataCite for arXiv DOIs (10.48550/arXiv.<id>); the Semantic Scholar graph API (https://api.semanticscholar.org/graph/v1/paper/DOI:<doi>?fields=abstract,openAccessPdf); the publisher landing page.
${leads(m)}
Forbidden: Sci-Hub, LibGen, paywall circumvention, scraping behind a login.
- An abstract you found: record it verbatim in ${PAP}/abstracts-chase-${b.bid}.json (a JSON object keyed by work id, plus "<id>__src" holding the source URL; json.dump(..., ensure_ascii=False, indent=1)). Keys are only the work ids of your batch list, exactly as written there (never a DOI, a title or an invented id): scripts/merge_chase.py keeps back a whole file that holds an id missing from works.json / INDEX.md. The Gate merges it into abstracts.json with merge_chase.py, so your abstract quotes will verify afterwards.
- An OPEN PDF that is clearly the work (first page shows the title and ${authorCheck(m)} among the authors): download it with curl -sL -A "Mozilla/5.0" --max-time 90 to ${PAP}/<slug>.pdf, where <slug> is exactly what acquire_fulltexts.py computes from the works.json row (otherwise the next acquisition run will not see the file): python3 -c "import sys,json;sys.path.insert(0,'${REPO}/scripts');import acquire_fulltexts as q;w=[x for x in json.load(open('${SK}/references/sources/publications/works.json'))['works'] if x['id']=='<id>'][0];print(q.slug(w))". Check it starts with %PDF (head -c4) and add "NEW-PDF <id> <url>" to problems. Do not read it here; the next round will.

Write ${CARDS}/${b.bid}.md: a header line "Abstract-level cards — full text not available; claims rest on the abstract/metadata only", then for each work a compact card "### <id> · <title> (<venue> <year>, <DOI/arXiv>)" with **Read**: abstract | metadata-only, D1 (problem/entry), D2 (key idea), D8 (contribution), each one or two lines citing "abstract" as the location, and **Method links** only where the abstract clearly supports them. For a metadata-only work write one line on what can be inferred from title, venue and coauthors, labelled "inferred from title".
Also write ${CARDS}/${b.bid}.digest.json with the same object shape as full cards:
${DIGEST_SHAPE}
(read_level "abstract" or "metadata"; "" or [] for fields you cannot fill; quotes may be verbatim abstract sentences with "page": "abstract").

${cardRules(m)}

${RULES}
Edit no file other than the card files, abstracts-chase-${b.bid}.json and any open PDF you downloaded.${retry ? '\nA previous attempt at this batch died or wrote no cards; files it left may exist. Overwrite the card files.' : ''}

Return the structured status (bid "${b.bid}"; count works with an abstract as partial_read and metadata-only works as unreadable; searches_used = your WebSearch calls).`
}

function planPrompt(m, bf, given) {
  const which = given
    ? `The operator gave the batch list to run (args.batches): ${given.map(b => `${b.bid} (${b.mode})`).join(', ') || '(empty)'}. Report exactly these batches, in this order, with the bid and mode given here and the number of works and total pages from the batch file; add "NOT-IN-FILE <bid>" to problems for a bid the batch file does not have. Everything below concerns these batches only.`
    : 'With python, for each batch report bid, mode, number of works and total pages.'
  return `${teamCtx(m)}

Your job (PLAN, read-only): list the reading batches of ${m.name} in the batch file ${bf} (JSON written by scripts/plan_reading_batches.py: {"summary", "batches": [{"bid", "mode", "papers": [...]}]}) and take the on-disk inventory of their cards.
${which}
Inventory (with python): put in already_carded the bids for which BOTH ${cardsDir(m)}/<bid>.md and <bid>.digest.json exist, and in cards_no_digest the bids for which <bid>.md exists but <bid>.digest.json does not (a reader stopped between the two files; those cards must not be overwritten).
Also check, for every non-abstract batch, that each work's "txt" file exists (relative paths are relative to ${REPO}); add "MISSING-TXT <bid> <id>" to problems for each one missing (PDFs and txt/ are git-ignored, so a fresh checkout lacks them until scripts/acquire_fulltexts.py is rerun).
If the file does not exist or is not valid JSON, return file_exists false and say why in problems. Do not edit any file.`
}

function gatePrompt(m, rd) {
  const SK = skillDir(m), CARDS = cardsDir(m)
  const reports = rd.todo.map((b, i) => {
    const r = rd.reports[i]
    return r ? { bid: b.bid, mode: b.mode, cards_written: r.cards_written, unreadable: r.unreadable, problems: r.problems } : { bid: b.bid, mode: b.mode, agent: 'died' }
  })
  return `${teamCtx(m)}

Your job (GATE for the reading round just finished). Batch file: ${rd.bf}. Batches run now: ${rd.todo.map(b => b.bid).join(', ')}.
Readers' reports: ${JSON.stringify(reports)}
1. Completeness: for every batch above, ${CARDS}/<bid>.md and <bid>.digest.json exist; the digest parses as a JSON array; its ids equal the batch's work ids (compare with the batch file in python); every object has the digest fields of ${REPO}/references/paper-reading-card.md section 四 and a read_level in full|partial|abstract|metadata|unreadable; every id has a "### <ID> ·" heading in the .md. Repair small format problems yourself (a missing field → "" or [], a heading typo). Do NOT write missing cards: list those batch ids in batches_incomplete and the missing or extra work ids in id_mismatches.
2. Chase output: if any ${SK}/references/sources/papers/abstracts-chase-*.json exists or a reader reported NEW-PDF, run python3 ${REPO}/scripts/merge_chase.py ${SK}. It merges the abstracts into abstracts.json / abstract-sources.json (never overwriting an existing abstract; cleanly merged chunk files are deleted), then reruns acquire_fulltexts.py, which indexes the PDFs the readers saved and lists the ids that now have a full text: put those in new_texts (they are read in the next round, not here). If the acquisition step fails (e.g. no network), rerun with --no-acquire and say so in problems. If it only reports rate-limited works (acquire_fulltexts.py exit 3, "ratelimited" lines and a "retry:" command), do not rerun anything: copy the retry command into problems (the operator runs it later, never in parallel with another download).
3. Quotes: python3 ${REPO}/scripts/verify_card_quotes.py ${SK}. For every NOT FOUND quote, open the text at the cited page (a talk: at the cited time) and either replace the quote by the exact text or remove the quotation marks and keep it as a paraphrase with the page, in BOTH the .md card and the .digest.json. A talk quote can also fail on its time (lines "[TIME …]"): "is off" means the words are right but "t" is not: open the transcript where the checker says the words are, and set "t" to the [[t M:SS]] marker before them (when the words occur more than once, the occurrence the card means); "missing" means no "t" was given: add it the same way; "no [[t M:SS]] markers" means the transcript must be rebuilt with scripts/acquire_talks.py (say so in problems). Rerun until the script exits 0, with no NOT FOUND and no TIME problem (quotes_not_found counts both and must be 0; if one cannot be fixed, say why in problems).
4. python3 ${REPO}/scripts/mark_read_from_cards.py ${SK} (fills INDEX.md's Read column from read_level).
5. python3 ${REPO}/scripts/team_status.py ${TEAM} --no-quality; copy this member's row into status_row.
6. From the readers' problems, collect REOCR ids into reocr, WRONG-TEXT items into wrong_text and NEW-PDF items into new_pdfs (id + url). Keep RECAPTION items (a talk transcript too garbled to read) in problems as they are: the operator fetches a better track with scripts/acquire_talks.py --recheck --only <id> or supplies a transcript with --file.

${RULES}
Edit only: this round's card files (and quote fixes in earlier cards if the checker flags them), abstracts.json / abstract-sources.json via the merge, and INDEX.md via mark_read_from_cards.py.`
}

const STATUS = {
  type: 'object',
  properties: {
    bid: { type: 'string' },
    cards_written: { type: 'number' },
    full_read: { type: 'array', items: { type: 'string' } },
    partial_read: { type: 'array', items: { type: 'string' } },
    unreadable: { type: 'array', items: { type: 'string' } },
    new_pattern_candidates: { type: 'array', items: { type: 'string' } },
    problems: { type: 'array', items: { type: 'string' } },
    searches_used: { type: 'number' },
  },
  required: ['bid', 'cards_written', 'full_read', 'partial_read', 'unreadable', 'new_pattern_candidates', 'problems'],
}
const PLAN = {
  type: 'object',
  properties: {
    file_exists: { type: 'boolean' },
    batches: { type: 'array', items: { type: 'object', properties: { bid: { type: 'string' }, mode: { type: 'string' }, papers: { type: 'number' }, pages: { type: 'number' } }, required: ['bid', 'mode', 'papers'] } },
    already_carded: { type: 'array', items: { type: 'string' } },
    cards_no_digest: { type: 'array', items: { type: 'string' } },
    problems: { type: 'array', items: { type: 'string' } },
  },
  required: ['file_exists', 'batches', 'already_carded', 'cards_no_digest', 'problems'],
}
const GATE = {
  type: 'object',
  properties: {
    batches_incomplete: { type: 'array', items: { type: 'string' } },
    id_mismatches: { type: 'array', items: { type: 'string' } },
    merged_chase: { type: 'boolean' },
    new_texts: { type: 'array', items: { type: 'string' } },
    quotes_total: { type: 'number' },
    quotes_fixed: { type: 'number' },
    quotes_not_found: { type: 'number' },
    reocr: { type: 'array', items: { type: 'string' } },
    wrong_text: { type: 'array', items: { type: 'string' } },
    new_pdfs: { type: 'array', items: { type: 'string' } },
    status_row: { type: 'string' },
    problems: { type: 'array', items: { type: 'string' } },
  },
  required: ['batches_incomplete', 'id_mismatches', 'merged_chase', 'new_texts', 'quotes_total', 'quotes_fixed', 'quotes_not_found', 'reocr', 'wrong_text', 'new_pdfs', 'status_row', 'problems'],
}

async function planStage(m) {
  const bf = batchFile(m)
  // args.batches replaces the batch list, not the inventory: the Plan agent still checks these bids on disk
  // (cards and digest, cards without digest, missing texts), so a resume never re-reads or overwrites finished cards
  const raw = a.batches && Array.isArray(a.batches[m.slug]) ? a.batches[m.slug] : null
  const given = raw && raw.filter(b => b && typeof b === 'object' && typeof b.bid === 'string' && b.bid && typeof b.mode === 'string')
  const badGiven = raw ? raw.length - given.length : 0
  if (badGiven) log(`${m.slug}: args.batches has ${badGiven} entr${badGiven === 1 ? 'y' : 'ies'} without a string bid and mode, ignored`)
  if (given) log(`${m.slug}: args.batches gives ${given.length} batch(es) (${given.map(b => b.bid).join(', ') || 'none'}); the Plan agent takes their on-disk inventory`)
  const p = await A(planPrompt(m, bf, given), { label: `plan:${m.slug}`, phase: 'Plan', schema: PLAN, effort: 'low' })
  if (!p) { log(`${m.slug}: plan agent returned nothing; member skipped`); return { bf, skipped: 'plan agent failed' } }
  if (!p.file_exists) { log(`${m.slug}: batch file ${bf} missing or invalid (${list(p.problems) || 'no reason given'}); member skipped`); return { bf, skipped: 'no batch file', problems: p.problems } }
  const problems = p.problems || []
  if (problems.length) log(`${m.slug}: plan found ${problems.length} problem(s), e.g. ${problems.slice(0, 3).join('; ')} (full list in the result)`)
  const notInFile = given ? [...new Set(problems.filter(x => /^NOT-IN-FILE\s/.test(x)).map(x => x.split(/\s+/)[1]))].filter(bid => given.some(b => b.bid === bid)) : []
  if (notInFile.length) log(`${m.slug}: args.batches names batch(es) not in ${bf}: ${notInFile.join(', ')}; not run (their readers would find no work list)`)
  const batches = given ? given.filter(b => !notInFile.includes(b.bid)) : p.batches
  return { bf, batches, given: Boolean(given), bad_given: badGiven, not_in_file: notInFile, already_carded: p.already_carded || [], cards_no_digest: p.cards_no_digest || [], problems }
}

async function readStage(pl, m) {
  if (pl.skipped) return pl
  let todo = pl.batches
  const done = new Set(pl.already_carded), partial = new Set(pl.cards_no_digest)
  let notRun = []
  const only = a.only && a.only[m.slug]
  if (Array.isArray(only)) {
    const keep = new Set(only)
    const dropped = todo.filter(b => !keep.has(b.bid)).map(b => b.bid)
    const unknown = only.filter(id => !todo.some(b => b.bid === id))
    if (dropped.length) log(`${m.slug}: args.only, not running ${dropped.length} batch(es): ${dropped.join(', ')}`)
    if (unknown.length) log(`${m.slug}: args.only names batches not in ${pl.bf}: ${unknown.join(', ')}`)
    todo = todo.filter(b => keep.has(b.bid))
    notRun = dropped.filter(bid => !done.has(bid) && !partial.has(bid)) // left out and not finished on disk
  }
  // inventory first, then the text check: a finished batch whose txt/ is missing (fresh checkout) needs nothing
  let carded = []
  if (!OVERWRITE) {
    carded = todo.filter(b => done.has(b.bid)).map(b => b.bid)
    if (carded.length) log(`${m.slug}: ${carded.length} batch(es) already carded, skipped (overwrite: true redoes them): ${carded.join(', ')}`)
    todo = todo.filter(b => !done.has(b.bid))
    const noDigest = todo.filter(b => partial.has(b.bid)).map(b => b.bid)
    if (noDigest.length) log(`${m.slug}: ${noDigest.length} batch(es) with cards present, digest missing, not re-read (that would overwrite the cards): ${noDigest.join(', ')}`)
    todo = todo.filter(b => !partial.has(b.bid))
  }
  const noTxt = new Set(pl.problems.filter(p => /^MISSING-TXT\s/.test(p)).map(p => p.split(/\s+/)[1]))
  const blockedByTxt = todo.filter(b => noTxt.has(b.bid)).map(b => b.bid)
  if (blockedByTxt.length) {
    log(`${m.slug}: skipping ${blockedByTxt.length} batch(es) whose text files are missing (${blockedByTxt.join(', ')}); run python3 scripts/acquire_fulltexts.py ${TEAM_REL}/${m.slug} to restore txt/, then rerun with only: {"${m.slug}": ${JSON.stringify(blockedByTxt)}}`)
    todo = todo.filter(b => !noTxt.has(b.bid))
  }
  const ran = new Set(todo.map(b => b.bid))
  // cards without digest that this run does not re-read (all of them unless overwrite, plus any left out by only)
  const noDigestLeft = pl.batches.filter(b => partial.has(b.bid) && !done.has(b.bid) && !ran.has(b.bid)).map(b => b.bid)
  const inv = { already_carded_skipped: carded, cards_no_digest: noDigestLeft, not_run_only: notRun, missing_txt: blockedByTxt }
  if (!todo.length) { log(`${m.slug}: nothing to read`); return { ...pl, ...inv, todo: [], reports: [], failed: [] } }
  const byMode = {}
  todo.forEach(b => { byMode[b.mode] = (byMode[b.mode] || 0) + 1 })
  log(`${m.slug}: reading ${todo.length} batch(es) ${JSON.stringify(byMode)}`)
  const nAbs = byMode.abstract || 0
  todo = todo.map(b => b.mode === 'abstract' ? { ...b, search: Math.floor(SHARE / nAbs) } : b)
  if (nAbs) log(`${m.slug}: WebSearch allowance ${Math.floor(SHARE / nAbs)} per abstract batch (${SHARE} for this member; args.search_budget)`)

  const run = (b, retry) => A(b.mode === 'abstract' ? absPrompt(m, b, pl.bf, retry) : readPrompt(m, b, pl.bf, retry),
    { label: `read:${m.slug}:${b.bid}${retry ? ':retry' : ''}`, phase: 'Read', schema: STATUS })
  const reports = await parallel(todo.map(b => () => run(b, false)))
  const bad = () => todo.filter((b, i) => !reports[i] || !(reports[i].cards_written > 0))
  const failed1 = bad()
  if (failed1.length && RETRY) {
    log(`${m.slug}: retrying ${failed1.length} batch(es) once: ${failed1.map(b => b.bid).join(', ')}`)
    const again = await parallel(failed1.map(b => () => run(b, true)))
    failed1.forEach((b, j) => { if (again[j]) reports[todo.indexOf(b)] = again[j] })
  } else if (failed1.length) {
    log(`${m.slug}: ${failed1.length} batch(es) failed and args.retry is false: ${failed1.map(b => b.bid).join(', ')}`)
  }
  const failed = bad().map(b => b.bid)
  if (failed.length) log(`${m.slug}: still no cards for ${failed.join(', ')}; rerun with only: {"${m.slug}": ${JSON.stringify(failed)}}`)
  return { ...pl, ...inv, todo, reports, failed }
}

// A member's verdict. failures: something went wrong and must be fixed first (no batch file or Plan agent, a bid
// args.batches names that the file lacks, readers that wrote no cards, no Gate, incomplete cards, id mismatches, quotes
// not found). pending: nothing failed, but batches of this round are still to do (texts missing, cards without digest,
// batches left out by args.only). status: failed > pending > complete (batches read now, Gate passed) > already_complete.
function verdict(m, rd, g) {
  const M = `${TEAM_REL}/${m.slug}`
  const only = bids => `only: {"${m.slug}": ${JSON.stringify(bids)}}`
  const failures = [], pending = []
  if (rd.skipped === 'plan agent failed') failures.push(`its Plan agent returned nothing: rerun team-read for ${m.slug} (or resume this run with resumeFromRunId)`)
  else if (rd.skipped) failures.push(`batch file ${rd.bf} missing or invalid${rd.problems && rd.problems.length ? ` (${list(rd.problems)})` : ''}: plan the round first with python3 scripts/plan_reading_batches.py ${M} --out-dir ${SCR} --no-abstract (it prints the round N), then team-read with round: N (or give batch_files)`)
  if (rd.skipped) return { failures, pending, status: 'failed' }
  if (rd.bad_given) failures.push(`args.batches has ${rd.bad_given} entr${rd.bad_given === 1 ? 'y' : 'ies'} without a string bid and mode: fix args.batches`)
  if (rd.not_in_file.length) failures.push(`args.batches names batch(es) that ${rd.bf} does not have: ${rd.not_in_file.join(', ')}: fix args.batches (or round / batch_files)`)
  if (rd.failed.length) failures.push(`no cards for ${rd.failed.join(', ')} (reader died or wrote none${RETRY ? ', also on the retry' : '; args.retry is false'}): rerun team-read with ${only(rd.failed)}`)
  if (rd.todo.length && !g) {
    failures.push(`the Gate returned nothing, so the cards, ids and quotes of ${rd.todo.map(b => b.bid).join(', ')} are unchecked: resume this run with resumeFromRunId (the readers are cached, the Gate runs again), or by hand: python3 scripts/merge_chase.py ${M} if abstracts-chase files exist, python3 scripts/verify_card_quotes.py ${M} until all exact, python3 scripts/mark_read_from_cards.py ${M}`)
  } else if (g) {
    if (g.batches_incomplete.length) failures.push(`the Gate found incomplete cards in ${g.batches_incomplete.join(', ')}: re-read them with overwrite: true and ${only(g.batches_incomplete)}`)
    if (g.id_mismatches.length) failures.push(`work ids differ between the plan and the cards: ${list(g.id_mismatches)}: add the missing cards or remove the extra ones (or re-read those batches with overwrite: true and only), then python3 scripts/verify_card_quotes.py ${M}`)
    if (g.quotes_not_found > 0) failures.push(`${g.quotes_not_found} quote(s) NOT FOUND or with a TIME problem: fix them (the exact text, or a paraphrase without quotation marks; a talk quote's "t" from the [[t M:SS]] marker before its words) until python3 scripts/verify_card_quotes.py ${M} exits 0`)
  }
  if (rd.missing_txt.length) pending.push(`text files missing for ${rd.missing_txt.join(', ')}: python3 scripts/acquire_fulltexts.py ${M} restores txt/ (PDFs and txt/ are git-ignored), then rerun team-read with ${only(rd.missing_txt)}`)
  if (rd.cards_no_digest.length) pending.push(`cards present, digest missing: ${rd.cards_no_digest.join(', ')}: write each cards/<bid>.digest.json from its own <bid>.md (no re-reading; every id, title and quote must come from that card), then python3 scripts/verify_card_quotes.py ${M} and python3 scripts/mark_read_from_cards.py ${M}; or re-read them with overwrite: true and ${only(rd.cards_no_digest)} (that overwrites those cards)`)
  if (rd.not_run_only.length) pending.push(`left out by args.only and not finished on disk: ${rd.not_run_only.join(', ')}: rerun team-read with ${only(rd.not_run_only)}`)
  const status = failures.length ? 'failed' : pending.length ? 'pending' : rd.todo.length ? 'complete' : 'already_complete'
  return { failures, pending, status }
}

async function gateStage(rd, m) {
  if (rd.skipped) return { slug: m.slug, skipped: rd.skipped, problems: rd.problems || [], ...verdict(m, rd, null) }
  const done = rd.reports.filter(Boolean)
  const summary = {
    slug: m.slug,
    batch_file: rd.bf,
    batches_run: rd.todo.map(b => b.bid),
    batches_failed: rd.failed,
    batches_already_carded: rd.already_carded_skipped,
    batches_cards_no_digest: rd.cards_no_digest,
    batches_skipped_missing_txt: rd.missing_txt,
    batches_not_run_only: rd.not_run_only,
    batches_not_in_file: rd.not_in_file,
    cards_written: done.reduce((s, r) => s + (r.cards_written || 0), 0),
    unreadable: done.flatMap(r => r.unreadable),
    new_pattern_candidates: done.flatMap(r => r.new_pattern_candidates),
    reader_problems: done.flatMap(r => r.problems.map(p => `${r.bid}: ${p}`)),
    searches_used: done.reduce((s, r) => s + (r.searches_used || 0), 0),
    plan_problems: rd.problems || [],
  }
  let g = null
  if (rd.todo.length) {
    g = await A(gatePrompt(m, rd), { label: `gate:${m.slug}`, phase: 'Gate', schema: GATE })
    if (!g) log(`${m.slug}: gate agent returned nothing; run verify_card_quotes.py and mark_read_from_cards.py by hand`)
    else {
      log(`${m.slug}: ${summary.cards_written} cards; quotes ${g.quotes_total} (fixed ${g.quotes_fixed}, not found ${g.quotes_not_found}); incomplete batches ${g.batches_incomplete.length}; new PDFs ${g.new_pdfs.length}; re-OCR ${g.reocr.length}`)
      if (g.quotes_not_found > 0) log(`${m.slug}: ${g.quotes_not_found} quote(s) still NOT FOUND; synthesis must wait until verify_card_quotes.py is all exact`)
    }
  }
  const v = verdict(m, rd, g)
  log(`${m.slug}: status ${v.status}${v.failures.length ? `; ${v.failures.length} failure(s)` : ''}${v.pending.length ? `; ${v.pending.length} item(s) still to do` : ''}`)
  return { ...summary, gate: g, ...v }
}

const results = await pipeline(MEMBERS, planStage, readStage, gateStage)
const members = results.map((r, i) => r || { slug: MEMBERS[i].slug, error: 'a stage threw; this member was dropped (see the run transcript)', status: 'failed', failures: ['a stage threw (see the run transcript): rerun team-read for this member, or resume the run with resumeFromRunId'], pending: [] })
const ids = xs => [...new Set((xs || []).flatMap(x => String(x).match(/\b[A-Z]\d{3,}\b/g) || []))]
const has = s => members.some(r => r.status === s)
const runStatus = has('failed') ? 'failed' : has('pending') ? 'pending' : has('complete') ? 'complete' : 'already_complete'
const slugsWith = s => members.filter(r => r.status === s).map(r => r.slug).join(', ')
const canAdvance = runStatus === 'complete' || runStatus === 'already_complete'
const statusLine = {
  complete: 'All batches of this round have cards: every batch run now passed the Gate (cards complete, ids match the plan, quotes all exact).',
  already_complete: 'All batches of this round have cards: nothing was read in this run, every batch listed already had its cards and digest (overwrite: true redoes them).',
  pending: `Not finished: nothing failed, but batches of this round are still to do for ${slugsWith('pending')}. Do the "Still to do" items below, then rerun; plan no further round and do not synthesize until the status is complete.`,
  failed: `FAILED for ${slugsWith('failed')}: fix the "Fix first" items below before anything else; plan no further round and do not synthesize until the status is complete.`,
}[runStatus]
log(`team-read status: ${runStatus}`)
const searches = members.reduce((s, r) => s + (r.searches_used || 0), 0)
if (searches) log(`WebSearch calls reported by the readers: ${searches} (budget ${BUDGET})`)
const fixes = members.flatMap(r => [...(r.failures || []).map(f => `Fix first: ${r.slug}: ${f}`), ...(r.pending || []).map(p => `Still to do: ${r.slug}: ${p}`)])
const wrote = members.some(r => r.cards_written > 0 || r.gate)
const redo = []
for (const r of members.filter(x => x.gate)) {
  const M = `${TEAM_REL}/${r.slug}`
  const reocr = ids(r.gate.reocr), wrong = ids(r.gate.wrong_text)
  const again = [...reocr, ...wrong.filter(x => !/^T\d/.test(x))] // a talk in which the member does not speak is set to skip, not re-read
  if (reocr.length) redo.push(`${r.slug}: re-OCR the garbled texts: python3 scripts/acquire_fulltexts.py ${M} --reocr ${reocr.join(',')}`)
  if (wrong.length) redo.push(`${r.slug}: drop the wrong files (another work): python3 scripts/acquire_fulltexts.py ${M} --drop ${wrong.join(',')} (then look for the right copy with team-chase.js, or leave it to an abstract card)${wrong.some(x => /^T\d/.test(x)) ? `; a talk (T id) in which ${r.slug} does not speak is not their work: set its Role to skip in INDEX.md (or remove the row) instead of re-reading it` : ''}`)
  // the next round only once this member's round is complete
  if (r.status === 'complete' && (again.length || r.gate.new_texts.length || r.gate.new_pdfs.length)) {
    redo.push(`${r.slug}: plan the next round: python3 scripts/plan_reading_batches.py ${M} --out-dir ${SCR} --no-abstract${again.length ? ` --reread ${again.join(',')}` : ''} (it prints the round N), then team-read.js with round: N`)
  }
}
return {
  stage: 'T3.5 read',
  date: DATE,
  round: ROUND,
  status: runStatus,
  search_budget: BUDGET,
  searches_used: searches,
  members,
  next: [
    statusLine,
    ...fixes,
    ...(wrote ? [canAdvance
      ? `Commit each member's references/ (cards, INDEX.md, abstracts*.json): bash scripts/team_commit.sh ${TEAM_REL}/<slug> "cards(<slug>): round ${ROUND}" (PDFs and txt/ stay out of git).`
      : `Checkpoint (the round is not finished): commit the cards written so far: bash scripts/team_commit.sh ${TEAM_REL}/<slug> "cards(<slug>): round ${ROUND}, partial" (PDFs and txt/ stay out of git).`] : []),
    ...(redo.length ? redo : canAdvance && wrote ? ['No new open texts, re-OCR or wrong-text items reported.'] : []),
    ...(canAdvance ? [
      `Further rounds: python3 scripts/plan_reading_batches.py ${TEAM_REL} --out-dir ${SCR} --no-abstract plans every member's next round and prints its number; a member with no full-text batch left gets the final round (without --no-abstract).`,
      'When every member is fully carded and verify_card_quotes.py is all exact: team-synthesize.js.',
    ] : []),
  ],
}
