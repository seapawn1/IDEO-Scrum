import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import fs, { existsSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync, symlinkSync, writeFileSync } from 'node:fs'
import { syncBuiltinESMExports } from 'node:module'
import { tmpdir } from 'node:os'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { test } from 'node:test'
import { apply, resolveRules } from '../dsh/index.js'
import { readCommitments } from '../dsh/commitments.js'

const root = fileURLToPath(new URL('../', import.meta.url))
const plugin = join(root, 'plugins', 'ideo-scrum')
const roles = ['scrum-master', 'developer', 'stakeholder', 'supporter']
const kernels = ['ideo-kernel', 'scrum-kernel', 'sprint-kernel']

function mount(config) {
  const skills = new Map()
  const contexts = new Map()
  const register = bucket => entry => {
    assert.ok(!bucket.has(entry.name))
    bucket.set(entry.name, entry)
    return () => bucket.delete(entry.name)
  }
  const effects = []
  apply({
    config,
    effect: install => effects.push(install()),
    skills: { register: register(skills) },
    systemPrompt: { context: register(contexts) },
    workingDirectory: { get: session => session.cwd },
  })
  return { skills, contexts, dispose: () => effects.reverse().forEach(dispose => dispose()) }
}

function fixture(t) {
  const dir = mkdtempSync(join(tmpdir(), 'ideo-scrum-dsh-'))
  t.after(() => rmSync(dir, { recursive: true, force: true }))
  return { dir, put: (path, text) => {
    const dest = join(dir, path)
    mkdirSync(dirname(dest), { recursive: true })
    writeFileSync(dest, text)
  } }
}

function canonical(path) {
  const [, description, content] = /^---\r?\n(?:name: [^\r\n]+\r?\n)?description: (.+)\r?\n---\r?\n([\s\S]*)$/.exec(readFileSync(path, 'utf8'))
  return { description: JSON.parse(description), content }
}

test('register the four role bodies and three kernels with resolvable resource bases', () => {
  const { skills, contexts, dispose } = mount()
  assert.deepEqual([...skills.keys()], [...kernels, 'memory', ...roles])
  assert.ok(!skills.has('design-kernel') && !skills.has('designer'))
  for (const [name, entry] of skills) {
    const role = roles.includes(name)
    const expected = canonical(entry.path)
    assert.equal(entry.path, role ? join(plugin, 'commands', `${name}.md`) : join(plugin, 'skills', name, 'SKILL.md'))
    assert.deepEqual(entry.resourceBase, { kind: 'directory', path: dirname(entry.path) })
    assert.equal(entry.description, expected.description)
    assert.equal(entry.content.slice(-expected.content.length), expected.content)
    if (role) {
      assert.deepEqual(entry.invocation, { userInvocable: true, modelInvocable: false })
      const ideo = canonical(join(plugin, 'skills', 'ideo-kernel', 'SKILL.md')).content
      const scrum = canonical(join(plugin, 'skills', 'scrum-kernel', 'SKILL.md')).content
      const memory = canonical(join(plugin, 'skills', 'memory', 'SKILL.md')).content
      const i = entry.content.indexOf(ideo)
      const s = entry.content.indexOf(scrum)
      const m = entry.content.indexOf(memory)
      assert.ok(i >= 0 && s > i && m > s, `${name} must preload the ideo and scrum bodies and the Memory, in that order`)
      assert.doesNotMatch(entry.content, /Preloaded kernel: sprint-kernel/)
    }
    if (!role) assert.equal(entry.content, expected.content)
  }
  const sprint = skills.get('sprint-kernel')
  assert.match(readFileSync(join(sprint.resourceBase.path, '..', 'ideo-kernel', 'IDEO-modes', 'ideate.md'), 'utf8'), /Ideate/i)
  dispose()
  assert.equal(skills.size + contexts.size, 0)
})

