import assert from 'node:assert/strict'
import { dirname, join } from 'node:path'
import { test } from 'node:test'
import {
  cpLen,
  DSH_PRUNER_THRESHOLD_CP,
  effectiveChunkBudget,
  expandModelSkill,
  renderDshSkillContent,
  splitSkillBody,
} from '../src/chunks.js'
import { canonical, plugin, reassembleChunks, simulatePruner } from './helpers.mjs'

test('PBI-112: chunker handles >=17.5KB 45+ method tables, SGEP attribution co-location, code fences, astral surrogates, and budget guards', () => {
  // 1. Simulate Sprint 30+31+future growth: >=17.5 KB ideo-kernel with a >10,200-cp single ## Method Catalog table
  const liveIdeoPath = join(plugin, 'skills', 'ideo-kernel', 'SKILL.md')
  const liveIdeo = canonical(liveIdeoPath)
  const extraRows = Array.from({ length: 24 }, (_, idx) => (
    `| Synthetic Method ${idx + 1} | Ideate, Prototype | How | \`methods/synthetic-${idx + 1}.md\` | Use when stress-testing large single-section GFM tables across chunk boundaries without dropping rows or orphaning headers (${idx + 1}). |`
  )).join('\n')
  const grownBody = liveIdeo.content.replace(
    /(\| Feedback Capture Matrix \|[^\r\n]+)/,
    `$1\n${extraRows}`,
  )
  assert.ok(Buffer.byteLength(grownBody, 'utf8') >= 17500, 'grown ideo-kernel fixture must be >= 17.5 KB')
  const grownParts = expandModelSkill({
    name: 'ideo-kernel',
    description: liveIdeo.description,
    path: liveIdeoPath,
    resourceBase: { kind: 'directory', path: dirname(liveIdeoPath) },
    source: 'runtime',
    content: grownBody,
  })
  assert.ok(grownParts.length >= 3, 'grown >=17.5 KB ideo-kernel must split into >= 3 chunks')
  for (const part of grownParts) {
    const rendered = renderDshSkillContent(part)
    assert.ok(cpLen(rendered) < DSH_PRUNER_THRESHOLD_CP)
    assert.equal(simulatePruner(rendered), null)
    // No 0-row orphan table header at the tail of any chunk
    assert.doesNotMatch(part.content, /\| --- \| --- \| --- \| --- \| --- \|\s*(\n\n---\n> \[Continued|$)/)
  }
  const contTableParts = grownParts.filter(p => p.content.includes('## Method Catalog (continued)'))
  assert.ok(contTableParts.length >= 1, 'oversized ## Method Catalog must split cleanly with repeated heading and table header')
  for (const p of contTableParts) {
    assert.match(p.content, /## Method Catalog \(continued\)\n\n\| Method \| Modes \| Sprint Stage \| Document \| Trigger \|\n\| --- \| --- \| --- \| --- \| --- \|\n\| /)
  }
  assert.equal(
    reassembleChunks(grownParts),
    grownBody.replace(/\r\n?/g, '\n').trim().replace(/\n{3,}/g, '\n\n'),
  )

  // 2. SGEP CC BY-SA 4.0 attribution blockquote co-location right before ## Sprint Backlog
  const liveSprint = canonical(join(plugin, 'skills', 'sprint-kernel', 'SKILL.md')).content
  const paddedSprint = liveSprint.replace(
    '## The Scrum Events in the Expansion Pack\n',
    `## The Scrum Events in the Expansion Pack\n\n${'Padding paragraph to push section boundary right onto SGEP attribution. '.repeat(35)}\n`,
  )
  const sprintChunks = splitSkillBody(paddedSprint, 7200)
  const sbChunk = sprintChunks.find(c => c.includes('## Sprint Backlog'))
  assert.ok(sbChunk, 'must locate ## Sprint Backlog chunk')
  assert.match(sbChunk, /> Source: Scrum Guide Expanded v2026\.1/)
  assert.match(sbChunk, /> License: CC BY-SA 4\.0/)
  for (const other of sprintChunks.filter(c => c !== sbChunk)) {
    assert.doesNotMatch(other, /> Source: Scrum Guide Expanded v2026\.1/)
  }

  // 3. Fenced code blocks with fake '## ' / '|', CRLF invariance, and astral emoji surrogate-pair safety
  const adversarial = [
    '# Header',
    '````markdown',
    '## Fake H2 inside 4-backtick fence',
    '```js',
    '| Fake | Table |',
    '| --- | --- |',
    '```',
    '````',
    '## Real Section',
    `${'🚀🧪'.repeat(2100)}`,
  ].join('\r\n')
  const advCrlf = splitSkillBody(adversarial, 2500)
  const advLf = splitSkillBody(adversarial.replaceAll('\r\n', '\n'), 2500)
  assert.deepEqual(advCrlf, advLf, 'CRLF and LF inputs must produce identical chunks')
  for (const c of advCrlf) {
    assert.ok(cpLen(c) <= 2500)
    assert.equal(c.isWellFormed(), true, 'astral surrogate pairs must never be split')
  }
  assert.ok(!advCrlf.some(c => c.includes('## Fake H2 inside 4-backtick fence (continued)')))

  // 4. Clamped-budget long skill name (>=38 chars, >=3 chunks), Tier-3 meta flush, post-slice fence packing, and unclosed EOF fence
  const clampedPath = `S:\\${'a&b\\'.repeat(62)}skill`
  const longName = 'synthetic-clamped-budget-kernel-module'
  const clampedBudget = effectiveChunkBudget(longName, clampedPath)
  assert.ok(clampedBudget >= 1000 && clampedBudget < 7200, `expected clamped budget, got ${clampedBudget}`)
  const clampedChunks = expandModelSkill({
    name: longName,
    description: 'Use when testing clamped deep-path middle chunk banner reserve.',
    path: liveIdeoPath,
    resourceBase: { kind: 'directory', path: clampedPath },
    source: 'runtime',
    content: [1, 2, 3].map(n => `## Part ${n}\n\n${'word '.repeat(1300)}`).join('\n\n'),
  }, {})
  assert.ok(clampedChunks.length >= 3)
  for (const c of clampedChunks) {
    assert.ok(cpLen(renderDshSkillContent(c)) < DSH_PRUNER_THRESHOLD_CP)
  }

  const metaTbl = splitSkillBody([
    `> Source: ${'S'.repeat(940)}`,
    '## Wide Table',
    '| Col A | Col B |',
    '| --- | --- |',
    `| ${'r'.repeat(900)} | ok |`,
    '| second | row |',
  ].join('\n'), 1000)
  for (const c of metaTbl) {
    assert.ok(cpLen(c) <= 1000, `meta-only prefix + table must never overflow budget (${cpLen(c)})`)
  }
  assert.ok(metaTbl.some(c => c.includes(`| ${'r'.repeat(900)} | ok |`)), 'fitting GFM table row must not be sliced mid-cell')

  const fenceTail = splitSkillBody(`## Code\n\n\`\`\`sh\n${'x'.repeat(1100)}\necho second_line\n\`\`\``, 1000)
  for (const c of fenceTail) {
    assert.ok(cpLen(c) <= 1000)
    assert.doesNotMatch(c, /```\n\n```sh/, 'Tier-3 slice must not close and reopen the same fence mid-chunk')
  }
  assert.equal(splitSkillBody('## Unclosed\n```', 1000)[0], '## Unclosed\n```\n```')

  // 5. Single-chunk passthrough (0 continuation banners) and nit-3 diagnostic RangeError guards
  const single = expandModelSkill({
    name: 'tiny-skill',
    description: 'Use when testing single-chunk passthrough.',
    path: liveIdeoPath,
    resourceBase: { kind: 'directory', path: dirname(liveIdeoPath) },
    source: 'runtime',
    content: '## Short\n\nFits in one chunk.',
  }, {})
  assert.equal(single.length, 1)
  assert.doesNotMatch(single[0].content, /\[Part |\[Continued in part /)

  assert.throws(() => splitSkillBody('## Body', 999), RangeError)
  assert.throws(() => effectiveChunkBudget('ideo-kernel', 'S:\\' + 'a&b\\'.repeat(1800)), RangeError)
  assert.throws(() => expandModelSkill({
    name: 'unmapped-long',
    description: 'x'.repeat(501),
    path: liveIdeoPath,
    resourceBase: { kind: 'directory', path: dirname(liveIdeoPath) },
    source: 'runtime',
    content: '## Body',
  }, {}), RangeError)
})

