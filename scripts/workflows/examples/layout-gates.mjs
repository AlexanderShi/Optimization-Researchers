// Exercise T3.6 and T4's real result handling with synthetic fixer responses.
import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { mkdtempSync, readFileSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'

const here = fileURLToPath(new URL('.', import.meta.url))
const workflowDir = join(here, '..')
const scratch = mkdtempSync(join(tmpdir(), 'layout-fix-'))
const gate = name => ({ name, command: name, passed: true, detail: '' })
const core = { words: 10000, estimated_tokens: 17000, budget_words: 9500, verdict: 'OK', severity: 'ok' }
const full = { ...core, budget_words: 13001, verdict: 'FULL: allocate the core', severity: 'error' }
const component = 'references/component-example.md'
const profile = 'references/profile.md'
const split = (path, severity) => ({
  words: 9000,
  estimated_tokens: severity === 'error' ? 25001 : 20001,
  verdict: `SPLIT: run skill_layout.py split --file ${path}`,
  severity,
})
const status = (skill, parts = {}) => ({
  ...gate('status'),
  passed: [skill, ...Object.values(parts)].every(file => file.severity !== 'error'),
  detail: JSON.stringify({ 'SKILL.md': skill, ...parts }),
})
const cases = [
  { slug: 'missing-status', gates: [gate('layout_absent')], fails: ['status'], rounds: 2 },
  { slug: 'missing-check', gates: [status(core)], fails: ['layout'], rounds: 2 },
  { slug: 'full-without-layout', gates: [gate('layout_absent'), status(full)], fails: ['status'], note: /migrate --member 'product\/example-team\/full-without-layout'/ },
  { slug: 'full-with-layout', gates: [gate('layout'), status(full)], fails: ['status'], note: /Move records out verbatim/ },
  { slug: 'split-warning', gates: [gate('layout'), status(core, { [component]: split(component, 'warning') })], fails: [], note: /SPLIT \(warning\).*split --member .* --file 'references\/component-example.md'/ },
  { slug: 'split-error', gates: [gate('layout'), status(core, { [component]: split(component, 'error'), [profile]: split(profile, 'error') })], fails: ['status'], note: /SPLIT \(error\).*split --member .* --file 'references\/component-example.md'/ },
]

for (const workflow of ['synthesize', 'increment']) {
  const args = {
    repo: '$REPO', team: 'product/example-team', scratch,
    date: '2026-12-07', from: 'fix', members: cases.map(({ slug }) => ({ slug, name: slug })),
  }
  const argsPath = join(scratch, `${workflow}.args.json`)
  writeFileSync(argsPath, JSON.stringify(args))
  const base = ['quality_check', 'quotes', 'ledger', 'citations', 'links', 'answer_standard',
    ...(workflow === 'synthesize' ? ['templates', 'index'] : ['growth', 'loss'])].map(gate)
  const answers = Object.fromEntries(cases.map(({ slug, gates }) => [`^fix2?:${slug}$`, { gates: [...base, ...gates] }]))
  const answersPath = join(scratch, `${workflow}.answers.json`)
  writeFileSync(answersPath, JSON.stringify(answers))
  const out = join(scratch, workflow)
  execFileSync(process.execPath, [
    join(workflowDir, 'dry_run.mjs'), join(workflowDir, `team-${workflow}.js`),
    argsPath, '--answers', answersPath, '--out', out, '--quiet', '--strict', '--check-answers',
  ], { stdio: ['ignore', 'pipe', 'inherit'] })
  const { members, next } = JSON.parse(readFileSync(join(out, 'return.json'), 'utf8'))
  const commit = next.find(line => line.startsWith('Commit '))
  assert.ok(commit, `${workflow} must deliver the member with a SPLIT warning`)
  for (const { slug, fails, rounds = 1, note } of cases) {
    const member = members.find(m => m.slug === slug)
    assert.deepEqual(member.gates_failing, fails, slug)
    assert.equal(member.fix_rounds, rounds, slug)
    assert.equal(commit.includes(slug), fails.length === 0, slug)
    if (note) assert.ok(next.some(line => line.includes(slug) && note.test(line)), slug)
    if (slug === 'split-error') assert.ok(next.some(line => line.includes(profile) && line.includes('Needs a person')))
  }
  console.log(`team-${workflow}: ${cases.map(c => c.slug).join(', ')} passed`)
}