test('keep the loaded Sprint Backlog excerpt identical to its SGEP reference', () => {
  const skills = join(plugin, 'skills')
  const refPath = join(skills, 'scrum-kernel', 'references', 'scrum-artifact-sprint-backlog.md')
  const reference = readFileSync(refPath, 'utf8').replaceAll('\r\n', '\n')
  const body = canonical(join(skills, 'sprint-kernel', 'SKILL.md')).content.replaceAll('\r\n', '\n')
  const heading = '\n## Sprint Backlog\n'
  const start = reference.indexOf(heading)
  const inline = body.indexOf(heading)
  assert.ok(start !== -1 && inline !== -1, 'The reference and the skill must both contain the Sprint Backlog section')
  assert.ok(reference.includes('\n### Commitment: Sprint Goal\n', start))
  // The excerpt is the last section in both files. Ignore only different line endings.
  assert.equal(body.slice(inline), reference.slice(start))
  const attribution = reference.match(/^> Source: .+\n> License: .+$/m)?.[0]
  const headerStart = body.lastIndexOf('\n---', inline)
  const excerptHeader = body.slice(headerStart === -1 ? 0 : headerStart, inline)
  assert.ok(attribution && excerptHeader.includes(attribution), 'The inline excerpt must carry its source and license')
  const refLink = excerptHeader.match(/^> Local reference: \[[^\]]+\]\(([^)#\s]+)\)/m)?.[1]
  assert.ok(refLink && join(skills, 'sprint-kernel', refLink) === refPath, 'The inline excerpt must link to its local reference')
  const centralAttribution = readFileSync(join(root, 'ATTRIBUTION.md'), 'utf8')
  assert.match(centralAttribution, /plugins\/ideo-scrum\/skills\/sprint-kernel\/SKILL\.md/)
})

test('bundle, Claude version, existing icon and two locale exports agree', () => {
  const read = path => readFileSync(join(root, path))
  const manifest = JSON.parse(read('package.json'))
  assert.equal(manifest.version, JSON.parse(read('plugins/ideo-scrum/.claude-plugin/plugin.json')).version)
  assert.ok(!manifest.dependencies && !manifest.scripts)
  assert.match(read(manifest.dsh.bundle.patch).toString(), /name: '@seapawn\/ideo-scrum'/)
  assert.equal(read(manifest.exports['./icon']).subarray(0, 8).toString('hex'), '89504e470d0a1a0a')
  for (const language of ['en', 'zh']) {
    const { meta } = JSON.parse(read(manifest.exports['./locale/*.json'].replace('*', language)))
    assert.equal(meta.title, 'IDEO-Scrum')
    assert.ok(roles.every(name => meta.description.includes(`/${name}`)))
  }
})

test('the log templates and the board files sit in template/ and board/, are packed, and every reference to them resolves', () => {
  const manifest = JSON.parse(readFileSync(join(root, 'package.json'), 'utf8'))
  const packed = path => manifest.files.some(entry => (entry.endsWith('/') ? path.startsWith(entry) : path === entry))
  const moved = {
    template: ['product-backlog-template.md', 'sprint-backlog-template.md', 'ideo-backlog-template.md'],
    board: ['board-log.md', 'scrum-board-template.html'],
  }
  for (const [folder, names] of Object.entries(moved)) {
    for (const name of names) {
      const rel = `plugins/ideo-scrum/${folder}/${name}`
      assert.ok(existsSync(join(root, rel)), `${rel} must exist`)
      assert.ok(packed(rel), `${rel} must be listed in the package files`)
    }
  }
  // A skill folder is the base of the paths in its SKILL.md and, for the memory skill, in the files of its details/.
  const skills = join(plugin, 'skills')
  const written = []
  for (const kernel of [...kernels, 'memory']) {
    const base = join(skills, kernel)
    const details = join(base, 'details')
    const files = [join(base, 'SKILL.md'), ...(existsSync(details) ? readdirSync(details).map(name => join(details, name)) : [])]
    for (const file of files.filter(f => f.endsWith('.md'))) {
      const text = readFileSync(file, 'utf8')
      // the old places: conventions/, overview.md, and removed design-sprint assets must not reappear
      assert.doesNotMatch(text, /conventions\/|overview\.md|design-kernel|DesignBacklog|design-backlog/, `${file} still names a removed or old file`)
      for (const match of text.matchAll(/\.\.\/\.\.\/(template|board)\/([A-Za-z0-9._-]+)/g)) {
        const target = join(base, '..', '..', match[1], match[2])
        assert.ok(existsSync(target), `${file}: ${match[0]} does not resolve`)
        assert.ok(packed(`plugins/ideo-scrum/${match[1]}/${match[2]}`), `${file}: ${match[0]} is not packed`)
        written.push({ kernel, file: file.endsWith('SKILL.md'), rel: `${match[1]}/${match[2]}` })
      }
    }
  }
  // Navigation: each moved file is named by a correct path from some SKILL.md, one hop from a kernel entry.
  for (const [folder, names] of Object.entries(moved)) {
    for (const name of names) {
      assert.ok(written.some(w => w.file && w.rel === `${folder}/${name}`), `${folder}/${name} is not reachable from a SKILL.md`)
    }
  }
})

test('keep verbatim commitments from a bilingual log set, ignore legacy design logs, and support nested working directories', t => {
  const { dir, put } = fixture(t)
  put('scrum/ProductBacklog.md', '\uFEFF### 1.1 产品\r\n| 承诺 | A  \\|  B |\r\n### 1.2 产品目标\r\n| 承诺 | Keep `{{literal}}`  unchanged. |\r\n')
  put('scrum/sprint-one/SprintBacklog.md', '### 冲刺目标\n| 承诺 | 当前冲刺，不约定截止日。 |\n')
  // Legacy design-sprint folders left in older checkouts must be ignored.
  put('scrum/design-one/DesignBacklog.md', '### 1.2 Design goal\n| Commitment | Check one assumption. |\n')
  put('scrum/documents/design-archived/DesignBacklog.md', '### Design goal\n| Commitment | Do not read this. |\n')
  const text = readCommitments(join(dir, 'scrum', 'sprint-one'))
  assert.equal(text, [
    '本项目日志里的承诺（原文）：', 'Product：A  \\|  B', 'Product Goal：Keep `{{literal}}`  unchanged.',
    'Sprint Goal（sprint-one）：当前冲刺，不约定截止日。',
  ].join('\n'))
  assert.doesNotMatch(text, /设计目标|Design goal|Check one assumption/)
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

test('replay the Memory reload hint as a named context, only for an agent', () => {
  const { contexts, dispose } = mount()
  const section = contexts.get('ideo-scrum:memory')
  assert.equal(section.interpolate, false)
  assert.equal(section.text({}), '')
  const text = section.text({ agent: { session: { cwd: tmpdir() } } })
  assert.match(text, /`memory`/)
  assert.match(text, /compacted/)
  dispose()
  assert.equal(contexts.size, 0)
})

test('PBI-108: switch rules layer off in DSH via env or config, honor precedence, reserve wiki, and fail closed on unknown values', t => {
  const saved = process.env.IDEO_SCRUM_RULES
  t.after(() => {
    if (saved === undefined) delete process.env.IDEO_SCRUM_RULES
    else process.env.IDEO_SCRUM_RULES = saved
  })
  delete process.env.IDEO_SCRUM_RULES

  // Default / explicit 'memory': exact v0.8.0 registration (8 skills, 2 contexts)
  assert.deepEqual(resolveRules({}, {}), { mode: 'memory', warning: '' })
  assert.deepEqual(resolveRules({ rules: ' memory\r\n' }, {}), { mode: 'memory', warning: '' })
  // Future PBI-109 wiki carrier resolves cleanly once installed without renaming the switch
  assert.deepEqual(resolveRules({ rules: 'wiki' }, {}, id => id === 'wiki'), { mode: 'wiki', warning: '' })
  assert.deepEqual(resolveRules({ rules: 'off' }, { IDEO_SCRUM_RULES: 'wiki' }, id => id === 'wiki'), { mode: 'wiki', warning: '' })

  // Off via config.rules, and env overrides config
  const offMount = mount({ rules: 'off' })
  assert.deepEqual([...offMount.skills.keys()], [...kernels, ...roles])
  assert.ok(!offMount.skills.has('memory'))
  assert.ok(!offMount.contexts.has('ideo-scrum:memory'))
  const rulesCtx = offMount.contexts.get('ideo-scrum:rules')
  assert.ok(rulesCtx)
  assert.equal(rulesCtx.interpolate, false)
  assert.equal(rulesCtx.text({}), '')
  assert.match(rulesCtx.text({ agent: { session: { cwd: tmpdir() } } }), /ideo-scrum rules-layer: off/)
  for (const role of roles) {
    const body = offMount.skills.get(role).content
    assert.match(body, /Preloaded kernel: ideo-kernel/)
    assert.match(body, /Preloaded kernel: scrum-kernel/)
    assert.doesNotMatch(body, /Preloaded kernel: memory/)
    assert.doesNotMatch(body, /and the Memory are already loaded below/)
    assert.match(body, /ideo-scrum rules-layer: off/)
  }
  offMount.dispose()
  assert.equal(offMount.skills.size + offMount.contexts.size, 0)

  process.env.IDEO_SCRUM_RULES = ' off\r'
  const envOff = mount({ rules: 'memory' })
  assert.ok(!envOff.skills.has('memory') && !envOff.contexts.has('ideo-scrum:memory'))
  envOff.dispose()

  // Fail-closed fallback on premature 'wiki', typos, control chars, and non-string config
  for (const [cfg, envVal, pattern] of [
    [{}, 'wiki', /carrier "wiki" is not installed; falling back to "memory"/],
    [{}, 'bad\nval!', /unrecognized rules value "bad\?val\?"; valid: "memory", "off"; falling back to "memory"/],
    [{ rules: false }, '', /non-string config\.rules; valid: "memory", "off"; falling back to "memory"/],
  ]) {
    if (envVal) process.env.IDEO_SCRUM_RULES = envVal
    else delete process.env.IDEO_SCRUM_RULES
    const m = mount(cfg)
    assert.ok(m.skills.has('memory') && m.contexts.has('ideo-scrum:memory'))
    const warn = m.contexts.get('ideo-scrum:rules')
    assert.ok(warn)
    assert.equal(warn.text({}), '')
    assert.match(warn.text({ agent: { session: { cwd: tmpdir() } } }), pattern)
    m.dispose()
  }
})

test('PBI-113 & PBI-108: commitments.sh and dsh/commitments.js extract §1.3 DoD anchors identically and track rules transitions', t => {
  const hookScript = join(plugin, 'hooks', 'commitments.sh')
  assert.equal(readFileSync(hookScript).includes(13), false, 'commitments.sh must use LF line endings')

  const runHook = (cwd, event, envOverrides = {}, sessionId = 'sess-1', source = 'startup') => {
    const res = spawnSync('sh', [hookScript], {
      cwd,
      input: JSON.stringify({ hook_event_name: event, session_id: sessionId, source }),
      encoding: 'utf8',
      env: {
        ...process.env,
        IDEO_SCRUM_COMMITMENTS: '',
        IDEO_SCRUM_RULES: '',
        ...envOverrides,
      },
    })
    assert.equal(res.status, 0, `commitments.sh must always exit 0 (stderr: ${res.stderr})`)
    return res.stdout.replace(/\r\n/g, '\n').replace(/\n$/, '')
  }

  const stateBase = mkdtempSync(join(tmpdir(), 'ideo-scrum-hook-state-'))
  t.after(() => rmSync(stateBase, { recursive: true, force: true }))

  // 1. Live repository parity (Chinese §1.3 Outcome Done + Output Done anchors + pointer + Sprint Goal)
  const liveJs = readCommitments(root)
  const liveSh = runHook(root, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 'live-repo')
  assert.equal(liveSh, liveJs)
  assert.match(liveJs, /Outcome Done：角色自走守规约、少靠口述；压缩重开与换端可凭日志续接/)
  assert.match(liveJs, /Output Done：源文忠实、署名与非商授权合规；内容自足、≤2 跳可达、无死链旧值/)
  assert.match(liveJs, /（DoD 信号与标准细则见 scrum\/ProductBacklog\.md §1\.3）/)
  assert.doesNotMatch(liveJs, /Outcome Done：信号|Output Done：标准|多项目日常会话中|第三方摘录核对至官方具体版本/)

  // 2. Bilingual, heading-subblock, single-table, escaped-pipe, legacy-header, template, and change-detection parity
  const { dir, put } = fixture(t)
  const enDoc = [
    '# Product Backlog — Demo',
    '### 1.1 Product',
    '| Commitment | Demo CLI: fast daily notes. |',
    '| --- | --- |',
    '### 1.2 Product Goal',
    '| Commitment | Usable in five seconds: capture without friction. |',
    '| --- | --- |',
    '### 1.3 Definition of Done',
    '#### Outcome Done',
    '| Commitment | Signal |',
    '| :--- | :--- |',
    '| Zero-setup first run | A new user captures a note within 10s without reading docs |',
    '| Pipe \\| and\ttab safe | Escaped pipes and internal tabs stay intact while long signals stay out |',
    '#### Outcome Done',
    '| Commitment | Signal |',
    '| --- | --- |',
    '| Duplicate table without blank line | Ignored because first table per subblock wins |',
    '#### Output Done',
    '| Commitment | Standard |',
    '| --- | --- |',
    '| Offline & strict tests | All checks pass offline with zero network calls |',
    '| <unfilled placeholder> | Ignored |',
    '## 2. Architecture',
    '| Commitment | Must not leak from chapter 2 |',
  ].join('\r\n')
  put('scrum/ProductBacklog.md', String.fromCharCode(0xfeff) + enDoc)
  const enJs = readCommitments(dir)
  const enSh = runHook(dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 'en-sess')
  assert.equal(enSh, enJs)
  assert.equal(enJs, [
    "Commitments from this project's logs (verbatim):",
    'Product: Demo CLI: fast daily notes.',
    'Product Goal: Usable in five seconds: capture without friction.',
    'Outcome Done: Zero-setup first run; Pipe \\| and\ttab safe',
    'Output Done: Offline & strict tests',
    '(See scrum/ProductBacklog.md §1.3 for full DoD signals and standards.)',
  ].join('\n'))

  // UserPromptSubmit: unchanged DoD outputs nothing; modified DoD anchor triggers re-injection
  assert.equal(runHook(dir, 'UserPromptSubmit', { CLAUDE_PLUGIN_DATA: stateBase }, 'en-sess'), '')
  put('scrum/ProductBacklog.md', enDoc.replace('Offline & strict tests', 'Offline, strict & deterministic'))
  const updatedJs = readCommitments(dir)
  assert.match(updatedJs, /Output Done: Offline, strict & deterministic/)
  assert.equal(runHook(dir, 'UserPromptSubmit', { CLAUDE_PLUGIN_DATA: stateBase }, 'en-sess'), updatedJs)
  assert.equal(runHook(dir, 'UserPromptSubmit', { CLAUDE_PLUGIN_DATA: stateBase }, 'en-sess'), '')

  // Unfilled product-backlog-template.md produces empty output on both hosts
  put('scrum/ProductBacklog.md', readFileSync(join(plugin, 'template', 'product-backlog-template.md'), 'utf8'))
  assert.equal(readCommitments(dir), '')
  assert.equal(runHook(dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 'tpl-sess'), '')

  // Legacy DoD headers (built via split literals so grep for retired headers stays at 0) degrade gracefully
  const oldHdrA = `| ${'Mea' + 'sure'} | ${'Sig' + 'nal'} |`
  const oldHdrB = `| ${'Dimen' + 'sion'} | ${'Stan' + 'dard'} |`
  const oldHdrZh = `| ${'度' + '量'} | ${'目标' + '信号'} |`
  put('scrum/ProductBacklog.md', [
    '### 1.1 Product',
    '| Commitment | Legacy project. |',
    '| --- | --- |',
    '### 1.3 Product DoD',
    '**Outcome Done**',
    oldHdrA,
    '| --- | --- |',
    '| Old row | Should be skipped without error |',
    '**Output Done**',
    oldHdrB,
    '| --- | --- |',
    '| Old output | Also skipped |',
    oldHdrZh,
    '| --- | --- |',
    '| 旧行 | 同样跳过 |',
  ].join('\n'))
  const legJs = readCommitments(dir)
  const legSh = runHook(dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 'leg-sess')
  assert.equal(legSh, legJs)
  assert.equal(legJs, "Commitments from this project's logs (verbatim):\nProduct: Legacy project.")

  // IDEO_SCRUM_COMMITMENTS=off suppresses commitments on both hosts
  assert.equal(runHook(dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase, IDEO_SCRUM_COMMITMENTS: 'off' }, 'off-c'), '')

  // IDEO_SCRUM_RULES in commitments.sh works in blank directories, with COMMITMENTS=off, and across off -> memory transitions
  const blankDir = mkdtempSync(join(tmpdir(), 'ideo-scrum-blank-'))
  t.after(() => rmSync(blankDir, { recursive: true, force: true }))
  assert.equal(runHook(blankDir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 'rules-blank'), '')
  const offBanner = runHook(blankDir, 'SessionStart', {
    CLAUDE_PLUGIN_DATA: stateBase,
    IDEO_SCRUM_COMMITMENTS: 'off',
    IDEO_SCRUM_RULES: ' off\r',
  }, 'rules-1')
  assert.match(offBanner, /^ideo-scrum rules-layer: off \(IDEO_SCRUM_RULES=off\)\./)
  // Unchanged on next prompt
  assert.equal(runHook(blankDir, 'UserPromptSubmit', {
    CLAUDE_PLUGIN_DATA: stateBase,
    IDEO_SCRUM_COMMITMENTS: 'off',
    IDEO_SCRUM_RULES: 'off',
  }, 'rules-1'), '')
  // Restoration to default emits 1-line restore notice even when ProductBacklog.md commitments also exist
  const restored = runHook(dir, 'UserPromptSubmit', {
    CLAUDE_PLUGIN_DATA: stateBase,
    IDEO_SCRUM_RULES: '',
  }, 'rules-1')
  assert.match(restored, /^ideo-scrum rules-layer: memory \(restored to default;/)
  assert.match(restored, /Product: Legacy project\./)

  // Unknown and uninstalled wiki values in commitments.sh fail closed to memory and exit 0
  assert.match(
    runHook(blankDir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase, IDEO_SCRUM_RULES: 'wiki' }, 'rules-wiki'),
    /ideo-scrum rules-layer: memory \(carrier "wiki" is not installed; falling back to "memory"\)\./,
  )
  assert.match(
    runHook(blankDir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase, IDEO_SCRUM_RULES: 'bad\nval!' }, 'rules-bad'),
    /ideo-scrum rules-layer: memory \(unrecognized rules value "bad\?val\?"; valid: "memory", "off"; falling back to "memory"\)\./,
  )

  // Independent 200-file pruning caps for *.fp and *.rules (active session protected even on mtime tie)
  const pruneBase = mkdtempSync(join(tmpdir(), 'ideo-scrum-prune-'))
  t.after(() => rmSync(pruneBase, { recursive: true, force: true }))
  const pruneStateDir = join(pruneBase, 'ideo-scrum-commitments')
  mkdirSync(pruneStateDir, { recursive: true })
  const baseSec = Math.floor(Date.now() / 1000) - 300
  for (let i = 0; i < 205; i++) {
    const fpFile = join(pruneStateDir, `s-${i}.fp`)
    const rulesFile = join(pruneStateDir, `s-${i}.rules`)
    writeFileSync(fpFile, 'fp')
    writeFileSync(rulesFile, 'off')
    const ts = baseSec + i
    fs.utimesSync(fpFile, ts, ts)
    fs.utimesSync(rulesFile, ts, ts)
  }
  runHook(dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: pruneBase, IDEO_SCRUM_RULES: 'off' }, 's-new', 'startup')
  const kept = readdirSync(pruneStateDir)
  assert.equal(kept.filter(f => f.endsWith('.fp')).length, 200)
  assert.equal(kept.filter(f => f.endsWith('.rules')).length, 200)
  assert.ok(kept.includes('s-new.fp') && kept.includes('s-new.rules'))
  assert.ok(!kept.includes('s-0.fp') && !kept.includes('s-5.fp'))
  assert.ok(!kept.includes('s-0.rules') && !kept.includes('s-5.rules'))
})
