import assert from 'node:assert/strict'
import fs, { symlinkSync } from 'node:fs'
import { syncBuiltinESMExports } from 'node:module'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { test } from 'node:test'
import { readCommitments } from '../src/commitments.js'
import { fixture, kernels, legacySprintArchiveDir, mount, retiredRulesLayer, retiredWiki } from './helpers.mjs'

test('keep verbatim commitments from a bilingual log set, ignore legacy sprint archive and design logs, and support nested working directories', t => {
  const { dir, put } = fixture(t)
  put('scrum/ProductBacklog.md', '\uFEFF### 1.1 产品\r\n| 承诺 | A  \\|  B |\r\n### 1.2 产品目标\r\n| 承诺 | Keep `{{literal}}`  unchanged. |\r\n')
  put('scrum/sprint-one/SprintBacklog.md', '### 冲刺目标\n| 承诺 | 当前冲刺，不约定截止日。 |\n')
  // Legacy uncleaned archive directories must be ignored.
  put(`${legacySprintArchiveDir}/sprint-00-closed.md`, '### 1.1 Sprint Goal\n| Commitment | Closed archived sprint. |\n')
  put('scrum/design-one/DesignBacklog.md', '### 1.2 Design goal\n| Commitment | Check one assumption. |\n')
  put('scrum/documents/design-archived/DesignBacklog.md', '### Design goal\n| Commitment | Do not read this. |\n')
  const text = readCommitments(join(dir, 'scrum', 'sprint-one'))
  assert.equal(text, [
    '本项目日志里的承诺（原文）：', 'Product：A  \\|  B', 'Product Goal：Keep `{{literal}}`  unchanged.',
    'Sprint Goal（sprint-one）：当前冲刺，不约定截止日。',
  ].join('\n'))
  assert.doesNotMatch(text, /设计目标|Design goal|Check one assumption|Closed archived sprint/)
  put('scrum/sprint-another/SprintBacklog.md', '### Sprint Goal\n| Commitment | Different goal. |\n')
  assert.match(readCommitments(dir), /有 2 个冲刺开着，见看板/)
  assert.doesNotMatch(readCommitments(dir), /Different goal|当前冲刺/)
})

test('skip absent logs, empty placeholders, nested Git checkouts and linked log files', t => {
  const { dir, put } = fixture(t)
  assert.equal(readCommitments(dir), '')
  put('scrum/ProductBacklog.md', '# Product\n| Commitment | <Product> |\n')
  assert.equal(readCommitments(dir), '')
  put('scrum/ProductBacklog.md', '# Product\n| Commitment | Visible. |\n')
  put('subproject/.git', 'gitdir: somewhere\n')
  assert.equal(readCommitments(join(dir, 'subproject')), '')
  put('outside/scrum/ProductBacklog.md', '# Product\n| Commitment | Private. |\n')
  symlinkSync(join(dir, 'outside', 'scrum'), join(dir, 'subproject', 'scrum'), process.platform === 'win32' ? 'junction' : 'dir')
  assert.equal(readCommitments(join(dir, 'subproject')), '')
})

test('an unreadable Sprint log does not drop the product commitments', t => {
  const { dir, put } = fixture(t)
  const file = join(dir, 'scrum', 'sprint-one', 'SprintBacklog.md')
  put('scrum/ProductBacklog.md', '# Product\n| Commitment | Product stays visible. |\n')
  put('scrum/sprint-one/SprintBacklog.md', '## Sprint Goal\n| Commitment | Sprint text is unavailable. |\n')
  const open = fs.openSync
  const stub = t.mock.method(fs, 'openSync', (path, ...args) => {
    if (path === file) throw Object.assign(new Error('read denied'), { code: 'EACCES' })
    return open(path, ...args)
  })
  syncBuiltinESMExports()
  try {
    const text = readCommitments(dir)
    assert.match(text, /Product: Product stays visible\./)
    assert.doesNotMatch(text, /Sprint text is unavailable/)
    assert.ok(stub.mock.calls.some(call => call.arguments[0] === file))
  } finally {
    stub.mock.restore()
    syncBuiltinESMExports()
  }
})

test('runtime section re-reads current workspace, preserves braces and respects opt-out', t => {
  const { dir, put } = fixture(t)
  const existing = process.env.IDEO_SCRUM_COMMITMENTS
  t.after(() => {
    if (existing === undefined) delete process.env.IDEO_SCRUM_COMMITMENTS
    else process.env.IDEO_SCRUM_COMMITMENTS = existing
  })
  delete process.env.IDEO_SCRUM_COMMITMENTS
  const { contexts } = mount()
  const section = contexts.get('ideo-scrum:commitments')
  assert.equal(section.interpolate, false)
  assert.equal(section.text({}), '')
  const context = { agent: { session: { cwd: dir } } }
  put('scrum/ProductBacklog.md', '# Product Goal\n| Commitment | {{First}}. |\n')
  assert.match(section.text(context), /Product Goal: \{\{First\}\}\./)
  put('scrum/ProductBacklog.md', '# Product Goal\n| Commitment | Second. |\n')
  assert.match(section.text(context), /Product Goal: Second\./)
  process.env.IDEO_SCRUM_COMMITMENTS = 'off'
  assert.equal(section.text(context), '')
})

test('replay the core kernel and Sprint reload hints as a named context, only for an agent', () => {
  const { contexts, dispose } = mount()
  const section = contexts.get('ideo-scrum:core')
  assert.equal(section.order, 120)
  assert.equal(section.interpolate, false)
  assert.equal(section.text({}), '')
  const text = section.text({ agent: { session: { cwd: tmpdir() } } })
  assert.doesNotMatch(text, /already loaded below/i, 'fresh non-role agents must never be falsely told kernels are already loaded below')
  assert.match(text, /if you are working as an ideo-scrum role:/i)
  assert.match(text, /\(1\)[^;]*`ideo-kernel`[^;]*`scrum-kernel`[^;]*continuation parts[^;]*`\{"name":"ideo-kernel"\}`[^;]*`\{"name":"scrum-kernel"\}`[^;]*continuation part/)
  assert.match(text, /\(2\)[^;]*`sprint-kernel`[^;]*continuation parts[^;]*`\{"name":"sprint-kernel"\}`[^;]*continuation part/)
  assert.match(text, /compacted/)
  assert.doesNotMatch(text, new RegExp(`${retiredWiki}|${retiredRulesLayer}`, 'i'))
  dispose()
  assert.equal(contexts.size, 0)
})

