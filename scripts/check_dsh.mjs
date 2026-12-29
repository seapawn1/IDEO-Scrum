import assert from 'node:assert/strict'
import { spawn, spawnSync } from 'node:child_process'
import fs, { existsSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync, symlinkSync, writeFileSync } from 'node:fs'
import { syncBuiltinESMExports } from 'node:module'
import { tmpdir } from 'node:os'
import { dirname, join } from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'
import { test } from 'node:test'
import * as dshIndexMod from '../dsh/index.js'
import {
  apply,
  Config,
  createFallbackSchema,
  roles as exportedRoles,
} from '../dsh/index.js'
import {
  cpLen,
  DSH_CATALOG_MAX_LENGTH,
  DSH_COMPACT_DESCRIPTIONS,
  DSH_PRUNER_THRESHOLD_CP,
  effectiveChunkBudget,
  expandModelSkill,
  normalizeCatalogDescription,
  renderDshSkillContent,
  splitSkillBody,
} from '../dsh/chunks.js'
import { readCommitments } from '../dsh/commitments.js'

const root = fileURLToPath(new URL('../', import.meta.url))
const plugin = join(root, 'plugins', 'ideo-scrum')
const roles = ['master', 'developer', 'supporter']
const kernels = ['ideo-kernel', 'scrum-kernel', 'sprint-kernel']
const legacySmRole = 'scrum-' + 'master'
const legacySprintArchiveDir = 'scrum/' + 'sprint'
const retiredWiki = 'wi' + 'ki'
const retiredRulesLayer = 'rules' + '-layer'
const retiredCompanion = 'ideo-scrum-' + retiredWiki
const retiredSecondOpinion = 'second-' + 'opinion'
const retiredAdvisor = 'advi' + 'sor'

function skillFile(baseName) {
  return join(plugin, 'skills', baseName, 'SKILL.md')
}

function skillDirOf(baseName) {
  return dirname(skillFile(baseName))
}

function walkMd(dir) {
  return readdirSync(dir, { withFileTypes: true }).flatMap(ent => {
    const full = join(dir, ent.name)
    return ent.isDirectory() ? walkMd(full) : ent.isFile() && ent.name.endsWith('.md') ? [full] : []
  })
}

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
  const [, description, content] = /^---\r?\n(?:name: [^\r\n]+\r?\n)?description: (.+)\r?\n(?:argument-hint: [^\r\n]+\r?\n)?---\r?\n([\s\S]*)$/.exec(readFileSync(path, 'utf8'))
  return { description: JSON.parse(description), content }
}

function catalogDescription(value, maxLength = DSH_CATALOG_MAX_LENGTH) {
  const normalized = normalizeCatalogDescription(value)
  return normalized.length <= maxLength ? normalized : `${normalized.slice(0, maxLength - 3)}...`
}

function simulatePruner(text, threshold = DSH_PRUNER_THRESHOLD_CP, head = 4096, tail = 1024) {
  const pts = Array.from(text)
  if (pts.length <= threshold) return null
  return `${pts.slice(0, head).join('')}\n\n[... tool result middle pruned ...]\n\n${pts.slice(pts.length - tail).join('')}`
}

function reassembleChunks(entries) {
  let acc = ''
  for (let idx = 0; idx < entries.length; idx++) {
    const part = idx + 1
    const total = entries.length
    let body = entries[idx].content
    if (part > 1) {
      const hdrRe = /^> \[Part (\d+)\/(\d+) of ([a-z-]+) — continued from ([a-z0-9-]+)\]\n\n/
      const hm = hdrRe.exec(body)
      assert.ok(hm, `part ${part} of ${entries[0].name} must carry continuation header`)
      assert.equal(Number(hm[1]), part)
      assert.equal(Number(hm[2]), total)
      body = body.slice(hm[0].length)
    } else {
      assert.doesNotMatch(body, /^> \[Part /)
    }
    if (part < total) {
      const ftrRe = /\n\n---\n> \[Continued in part (\d+)\/(\d+): call `skill` with `\{"name":"([a-z0-9-]+)"\}` now before acting on `([a-z-]+)`\.\]$/
      const fm = ftrRe.exec(body)
      assert.ok(fm, `part ${part} of ${entries[0].name} must carry continuation footer`)
      assert.equal(Number(fm[1]), part + 1)
      assert.equal(Number(fm[2]), total)
      assert.equal(fm[3], `${entries[0].name}-${part + 1}`)
      body = body.slice(0, -fm[0].length)
    } else {
      assert.doesNotMatch(body, /\[Continued in part /)
    }
    if (idx === 0) {
      acc = body
      continue
    }
    const contMatch = /^## (.+?) \(continued\)\n\n/.exec(body)
    if (contMatch) {
      let rest = body.slice(contMatch[0].length)
      const restLines = rest.split('\n')
      if (restLines.length >= 3 && restLines[0].includes('|') && /^\|?[ \t]*:?-+:?/.test(restLines[1]) && acc.includes(`${restLines[0]}\n${restLines[1]}\n`)) {
        rest = restLines.slice(2).join('\n')
        acc += `\n${rest}`
      } else {
        acc += `\n\n${rest}`
      }
    } else {
      acc += `\n\n${body}`
    }
  }
  return acc
}

function collectParts(skills, baseName) {
  const parts = []
  if (skills.has(baseName)) parts.push(skills.get(baseName))
  for (let k = 2; skills.has(`${baseName}-${k}`); k++) {
    parts.push(skills.get(`${baseName}-${k}`))
  }
  return parts
}

test('register the three role bodies, three kernels, and pure core with resolvable resource bases, compact <=500 descriptions, and <8192 chunks', () => {
  assert.deepEqual(exportedRoles, roles)
  const { skills, contexts, dispose } = mount()
  const keys = [...skills.keys()]
  const primaryKeys = keys.filter(k => !/-\d+$/.test(k))
  assert.deepEqual(primaryKeys, [...kernels, ...roles])
  assert.ok(!skills.has('design-kernel') && !skills.has('designer'))
  assert.ok(!skills.has('stakeholder') && !skills.has(legacySmRole))
  const win260AmpPath = `S:\\${'deep&worktree_'.repeat(16)}plugins\\ideo-scrum\\skills\\sprint-kernel`.slice(0, 260)

  for (const [name, entry] of skills) {
    assert.match(name, /^[a-z0-9]+(?:-[a-z0-9]+)*$/)
    const role = roles.includes(name)
    const isContinuation = !role && /-\d+$/.test(name)
    const baseName = role ? name : name.replace(/-\d+$/, '')
    const expected = canonical(entry.path)
    assert.equal(entry.path, role ? join(plugin, 'commands', `${name}.md`) : skillFile(baseName))
    assert.deepEqual(entry.resourceBase, { kind: 'directory', path: dirname(entry.path) })
    assert.equal(entry.content.isWellFormed(), true, `${name} content must have no lone UTF-16 surrogates`)

    if (role) {
      assert.equal(entry.description, expected.description)
      assert.deepEqual(entry.invocation, { userInvocable: true, modelInvocable: false })
      assert.equal(entry.content.slice(-expected.content.length), expected.content)
      const ideo = canonical(skillFile('ideo-kernel')).content
      const scrum = canonical(skillFile('scrum-kernel')).content
      const i = entry.content.indexOf(ideo)
      const sc = entry.content.indexOf(scrum)
      assert.ok(i >= 0 && sc > i, `${name} must preload the full ideo and scrum bodies in order`)
      assert.doesNotMatch(entry.content, /Preloaded kernel: sprint-kernel/)
      assert.doesNotMatch(entry.content, /\[Continued in part /)
    } else {
      assert.equal(entry.content.includes('\r'), false, `${name} chunk must be LF-normalized`)
      const normDesc = normalizeCatalogDescription(entry.description)
      assert.ok(normDesc.length > 0 && normDesc.length <= DSH_CATALOG_MAX_LENGTH, `${name} description (${normDesc.length}) must be <= 500`)
      assert.equal(catalogDescription(entry.description, 500), normDesc, `${name} must have zero '...' catalog truncation`)
      if (isContinuation) {
        assert.deepEqual(entry.invocation, { userInvocable: false, modelInvocable: true })
        assert.ok(normDesc.length <= 160)
        assert.match(normDesc, new RegExp(`continuing ${baseName}`))
        assert.match(normDesc, /never load standalone/)
      } else {
        assert.equal(entry.description, DSH_COMPACT_DESCRIPTIONS[name])
        assert.ok(normDesc.length <= 480)
      }
      const renderedLocal = renderDshSkillContent(entry)
      const renderedDeep = renderDshSkillContent({ ...entry, resourceBase: { kind: 'directory', path: win260AmpPath } })
      assert.ok(cpLen(renderedLocal) < DSH_PRUNER_THRESHOLD_CP, `${name} local rendered cp >= 8192`)
      assert.ok(cpLen(renderedDeep) < DSH_PRUNER_THRESHOLD_CP, `${name} 260-char path rendered cp >= 8192`)
      assert.equal(simulatePruner(renderedDeep), null, `${name} must never be pruned by ToolResultPruner`)
    }
  }

  for (const role of roles) assert.ok(!keys.some(k => k.startsWith(`${role}-`)), `${role} must not emit continuation skills`)
  for (const baseName of kernels) {
    const parts = collectParts(skills, baseName)
    assert.ok(parts.length >= 2, `${baseName} must split into >=2 chunks`)
    const firstIdx = keys.indexOf(baseName)
    parts.forEach((part, offset) => assert.equal(keys[firstIdx + offset], part.name))
    assert.ok(!skills.has(`${baseName}-${parts.length + 1}`))
    const expectedLf = canonical(skillFile(baseName)).content.replace(/\r\n?/g, '\n').trim().replace(/\n{3,}/g, '\n\n')
    assert.equal(reassembleChunks(parts).replace(/\n{3,}/g, '\n\n'), expectedLf, `${baseName} chunks must reassemble losslessly`)
    const unsplitRendered = renderDshSkillContent({ name: baseName, resourceBase: { kind: 'directory', path: skillDirOf(baseName) }, content: expectedLf })
    assert.match(simulatePruner(unsplitRendered) ?? '', /\[... tool result middle pruned ...\]/)
  }

  assert.match(skills.get('ideo-kernel').description, /^Use when /)
  assert.match(skills.get('scrum-kernel').description, /^Use only when summoned/)
  assert.match(skills.get('sprint-kernel').description, /^Use only when summoned/)
  for (const kernelName of kernels) {
    const srcDesc = canonical(skillFile(kernelName)).description
    const compactDesc = skills.get(kernelName).description
    assert.equal(new RegExp(`Memory|${retiredWiki}|${retiredRulesLayer}`, 'i').test(srcDesc), false)
    assert.equal(new RegExp(`Memory|${retiredWiki}|${retiredRulesLayer}`, 'i').test(compactDesc), false)
  }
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
  // The inline excerpt extends to the next horizontal rule (or EOF). Ignore only different line endings.
  const nextRule = body.indexOf('\n---\n', inline)
  const inlineExcerpt = nextRule === -1 ? body.slice(inline) : `${body.slice(inline, nextRule).trimEnd()}\n`
  assert.equal(inlineExcerpt, reference.slice(start))
  const attribution = reference.match(/^> Source: .+\n> License: .+$/m)?.[0]
  const headerStart = body.lastIndexOf('\n---', inline)
  const excerptHeader = body.slice(headerStart === -1 ? 0 : headerStart, inline)
  assert.ok(attribution && excerptHeader.includes(attribution), 'The inline excerpt must carry its source and license')
  const refLink = excerptHeader.match(/^> Local reference: \[[^\]]+\]\(([^)#\s]+)\)/m)?.[1]
  assert.ok(refLink && join(skills, 'sprint-kernel', refLink) === refPath, 'The inline excerpt must link to its local reference')
  const centralAttribution = readFileSync(join(root, 'ATTRIBUTION.md'), 'utf8')
  assert.match(centralAttribution, /plugins\/ideo-scrum\/skills\/sprint-kernel\/SKILL\.md/)
})

test('single-plugin bundle, Config, Stakeholder wiring, icon and locale exports agree', () => {
  const read = path => readFileSync(join(root, path))
  const manifest = JSON.parse(read('package.json'))
  const mainPluginJson = JSON.parse(read('plugins/ideo-scrum/.claude-plugin/plugin.json'))
  const marketplace = JSON.parse(read('.claude-plugin/marketplace.json'))
  assert.equal(manifest.version, mainPluginJson.version)
  assert.deepEqual(marketplace.plugins.map(p => [p.name, p.source]), [['ideo-scrum', './plugins/ideo-scrum']])
  assert.ok(!manifest.dependencies && !manifest.scripts)
  assert.ok(!manifest.files.some(f => f.startsWith('raws')))
  assert.ok(manifest.files.includes('plugins/ideo-scrum/agents/'))
  assert.equal(manifest.files.some(f => f.includes(retiredCompanion)), false)
  assert.deepEqual(Config({}), {})

  const stakeholderText = read('plugins/ideo-scrum/agents/stakeholder.md').toString('utf8')
  assert.match(stakeholderText, /^name:\s*stakeholder$/m)
  assert.doesNotMatch(stakeholderText, /^(?:tools|disallowedTools):/m)
  const patchText = read(manifest.dsh.bundle.patch).toString('utf8')
  assert.match(patchText, /name: '@seapawn\/ideo-scrum'/)
  assert.match(patchText, /id: preset-stakeholder/)
  assert.match(patchText, /\.\/plugins\/ideo-scrum\/agents\/stakeholder\.md/)
  assert.doesNotMatch(patchText, new RegExp(`${retiredSecondOpinion}|${retiredAdvisor}`, 'i'))
  assert.match(patchText, /id: tool-stakeholder[\s\S]*?toolName: stakeholder[\s\S]*?agentPreset: stakeholder[\s\S]*?maxDepth: 1/)
  assert.match(patchText, /@deepseek-ai\/dsh-tool-fs/)
  assert.match(patchText, /@deepseek-ai\/dsh-tool-bash/)
  assert.match(patchText, /@deepseek-ai\/dsh-tool-pwsh/)
  assert.match(patchText, /@deepseek-ai\/dsh-tool-web/)
  assert.doesNotMatch(patchText, /write:\s*false|edit:\s*false/)

  assert.equal(read(manifest.exports['./icon']).subarray(0, 8).toString('hex'), '89504e470d0a1a0a')
  for (const language of ['en', 'zh']) {
    const { meta } = JSON.parse(read(manifest.exports['./locale/*.json'].replace('*', language)))
    assert.equal(meta.title, 'IDEO-Scrum')
    assert.ok(roles.every(name => meta.description.includes(`/${name}`)))
    assert.match(meta.description, /stakeholder/i)
    assert.doesNotMatch(meta.description, new RegExp(`${retiredWiki}|${retiredSecondOpinion}|${retiredAdvisor}`, 'i'))
  }
})

test('the log templates and board files stay packed as pure zero-comment skeletons', () => {
  const manifest = JSON.parse(readFileSync(join(root, 'package.json'), 'utf8'))
  const packed = path => manifest.files.some(entry => (entry.endsWith('/') ? path.startsWith(entry) : path === entry))
  const moved = {
    template: ['product-backlog-template.md', 'sprint-backlog-template.md', 'ideo-backlog-template.md'],
    board: ['scrum-board-template.html', 'scrum-board-server.py'],
  }
  for (const [folder, names] of Object.entries(moved)) {
    for (const name of names) {
      const rel = `plugins/ideo-scrum/${folder}/${name}`
      assert.ok(existsSync(join(root, rel)), `${rel} must exist`)
      assert.ok(packed(rel), `${rel} must be listed in package files`)
      const text = readFileSync(join(root, rel), 'utf8').replaceAll('\r\n', '\n')
      if (folder === 'template') assert.doesNotMatch(text, /<!--/, `${rel} must carry zero HTML guidance comments`)
    }
  }
  const decoupledFiles = [
    ...roles.map(r => join(plugin, 'commands', `${r}.md`)),
    join(plugin, 'agents', 'stakeholder.md'),
    ...Object.values(moved).flat().map((name, index) => join(plugin, index < 3 ? 'template' : 'board', name)),
    join(plugin, 'hooks', 'hooks.json'),
    join(plugin, 'hooks', 'commitments.sh'),
    ...kernels.map(k => skillFile(k)),
  ]
  for (const file of decoupledFiles) assert.doesNotMatch(readFileSync(file, 'utf8'), new RegExp(`${retiredRulesLayer}|${retiredSecondOpinion}|${retiredCompanion}`, 'i'), `${file} must stay pure-core`)
})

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

test('Sprint 33 (PBI-118 B1/M1/M2/M3/M4): DoD variants, code fences, chapter scope, JSON key order, inner .git stop & symlink safety', t => {
  const hookScript = join(plugin, 'hooks', 'commitments.sh')
  const stateBase = mkdtempSync(join(tmpdir(), 'ideo-scrum-s33-state-'))
  t.after(() => rmSync(stateBase, { recursive: true, force: true }))

  const runRawHook = (cwd, rawInput, envOverrides = {}) => {
    const res = spawnSync('sh', [hookScript], {
      cwd,
      input: rawInput,
      encoding: 'utf8',
      env: {
        ...process.env,
        IDEO_SCRUM_COMMITMENTS: '',
        CLAUDE_PLUGIN_DATA: stateBase,
        ...envOverrides,
      },
    })
    assert.equal(res.status, 0, `commitments.sh must always exit 0 (stderr: ${res.stderr})`)
    return res.stdout.replace(/\r\n/g, '\n').replace(/\n$/, '')
  }

  // 1. B1 + M1 parity: no sub-labels, empty first table, external colons/parens, duplicate empty #### sub-block, ~~~ / ```` fences, and post-Ch1 headings
  const { dir, put } = fixture(t)
  const variants = [
    [
      '## 1. Product',
      '~~~md',
      '### 1.1 Product',
      '| Commitment | Fake fenced product |',
      '#### Output Done',
      '| Guardrail | Standard |',
      '| --- | --- |',
      '| Fake fenced anchor | Should be ignored |',
      '~~~',
      '### 1.1 Product',
      '| Commitment | Real CLI tool. |',
      '### Outcome Done stray note outside 1.3',
      '| Guardrail | Signal |',
      '| --- | --- |',
      '| Outside 1.3 | Must not enter DoD |',
      '### 1.3 Definition of Done',
      '| Guardrail | Signal |',
      '| --- | --- |',
      '',
      '| Guardrail | Standard |',
      '| --- | --- |',
      '| Clean exit | Exits 0 on valid input |',
      '',
      '| Guardrail | Signal |',
      '| --- | --- |',
      '| Fast help | Help prints under 50ms |',
      '',
      '| Guardrail | Signal |',
      '| --- | --- |',
      '| Duplicate auto signal | Ignored after first non-empty signal table |',
      '## 2. Context',
      '#### Output Done',
      '| Guardrail | Standard |',
      '| --- | --- |',
      '| Chapter 2 leak | Must not be read |',
    ].join('\n'),
    [
      '# 一、产品',
      '````markdown',
      '```',
      '### 1.2 产品目标',
      '| 承诺 | 围栏里的假目标 |',
      '```',
      '````',
      '### 1.2 产品目标',
      '| 承诺 | 真实目标：稳定可靠。 |',
      '### 1.3 完成的定义',
      '**结果完成**：',
      '| 护栏 | 信号 |',
      '| --- | --- |',
      '| 少靠口述 | 自动守规矩 |',
      '**产出完成**（质量底线）：',
      '| 护栏 | 标准 |',
      '| --- | --- |',
      '| 零死链 | 全部链接可达 |',
      '# 二、背景',
      '#### 产品组成与宿主边界',
      '| 承诺 | 第二章假产品行 |',
    ].join('\n'),
    [
      '### 1.1 Product',
      '| Commitment | Subblock test. |',
      '### 1.3 DoD',
      '**Outcome Done** (value):',
      '| Guardrail | Signal |',
      '| --- | --- |',
      '| <placeholder> | Unfilled |',
      '**Outcome Done**:',
      '| Guardrail | Signal |',
      '| --- | --- |',
      '| Real outcome | Observed in use |',
      '#### Output Done',
      '| Guardrail | Standard |',
      '| --- | --- |',
      '#### Output Done',
      '| Guardrail | Standard |',
      '| --- | --- |',
      '| Real output | Verified by tests |',
    ].join('\n'),
  ]

  variants.forEach((doc, idx) => {
    put('scrum/ProductBacklog.md', doc)
    put('scrum/sprint-33-demo/SprintBacklog.md', [
      '## 1. Why',
      '~~~markdown',
      '### 1.1 Sprint Goal',
      '| Commitment | Fenced sprint goal |',
      '### 1.2 Risk & Fear Questions',
      '| Risk | Question |',
      '| --- | --- |',
      '| Fenced fake risk | Should be ignored |',
      '~~~',
      '### 1.1 Sprint Goal',
      `| Commitment | Sprint goal ${idx}. |`,
      '### 1.2 Risk & Fear Questions',
      idx === 1 ? '| 风险 | 验证问题 |' : '| Risk | Question |',
      '| --- | --- |',
      idx === 1 ? `| 边界风险 ${idx} | 是否闭环？ |` : `| Boundary risk ${idx} | Is it closed? |`,
      '## 2. What',
      '### Product Goal',
      '| Commitment | Must not leak from What |',
      '## 4. Increment',
      '### Sprint Goal snapshot',
      '| Commitment | Must not overwrite Ch1 sprint goal |',
    ].join('\n'))
    const jsOut = readCommitments(dir)
    const shOut = runRawHook(dir, JSON.stringify({
      hook_event_name: 'SessionStart',
      session_id: `var-${idx}`,
      source: 'startup',
    }))
    assert.equal(shOut, jsOut, `variant ${idx} parity mismatch`)
    if (idx === 0) {
      assert.match(jsOut, /Product: Real CLI tool\./)
      assert.match(jsOut, /Outcome Done: Fast help/)
      assert.match(jsOut, /Output Done: Clean exit/)
      assert.match(jsOut, /Sprint Risks \(sprint-33-demo\): Boundary risk 0/)
      assert.doesNotMatch(jsOut, /Fake fenced|Outside 1\.3|Duplicate auto|Chapter 2 leak|Fenced sprint|Fenced fake risk|Must not|Is it closed/)
    } else if (idx === 1) {
      assert.match(jsOut, /Product Goal：真实目标：稳定可靠。/)
      assert.match(jsOut, /Outcome Done：少靠口述/)
      assert.match(jsOut, /Output Done：零死链/)
      assert.match(jsOut, /本期风险（sprint-33-demo）：边界风险 1/)
      assert.doesNotMatch(jsOut, /围栏里的假目标|第二章假产品行|是否闭环/)
    } else if (idx === 2) {
      assert.match(jsOut, /Outcome Done: Real outcome/)
      assert.match(jsOut, /Output Done: Real output/)
    }
  })

  // 2. M4: JSON with "prompt" first (containing escaped fake keys and nested objects)
  const trickyPromptJson = (event, sessionId, extra = {}) => (
    `{"prompt":"hello \\"hook_event_name\\":\\"SessionStart\\", \\"session_id\\":\\"hijack\\" \\\\\\\\","nested":{"hook_event_name":"SessionStart","session_id":"nested-id"},"hook_event_name":${JSON.stringify(event)},"session_id":${JSON.stringify(sessionId)}${extra.source ? `,"source":${JSON.stringify(extra.source)}` : ''}}`
  )
  const fpSess = 'prompt-first-sess-1'
  const firstOut = runRawHook(dir, trickyPromptJson('SessionStart', fpSess, { source: 'startup' }))
  assert.match(firstOut, /Product: Subblock test\./)
  assert.equal(runRawHook(dir, trickyPromptJson('UserPromptSubmit', fpSess)), '')

  // 3. M2: inner .git boundary must NOT fall back to outer CLAUDE_PROJECT_DIR
  const innerRepo = join(dir, 'packages', 'inner-git')
  mkdirSync(innerRepo, { recursive: true })
  writeFileSync(join(innerRepo, '.git'), 'gitdir: ../../.git/modules/inner\n')
  assert.equal(readCommitments(innerRepo), '')
  assert.equal(runRawHook(innerRepo, trickyPromptJson('SessionStart', 'inner-git-sess', { source: 'startup' }), {
    CLAUDE_PROJECT_DIR: dir,
  }), '')

  // 4. M3 + nit-2: allow symlinked state_base (macOS /tmp -> /private/tmp) while rejecting symlinked state_dir or state files
  const m3Root = mkdtempSync(join(tmpdir(), 'ideo-scrum-m3-'))
  t.after(() => rmSync(m3Root, { recursive: true, force: true }))
  const realBase = join(m3Root, 'private-tmp')
  mkdirSync(realBase, { recursive: true })
  const linkedBase = join(m3Root, 'slash-tmp')
  let baseSymlinkCreated = false
  try {
    symlinkSync(realBase, linkedBase, process.platform === 'win32' ? 'junction' : 'dir')
    baseSymlinkCreated = true
  } catch {}
  if (baseSymlinkCreated) {
    assert.match(runRawHook(dir, trickyPromptJson('SessionStart', 'm3-ok', { source: 'startup' }), {
      CLAUDE_PLUGIN_DATA: linkedBase,
    }), /Product: Subblock test\./)
    assert.equal(runRawHook(dir, trickyPromptJson('UserPromptSubmit', 'm3-ok'), {
      CLAUDE_PLUGIN_DATA: linkedBase,
    }), '')
    assert.ok(existsSync(join(realBase, 'ideo-scrum-commitments', 'm3-ok.fp')))
  }

  // Symlinked state_dir pointing to outside victim directory: hook must refuse BOTH reading pre-planted .fp and writing
  const victimDir = join(m3Root, 'victim-dir')
  const sentinelFile = join(m3Root, 'sentinel.txt')
  mkdirSync(victimDir, { recursive: true })
  writeFileSync(join(victimDir, 'poison-sess.fp'), 'STALE_POISON')
  writeFileSync(sentinelFile, 'DO_NOT_TRUNCATE')
  const poisonedBase = join(m3Root, 'poisoned-base')
  mkdirSync(poisonedBase, { recursive: true })
  let dirLinkOk = false
  try {
    symlinkSync(victimDir, join(poisonedBase, 'ideo-scrum-commitments'), process.platform === 'win32' ? 'junction' : 'dir')
    dirLinkOk = true
  } catch { /* ignore if OS blocks link creation */ }
  if (dirLinkOk) {
    // RM2 (.fp): if check_state_dir did not block reading through the linked state_dir, UserPromptSubmit would see
    // 'STALE_POISON' !== out and print commitments + overwrite poison-sess.fp; blocking both read and write keeps
    // UserPromptSubmit silent (''), SessionStart printing without writing, and victimDir completely untouched.
    assert.equal(runRawHook(dir, trickyPromptJson('UserPromptSubmit', 'poison-sess'), {
      CLAUDE_PLUGIN_DATA: poisonedBase,
    }), '')
    assert.match(runRawHook(dir, trickyPromptJson('SessionStart', 'poison-sess', { source: 'startup' }), {
      CLAUDE_PLUGIN_DATA: poisonedBase,
    }), /Product: Subblock test\./)
    assert.deepEqual(readdirSync(victimDir), ['poison-sess.fp'])
    assert.equal(readFileSync(join(victimDir, 'poison-sess.fp'), 'utf8'), 'STALE_POISON')
  }

  // File/entry-level symlink inside real state_dir + RL3 prune_ext symlink immunity (neither counted toward 200 cap nor deleted)
  const fileGuardBase = join(m3Root, 'file-guard-base')
  const fileGuardDir = join(fileGuardBase, 'ideo-scrum-commitments')
  mkdirSync(fileGuardDir, { recursive: true })
  let entryLinkOk = false
  let fileLinkOk = false
  try {
    symlinkSync(sentinelFile, join(fileGuardDir, 'victim.fp'))
    fileLinkOk = true
    entryLinkOk = true
  } catch {
    try {
      symlinkSync(victimDir, join(fileGuardDir, 'victim.fp'), process.platform === 'win32' ? 'junction' : 'dir')
      entryLinkOk = true
    } catch { /* ignore if OS blocks all links */ }
  }
  if (fileLinkOk) {
    runRawHook(dir, trickyPromptJson('SessionStart', 'victim', { source: 'startup' }), {
      CLAUDE_PLUGIN_DATA: fileGuardBase,
    })
    assert.equal(readFileSync(sentinelFile, 'utf8'), 'DO_NOT_TRUNCATE')
  }
  if (entryLinkOk) {
    const rl3BaseSec = Math.floor(Date.now() / 1000) - 300
    for (let i = 0; i < 201; i++) {
      const ff = join(fileGuardDir, `reg-${i}.fp`)
      writeFileSync(ff, 'fp')
      fs.utimesSync(ff, rl3BaseSec + i, rl3BaseSec + i)
    }
    runRawHook(dir, trickyPromptJson('SessionStart', 'reg-new', { source: 'startup' }), {
      CLAUDE_PLUGIN_DATA: fileGuardBase,
    })
    const afterPrune = readdirSync(fileGuardDir).filter(f => f.endsWith('.fp'))
    assert.ok(afterPrune.includes('victim.fp'), 'RL3: prune_ext must not delete symlink/junction entry')
    assert.equal(afterPrune.filter(f => f !== 'victim.fp').length, 200, 'RL3: symlink/junction entries must not consume 200-file quota')
    assert.equal(readFileSync(sentinelFile, 'utf8'), 'DO_NOT_TRUNCATE')
  }

  // 5. Codex Recheck RM1, RL1, RL2, RS2 regressions:
  // RM1 + RL1: `# Architecture Tool` H1 title, `#### 1. Outcome Done` / `#### 2. Output Done` numbered subheadings,
  // and `**Outcome Done→notes**` (U+2192 first UTF-8 byte 0xE2) followed by a `Standard` table.
  put('scrum/ProductBacklog.md', [
    '# Architecture Tool',
    '',
    '## 1. Product',
    '### 1.1 Product',
    '| Commitment | Architecture Tool: maps module boundaries cleanly. |',
    '| --- | --- |',
    '### 1.2 Product Goal',
    '| Commitment | Zero cyclic dependencies across packages. |',
    '| --- | --- |',
    '### 1.3 Definition of Done',
    '#### 1. Outcome Done',
    '| Guardrail | Signal |',
    '| --- | --- |',
    '| Clean graph | New modules add 0 cycles |',
    '#### 2. Output Done',
    '| Guardrail | Standard |',
    '| --- | --- |',
    '| Strict lint | Boundary check exits 0 |',
    '## 2. Context',
    '| Commitment | Chapter 2 must not leak |',
    '| --- | --- |',
  ].join('\n'))
  put('scrum/sprint-33-demo/SprintBacklog.md', [
    '# Test Runner Upgrade',
    '## 1. Why',
    '### 1.1 Sprint Goal',
    '| Commitment | Deterministic boundary checks. |',
    '| --- | --- |',
    '## 2. What',
  ].join('\n'))
  const rm1Js = readCommitments(dir)
  const rm1Sh = runRawHook(dir, trickyPromptJson('SessionStart', 'rm1-sess', { source: 'startup' }))
  assert.equal(rm1Sh, rm1Js)
  assert.match(rm1Js, /Product: Architecture Tool: maps module boundaries cleanly\./)
  assert.match(rm1Js, /Product Goal: Zero cyclic dependencies across packages\./)
  assert.match(rm1Js, /Outcome Done: Clean graph/)
  assert.match(rm1Js, /Output Done: Strict lint/)
  assert.match(rm1Js, /Sprint Goal \(sprint-33-demo\): Deterministic boundary checks\./)
  assert.doesNotMatch(rm1Js, /Chapter 2/)

  put('scrum/ProductBacklog.md', [
    '## 1. Product',
    '### 1.1 Product',
    '| Commitment | Arrow byte test. |',
    '| --- | --- |',
    '### 1.3 Definition of Done',
    '**Outcome Done\u2192notes**',
    '| Guardrail | Standard |',
    '| --- | --- |',
    '| Arrow-safe output | Classified by Standard column, not E2 byte |',
  ].join('\n'))
  const rl1Js = readCommitments(dir)
  const rl1Sh = runRawHook(dir, trickyPromptJson('SessionStart', 'rl1-sess', { source: 'startup' }))
  assert.equal(rl1Sh, rl1Js)
  assert.match(rl1Js, /Output Done: Arrow-safe output/)
  assert.doesNotMatch(rl1Js, /Outcome Done:/)

  // RL2: norm_dir preserves literal backslashes on POSIX paths containing `:` when OS and MSYSTEM are unset
  const normProbePath = join(m3Root, 'norm-probe.sh')
  writeFileSync(normProbePath, readFileSync(hookScript, 'utf8').replace(/\nmain 2>\/dev\/null\nexit 0\s*$/, '\n'))
  const rl2Probe = spawnSync('sh', [
    '-c',
    '. "$1"; OS= MSYSTEM= norm_dir "$2"; printf "posix=%s\\n" "$__path"; OS= MSYSTEM= norm_dir "$3"; printf "drive=%s\\n" "$__path"; OS= MSYSTEM= norm_dir "$4"; printf "unc=%s\\n" "$__path"',
    'sh',
    normProbePath,
    '/tmp/a:b\\c/',
    'C:\\repo\\sub\\',
    '\\\\srv\\share\\dir\\',
  ], { encoding: 'utf8' })
  assert.equal(rl2Probe.status, 0, rl2Probe.stderr)
  assert.equal(rl2Probe.stdout.replace(/\r\n/g, '\n'), [
    'posix=/tmp/a:b\\c',
    'drive=C:/repo/sub',
    'unc=//srv/share/dir',
    '',
  ].join('\n'))

  // RS2: duplicate top-level metadata keys follow last-value-wins (null / non-string / invalid clears earlier string)
  const rs2First = join(stateBase, 'ideo-scrum-commitments', 'dup-first.fp')
  assert.equal(existsSync(rs2First), false)
  const rs2Out = runRawHook(
    dir,
    '{"hook_event_name":"SessionStart","source":"startup","session_id":"dup-first","session_id":null}',
  )
  assert.match(rs2Out, /Product: Arrow byte test\./)
  assert.equal(existsSync(rs2First), false, 'RS2: trailing "session_id":null must clear earlier "dup-first"')
  assert.equal(
    runRawHook(dir, '{"hook_event_name":"SessionStart","hook_event_name":123,"session_id":"dup-ev"}'),
    '',
    'RS2: trailing non-string hook_event_name must clear earlier SessionStart',
  )
})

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

test('Sprint 47 (PBI-135): Monorepo single-session track locking, 5-event hook guards, cross-worktree & POSIX edge cases', async t => {
  const hookScript = join(plugin, 'hooks', 'commitments.sh')
  const hooksJsonPath = join(plugin, 'hooks', 'hooks.json')
  const suiteRoot = mkdtempSync(join(tmpdir(), 'ideo-scrum-s47-'))
  const worktreesToClean = []
  const rmRetry = target => {
    for (let attempt = 0; attempt < 6; attempt++) {
      try {
        rmSync(target, { recursive: true, force: true, maxRetries: 5, retryDelay: 80 })
        if (!existsSync(target)) return
      } catch (err) {
        if (attempt === 5) throw err
      }
    }
  }
  t.after(() => {
    for (const { repo, wt } of worktreesToClean.reverse()) {
      try {
        spawnSync('git', ['worktree', 'remove', '--force', wt], { cwd: repo, stdio: 'ignore' })
      } catch {}
    }
    rmRetry(suiteRoot)
  })

  let seq = 0
  const nextDir = prefix => {
    const d = join(suiteRoot, `${prefix}-${++seq}`)
    mkdirSync(d, { recursive: true })
    return d
  }
  const wf = (base, rel, text) => {
    const dest = join(base, rel)
    mkdirSync(dirname(dest), { recursive: true })
    writeFileSync(dest, text, 'utf8')
  }
  const makePb = (prod, goal, outc, outp, extraHeading = '') => [
    '# Product Backlog',
    '',
    '## 1. Commitments',
    '',
    '### 1.1 Product',
    `| Commitment | ${prod} |`,
    '| --- | --- |',
    extraHeading,
    '### 1.2 Product Goal',
    `| Commitment | ${goal} |`,
    '| --- | --- |',
    '',
    '### 1.3 Definition of Done',
    '**Outcome Done**',
    '| Guardrail | Signal |',
    '| --- | --- |',
    `| ${outc} | signal |`,
    '',
    '**Output Done**',
    '| Guardrail | Standard |',
    '| --- | --- |',
    `| ${outp} | standard |`,
    '',
    '## 2. Context',
    '',
  ].join('\n')

  const makeZhPb = (prod, goal, outc, outp) => [
    '# 产品日志',
    '',
    '## 1. 承诺',
    '',
    '### 1.1 产品',
    `| 承诺 | ${prod} |`,
    '| --- | --- |',
    '',
    '### 1.2 产品目标',
    `| 承诺 | ${goal} |`,
    '| --- | --- |',
    '',
    '### 1.3 完成的定义',
    '**结果完成**',
    '| 护栏 | 信号 |',
    '| --- | --- |',
    `| ${outc} | 信号 |`,
    '',
    '**产出完成**',
    '| 护栏 | 标准 |',
    '| --- | --- |',
    `| ${outp} | 标准 |`,
    '',
  ].join('\n')

  const makeSb = (goal, risks) => [
    '# Sprint Backlog',
    '',
    '## 1. Why',
    '',
    '### 1.1 Sprint Goal',
    `| Commitment | ${goal} |`,
    '| --- | --- |',
    '',
    '### 1.2 Risks',
    '| Risk | Question |',
    '| --- | --- |',
    ...risks.map(r => `| ${r} | q |`),
    '',
    '## 2. What',
    '',
  ].join('\n')

  const gitInit = repo => {
    const run = args => {
      const r = spawnSync('git', args, { cwd: repo, encoding: 'utf8' })
      assert.equal(r.status, 0, `git ${args.join(' ')} failed: ${r.stderr}`)
    }
    run(['init', '-q'])
    run(['config', 'user.email', 'test@example.com'])
    run(['config', 'user.name', 'Test'])
    run(['config', 'commit.gpgsign', 'false'])
    run(['config', 'core.autocrlf', 'false'])
    run(['add', '-A'])
    run(['commit', '-q', '-m', 'init'])
  }

  const addWorktree = (repo, branch, wtPath) => {
    mkdirSync(dirname(wtPath), { recursive: true })
    const r = spawnSync('git', ['worktree', 'add', '-q', '-b', branch, wtPath], { cwd: repo, encoding: 'utf8' })
    assert.equal(r.status, 0, `git worktree add failed: ${r.stderr}`)
    worktreesToClean.push({ repo, wt: wtPath })
  }

  const callHook = (cwd, payload, pdataDir, extraEnv = {}, fullReplaceEnv = null) => {
    const env = fullReplaceEnv ?? {
      ...process.env,
      CLAUDE_PLUGIN_DATA: pdataDir,
      CLAUDE_PROJECT_DIR: cwd,
      IDEO_SCRUM_COMMITMENTS: '',
      ...extraEnv,
    }
    const t0 = performance.now()
    const res = spawnSync('sh', [hookScript], {
      cwd,
      input: typeof payload === 'string' ? payload : JSON.stringify(payload),
      encoding: 'utf8',
      env,
    })
    const dtMs = performance.now() - t0
    assert.equal(res.status, 0, `commitments.sh must always exit 0 (stderr: ${res.stderr})`)
    return {
      rawStdout: res.stdout,
      stderr: res.stderr,
      out: res.stdout.replace(/\r\n/g, '\n').replace(/\n$/, ''),
      dtMs,
    }
  }

  const tryCreateLink = (target, linkPath, type) => {
    try {
      symlinkSync(target, linkPath, type)
      return { ok: true, skipReason: '' }
    } catch (err) {
      if (err && (err.code === 'EPERM' || err.code === 'ENOSYS')) {
        return { ok: false, skipReason: `symlink/junction unavailable (${err.code})` }
      }
      throw err
    }
  }

  const protoLogTok = 'PROTO_' + 'HOOK_LOG'
  const protoLaneTok = 'PROTO_' + 'ALLOW_THIRD_LANE'

  await t.test('S47-34: SubagentStart skips advisor namespaced or bare, but injects ordinary agents', () => {
    for (const [idx, agentType] of ['advisor', 'second-opinion:advisor', 'custom:advisor'].entries()) {
      const pd = nextDir(`pd151-${idx}`)
      const session = `s151-${idx}`
      callHook(pcRepo, { hook_event_name: 'UserPromptSubmit', session_id: session, prompt: '/ideo-scrum:master plugins/sensor' }, pd)
      assert.equal(callHook(pcRepo, { hook_event_name: 'SubagentStart', session_id: session, agent_id: `a151-${idx}`, agent_type: agentType }, pd).out, '')
    }
    for (const [idx, agentType] of ['advisor-x', 'second-opinion:other', 'worker'].entries()) {
      const pd = nextDir(`pd151-live-${idx}`)
      const session = `s151-live-${idx}`
      callHook(pcRepo, { hook_event_name: 'UserPromptSubmit', session_id: session, prompt: '/ideo-scrum:master plugins/sensor' }, pd)
      const out = callHook(pcRepo, { hook_event_name: 'SubagentStart', session_id: session, agent_id: `a151-live-${idx}`, agent_type: agentType }, pd).out
      assert.match(out, /SENSOR_GOAL_9/)
    }
  })

  await t.test('S47-01: 5-event hooks.json manifest, commitments.sh LF-only, zero prototype debug hooks & exact 2-line tail', () => {
    const rawJsonText = readFileSync(hooksJsonPath, 'utf8')
    assert.equal(rawJsonText.charCodeAt(0) === 0xfeff, false, 'hooks.json must not carry UTF-8 BOM')
    const parsed = JSON.parse(rawJsonText)
    assert.deepEqual(
      Object.keys(parsed.hooks).sort(),
      ['PostToolUse', 'PreToolUse', 'SessionStart', 'SubagentStart', 'UserPromptSubmit'],
    )
    assert.equal(parsed.hooks.PreToolUse[0].matcher, 'Skill|mcp__ccd_session__start_session')
    assert.equal(parsed.hooks.PostToolUse[0].matcher, 'Skill')
    for (const ev of Object.keys(parsed.hooks)) {
      assert.equal(
        parsed.hooks[ev][0].hooks[0].command,
        'sh "${CLAUDE_PLUGIN_ROOT}/hooks/commitments.sh"; exit 0',
      )
    }
    const shBytes = readFileSync(hookScript)
    assert.equal(shBytes.includes(13), false, 'commitments.sh must be LF-only')
    const shText = shBytes.toString('utf8')
    assert.equal(shText.includes(protoLogTok), false, 'debug hook log env must be stripped')
    assert.equal(shText.includes(protoLaneTok), false, 'third-lane prototype flag must be stripped')
    assert.doesNotMatch(shText, new RegExp(`\\b(?:${retiredWiki}|${retiredRulesLayer})\\b`, 'i'))
    assert.equal(shText.includes('memory'), false)
    assert.doesNotMatch(shText, /\/[^/\n]*\{[0-9]+,?[0-9]*\}[^/\n]*\//, 'commitments.sh awk regexes must avoid ERE {m,n} intervals for mawk portability')
    assert.deepEqual(shText.trimEnd().split('\n').slice(-2), ['main 2>/dev/null', 'exit 0'])
    const shSyntax = spawnSync('sh', ['-n', hookScript], { encoding: 'utf8' })
    assert.equal(shSyntax.status, 0, shSyntax.stderr)
  })

  await t.test('S47-02 (T-06a): real repository single-root raw-byte parity (including trailing LF) with dsh/commitments.js & silent UPS', () => {
    const pd = nextDir('pd02')
    const dshOut = readCommitments(root)
    const { out: ssOut, rawStdout: ssRaw } = callHook(root, { hook_event_name: 'SessionStart', session_id: 's02', source: 'startup' }, pd)
    assert.equal(ssRaw.includes('\r'), false, 'raw hook stdout must never emit CR bytes')
    assert.deepEqual(Buffer.from(ssRaw, 'utf8'), Buffer.from(`${dshOut}\n`, 'utf8'))
    assert.equal(ssOut, dshOut)
    assert.ok(ssOut.length > 80)
    const trackContent = readFileSync(join(pd, 'ideo-scrum-commitments', 's02.track'), 'utf8')
    assert.match(trackContent, /\nproduct_root=\.\nmode=single\n?$/)
    const { out: upsOut, rawStdout: upsRaw } = callHook(root, { hook_event_name: 'UserPromptSubmit', session_id: 's02', prompt: 'status?' }, pd)
    assert.equal(upsRaw, '')
    assert.equal(upsOut, '')
  })

  await t.test('S47-03 (T-06b): single-root repo with active worktree & fixture/test scrum dirs takes fast path', () => {
    const repo = nextDir('r03')
    const pd = nextDir('pd03')
    wf(repo, 'scrum/ProductBacklog.md', makePb('SingleProd', 'SingleGoal', 'SingleOutc', 'SingleOutp'))
    wf(repo, 'scripts/board_check/fixtures/acme/scrum/ProductBacklog.md', makePb('FixP', 'FixG', 'FO', 'FP'))
    wf(repo, 'tests/smoke/repo/scrum/ProductBacklog.md', makePb('SmkP', 'SmkG', 'SO', 'SP'))
    gitInit(repo)
    const wt = join(repo, '.claude', 'worktrees', 'sprint-47-demo')
    addWorktree(repo, 'sprint-47-demo', wt)
    const { out: ssOut } = callHook(repo, { hook_event_name: 'SessionStart', session_id: 's03', source: 'startup' }, pd)
    assert.equal(ssOut, readCommitments(repo))
    const { out: preOut } = callHook(repo, {
      hook_event_name: 'PreToolUse',
      session_id: 's03',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: '' },
    }, pd)
    assert.equal(preOut, '')
  })

  await t.test('S47-04 (T-07): non-.git workspace subdirectory fallback parity', () => {
    const ws = nextDir('r04')
    const pd = nextDir('pd04')
    wf(ws, 'scrum/ProductBacklog.md', makePb('NonGitP', 'NonGitG', 'NGO', 'NGP'))
    const sub = join(ws, 'src', 'nested')
    mkdirSync(sub, { recursive: true })
    const { out } = callHook(sub, { hook_event_name: 'SessionStart', session_id: 's04', source: 'startup' }, pd)
    assert.equal(out, readCommitments(sub))
    assert.match(out, /NonGitG/)
    assert.doesNotMatch(out, /Active Scrum track:/)
  })

  await t.test('S47-05 (T-08a): flat 2-track Monorepo emits neutral cards with no fake root & zero Goal/DoD leak', () => {
    const repo = nextDir('r05')
    const pd = nextDir('pd05')
    wf(repo, 'apps/web/scrum/ProductBacklog.md', makePb('WebApp', 'WEB_SECRET_GOAL', 'WEB_OUTCOME', 'WEB_OUTPUT'))
    wf(repo, 'apps/api/scrum/ProductBacklog.md', makePb('ApiSvc', 'API_SECRET_GOAL', 'API_OUTCOME', 'API_OUTPUT'))
    gitInit(repo)
    const { out } = callHook(repo, { hook_event_name: 'SessionStart', session_id: 's05', source: 'startup' }, pd)
    assert.match(out, /- apps\/api｜ApiSvc/)
    assert.match(out, /- apps\/web｜WebApp/)
    assert.doesNotMatch(out, /- \.｜|- \.\n|WEB_SECRET_GOAL|API_SECRET_GOAL|WEB_OUTCOME|API_OUTPUT/)
  })

  await t.test('S47-06 (T-08b): single non-root sub-product emits neutral card & keeps non-Scrum chat silent', () => {
    const repo = nextDir('r06')
    const pd = nextDir('pd06')
    wf(repo, 'apps/web/scrum/ProductBacklog.md', makePb('OnlyChild', 'CHILD_GOAL_1', 'CO', 'CP'))
    gitInit(repo)
    const { out: ssOut } = callHook(repo, { hook_event_name: 'SessionStart', session_id: 's06', source: 'startup' }, pd)
    assert.match(ssOut, /- apps\/web｜OnlyChild/)
    assert.doesNotMatch(ssOut, /CHILD_GOAL_1/)
    const { out: upsOut } = callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's06', prompt: 'explain package.json' }, pd)
    assert.equal(upsOut, '')
  })

  // Shared parent-child fixture for S47-07..S47-15, S47-22..S47-25, S47-34..S47-38
  const pcRepo = nextDir('r_pc')
  const deceptiveHeading = '\n### 1.2 Product Strategy\n| Field | Value |\n| --- | --- |\n| Commitment | DECEPTIVE_STRATEGY_LEAK |\n'
  wf(pcRepo, 'scrum/ProductBacklog.md', makePb('RootWorkbench', 'ROOT_GOAL_9', 'ROOT_OUTC_9', 'ROOT_OUTP_9'))
  wf(pcRepo, 'scrum/sprint-12-root/SprintBacklog.md', makeSb('ROOT_SPRINT_GOAL', ['ROOT_RISK_1']))
  wf(pcRepo, 'plugins/sensor/scrum/ProductBacklog.md', makePb('SensorPlugin', 'SENSOR_GOAL_9', 'SENSOR_OUTC_9', 'SENSOR_OUTP_9'))
  wf(pcRepo, 'plugins/viewer/scrum/ProductBacklog.md', makePb('<placeholder>', 'VIEWER_GOAL_9', 'VIEWER_OUTC_9', 'VIEWER_OUTP_9', deceptiveHeading))
  wf(pcRepo, 'plugins/blank-zh/scrum/ProductBacklog.md', makeZhPb('<待填>', '<待填>', '<待填>', '<待填>'))
  wf(pcRepo, 'plugins/blank-en/scrum/ProductBacklog.md', makePb('<tbd>', '<tbd>', '<tbd>', '<tbd>'))
  gitInit(pcRepo)

  await t.test('S47-07 (T-09a): narrow card parser rejects deceptive Product Strategy heading & renders placeholder as bare path', () => {
    const pd = nextDir('pd07')
    const { out } = callHook(pcRepo, { hook_event_name: 'SessionStart', session_id: 's07', source: 'startup' }, pd)
    assert.match(out, /- \.｜RootWorkbench/)
    assert.match(out, /- plugins\/sensor｜SensorPlugin/)
    assert.match(out, /- plugins\/viewer\n/)
    assert.doesNotMatch(out, /ROOT_GOAL_9|ROOT_OUTC_9|SENSOR_GOAL_9|VIEWER_GOAL_9|DECEPTIVE_STRATEGY_LEAK|ROOT_SPRINT_GOAL/)
  })

  await t.test('S47-08 (T-09b): Lane 1 slash role command locks child track with zero parent leak & qualified §1.3 pointer', () => {
    const pd = nextDir('pd08')
    const { out } = callHook(pcRepo, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's08',
      prompt: '/ideo-scrum:master plugins/sensor start planning',
    }, pd)
    assert.match(out, /Active Scrum track: plugins\/sensor/)
    assert.match(out, /SENSOR_GOAL_9/)
    assert.match(out, /plugins\/sensor\/scrum\/ProductBacklog\.md §1\.3/)
    assert.doesNotMatch(out, /RootWorkbench|ROOT_GOAL_9|ROOT_SPRINT_GOAL/)
  })

  await t.test('S47-09 (T-09c): mutating parent root ProductBacklog & SprintBacklog produces 0 B bleed across UPS, compact & SubagentStart', () => {
    const mRepo = nextDir('r09m')
    const pd = nextDir('pd09')
    wf(mRepo, 'scrum/ProductBacklog.md', makePb('RootWB', 'R9G', 'R9O', 'R9P'))
    wf(mRepo, 'scrum/sprint-01-r/SprintBacklog.md', makeSb('R9SG', ['R9R']))
    wf(mRepo, 'plugins/sensor/scrum/ProductBacklog.md', makePb('SensorP', 'S9G', 'S9O', 'S9P'))
    gitInit(mRepo)
    const fpPath = join(pd, 'ideo-scrum-commitments', 's09.fp')
    callHook(mRepo, { hook_event_name: 'UserPromptSubmit', session_id: 's09', prompt: '/ideo-scrum:master plugins/sensor' }, pd)
    const fpBefore = readFileSync(fpPath, 'utf8')
    wf(mRepo, 'scrum/ProductBacklog.md', makePb('RootWBMutated', 'R9G_MUTATED', 'R9O_MUT', 'R9P_MUT'))
    wf(mRepo, 'scrum/sprint-01-r/SprintBacklog.md', makeSb('R9SG_MUTATED', ['R9R_MUT']))
    const { rawStdout } = callHook(mRepo, { hook_event_name: 'UserPromptSubmit', session_id: 's09', prompt: 'continue child work' }, pd)
    assert.equal(rawStdout, '')
    assert.equal(readFileSync(fpPath, 'utf8'), fpBefore)
    const { out: cmpOut } = callHook(mRepo, { hook_event_name: 'SessionStart', session_id: 's09', source: 'compact' }, pd)
    assert.match(cmpOut, /S9G/)
    assert.doesNotMatch(cmpOut, /RootWB|R9G|R9SG|R9O|R9P/)
    const { out: subOut } = callHook(mRepo, { hook_event_name: 'SubagentStart', session_id: 's09', agent_id: 'ag09', agent_type: 'claude' }, pd)
    assert.match(JSON.parse(subOut).hookSpecificOutput.additionalContext, /S9G/)
    assert.doesNotMatch(subOut, /RootWB|R9G|R9SG/)
  })

  await t.test('S47-10: Lane 2 natural-language PreToolUse/PostToolUse(Skill) locks track & syncs .fp against double injection', () => {
    const pd = nextDir('pd10')
    const { out: denyMissing } = callHook(pcRepo, {
      hook_event_name: 'PreToolUse',
      session_id: 's10',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: '' },
    }, pd)
    assert.equal(JSON.parse(denyMissing).hookSpecificOutput.permissionDecision, 'deny')

    const { out: allowValid } = callHook(pcRepo, {
      hook_event_name: 'PreToolUse',
      session_id: 's10',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: 'plugins/sensor' },
    }, pd)
    assert.equal(allowValid, '')

    const { out: postOut } = callHook(pcRepo, {
      hook_event_name: 'PostToolUse',
      session_id: 's10',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: 'plugins/sensor' },
    }, pd)
    const parsedPost = JSON.parse(postOut)
    assert.equal(parsedPost.hookSpecificOutput.hookEventName, 'PostToolUse')
    assert.match(parsedPost.hookSpecificOutput.additionalContext, /SENSOR_GOAL_9/)

    const { out: nextUps } = callHook(pcRepo, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's10',
      prompt: 'next turn after Skill lock',
    }, pd)
    assert.equal(nextUps, '', '.fp sync must prevent duplicate injection on next UserPromptSubmit')
  })

  await t.test('S47-11: anti-bypass kernel gate blocks bare scrum-kernel/sprint-kernel while leaving ideo-kernel unlocked-free', () => {
    const pd = nextDir('pd11')
    const { out: ideoPre } = callHook(pcRepo, {
      hook_event_name: 'PreToolUse',
      session_id: 's11',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:ideo-kernel', args: '' },
    }, pd)
    assert.equal(ideoPre, '', 'standalone ideo-kernel must never be blocked when unlocked')

    for (const k of ['ideo-scrum:scrum-kernel', 'ideo-scrum:sprint-kernel']) {
      const { out: kDeny } = callHook(pcRepo, {
        hook_event_name: 'PreToolUse',
        session_id: 's11',
        tool_name: 'Skill',
        tool_input: { skill: k, args: '' },
      }, pd)
      assert.equal(JSON.parse(kDeny).hookSpecificOutput.permissionDecision, 'deny')
    }

    const { out: kPost } = callHook(pcRepo, {
      hook_event_name: 'PostToolUse',
      session_id: 's11',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:scrum-kernel', args: 'plugins/sensor' },
    }, pd)
    assert.match(JSON.parse(kPost).hookSpecificOutput.additionalContext, /SENSOR_GOAL_9/)
  })

  await t.test('S47-12 (T-10a): locked role switch without path, denied cross-track switch, 2x compact & resume persistence', () => {
    const pd = nextDir('pd12')
    callHook(pcRepo, { hook_event_name: 'UserPromptSubmit', session_id: 's12', prompt: '/ideo-scrum:master plugins/sensor' }, pd)
    assert.equal(callHook(pcRepo, {
      hook_event_name: 'PreToolUse',
      session_id: 's12',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: '' },
    }, pd).out, '')
    assert.equal(callHook(pcRepo, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's12',
      prompt: '/ideo-scrum:supporter',
    }, pd).out, '')

    const { out: denyCrossSkill } = callHook(pcRepo, {
      hook_event_name: 'PreToolUse',
      session_id: 's12',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: 'plugins/viewer' },
    }, pd)
    assert.equal(JSON.parse(denyCrossSkill).hookSpecificOutput.permissionDecision, 'deny')

    const { out: blockCrossSlash } = callHook(pcRepo, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's12',
      prompt: '/ideo-scrum:master plugins/viewer',
    }, pd)
    assert.equal(JSON.parse(blockCrossSlash).decision, 'block')

    for (const src of ['compact', 'compact', 'resume']) {
      const { out } = callHook(pcRepo, { hook_event_name: 'SessionStart', session_id: 's12', source: src }, pd)
      assert.match(out, /SENSOR_GOAL_9/)
      assert.doesNotMatch(out, /VIEWER_GOAL_9|ROOT_GOAL_9/)
    }
  })

  await t.test('S47-13 (T-10b): SessionStart(clear) deletes .track/.fp and returns neutral cards', () => {
    const pd = nextDir('pd13')
    callHook(pcRepo, { hook_event_name: 'UserPromptSubmit', session_id: 's13', prompt: '/ideo-scrum:master plugins/sensor' }, pd)
    assert.equal(existsSync(join(pd, 'ideo-scrum-commitments', 's13.track')), true)
    const { out: clearOut } = callHook(pcRepo, { hook_event_name: 'SessionStart', session_id: 's13', source: 'clear' }, pd)
    assert.equal(existsSync(join(pd, 'ideo-scrum-commitments', 's13.track')), false)
    assert.equal(existsSync(join(pd, 'ideo-scrum-commitments', 's13.fp')), false)
    assert.match(clearOut, /- plugins\/sensor｜SensorPlugin/)
    assert.doesNotMatch(clearOut, /SENSOR_GOAL_9/)
  })

  await t.test('S47-14 (T-10c + B-5): bilingual empty-skeleton lock confirmation & start_session hint (Chinese & English)', () => {
    const pd = nextDir('pd14')
    const { out: zhOut } = callHook(pcRepo, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's14-zh',
      prompt: '/ideo-scrum:master plugins/blank-zh',
    }, pd)
    assert.match(zhOut, /当前 Scrum 轨道：plugins\/blank-zh/)
    assert.match(zhOut, /Active Scrum track: plugins\/blank-zh/)
    assert.match(zhOut, /尚未填写承诺条目/)

    const { out: enOut } = callHook(pcRepo, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's14-en',
      prompt: '/ideo-scrum:master plugins/blank-en',
    }, pd)
    assert.match(enOut, /Active Scrum track: plugins\/blank-en/)
    assert.match(enOut, /no commitments filled in product log yet/)
  })

  await t.test('S47-15 (T-10d): Sprint Goal & Risks lifecycle 0 -> 1 -> edit -> unchanged -> 0 on locked child track', () => {
    const repo = nextDir('r15')
    const pd = nextDir('pd15')
    wf(repo, 'scrum/ProductBacklog.md', makePb('R15', 'RG15', 'RO', 'RP'))
    wf(repo, 'plugins/sensor/scrum/ProductBacklog.md', makePb('S15', 'SG_PROD_15', 'SO', 'SP'))
    gitInit(repo)
    callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's15', prompt: '/ideo-scrum:master plugins/sensor' }, pd)
    const spDir = join(repo, 'plugins', 'sensor', 'scrum', 'sprint-06-demo')
    wf(repo, 'plugins/sensor/scrum/sprint-06-demo/SprintBacklog.md', makeSb('SPRINT_G1', ['RISK_A']))
    const { out: addOut } = callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's15', prompt: 'step 1' }, pd)
    assert.match(addOut, /SPRINT_G1/)
    assert.match(addOut, /RISK_A/)
    wf(repo, 'plugins/sensor/scrum/sprint-06-demo/SprintBacklog.md', makeSb('SPRINT_G2', ['RISK_A', 'RISK_B']))
    const { out: editOut } = callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's15', prompt: 'step 2' }, pd)
    assert.match(editOut, /SPRINT_G2/)
    assert.match(editOut, /RISK_B/)
    assert.equal(callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's15', prompt: 'step 3' }, pd).out, '')
    rmSync(spDir, { recursive: true, force: true })
    const { out: delOut } = callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's15', prompt: 'step 4' }, pd)
    assert.match(delOut, /SG_PROD_15/)
    assert.doesNotMatch(delOut, /SPRINT_G2|RISK_B/)
  })

  await t.test('S47-16 (T-11): mid-session EnterWorktree -> edit in worktree -> remove worktree -> back to main checkout', () => {
    const repo = nextDir('r16')
    const pd = nextDir('pd16')
    wf(repo, 'scrum/ProductBacklog.md', makePb('R16', 'RG16', 'RO', 'RP'))
    wf(repo, 'plugins/sensor/scrum/ProductBacklog.md', makePb('S16', 'SG16', 'SO', 'SP'))
    wf(repo, 'plugins/sensor/scrum/sprint-05-s/SprintBacklog.md', makeSb('MAIN_SPRINT_G', ['MR']))
    gitInit(repo)
    callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's16', prompt: '/ideo-scrum:developer plugins/sensor' }, pd)
    const wt = join(repo, '.claude', 'worktrees', 'wt-s16')
    addWorktree(repo, 'wt-s16', wt)
    wf(wt, 'plugins/sensor/scrum/sprint-05-s/SprintBacklog.md', makeSb('WORKTREE_SPRINT_G', ['WR']))
    const { out: wtOut } = callHook(wt, { hook_event_name: 'UserPromptSubmit', session_id: 's16', prompt: 'in worktree' }, pd)
    assert.match(wtOut, /WORKTREE_SPRINT_G/)
    const rmWt = spawnSync('git', ['worktree', 'remove', '--force', wt], { cwd: repo, encoding: 'utf8' })
    assert.equal(rmWt.status, 0, `git worktree remove failed: ${rmWt.stderr}`)
    if (existsSync(wt)) rmRetry(wt)
    assert.equal(existsSync(wt), false, 'worktree directory must be physically gone from disk')
    const { out: backOut } = callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's16', prompt: 'back in main' }, pd)
    assert.match(backOut, /MAIN_SPRINT_G/)
    assert.doesNotMatch(backOut, /不可用/)
  })

  await t.test('S47-17 (B-3): minimal whitelist environment (stripping OS/MSYSTEM) preserves common_git_dir across worktrees', () => {
    const repo = nextDir('r17')
    const pd = nextDir('pd17')
    wf(repo, 'scrum/ProductBacklog.md', makePb('R17', 'RG17', 'RO', 'RP'))
    wf(repo, 'plugins/sensor/scrum/ProductBacklog.md', makePb('S17', 'SG17_MINENV', 'SO', 'SP'))
    gitInit(repo)
    const wt = join(repo, '.claude', 'worktrees', 'wt-s17')
    addWorktree(repo, 'wt-s17', wt)

    const minEnv = cwd => {
      const e = {
        PATH: process.env.PATH,
        CLAUDE_PLUGIN_DATA: pd,
        CLAUDE_PROJECT_DIR: cwd,
      }
      if (process.env.SYSTEMROOT) e.SYSTEMROOT = process.env.SYSTEMROOT
      if (process.env.TMPDIR) e.TMPDIR = process.env.TMPDIR
      if (process.env.TEMP) e.TEMP = process.env.TEMP
      return e
    }
    // Lock in normal env, then resume inside worktree under stripped minimal env (without OS / MSYSTEM)
    callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's17', prompt: '/ideo-scrum:developer plugins/sensor' }, pd)
    const { out: minWtOut } = callHook(
      wt,
      { hook_event_name: 'SessionStart', session_id: 's17', source: 'compact' },
      pd,
      {},
      minEnv(wt),
    )
    assert.match(minWtOut, /SG17_MINENV/)
    assert.doesNotMatch(minWtOut, /不可用/)
  })

  await t.test('S47-18 (T-12a): Hard Invariant #3 — vanished locked track warns explicitly once with zero fallback to root', () => {
    const repo = nextDir('r18')
    const pd = nextDir('pd18')
    wf(repo, 'scrum/ProductBacklog.md', makePb('R18', 'ROOT_NEVER_FALLBACK', 'RO', 'RP'))
    wf(repo, 'plugins/sensor/scrum/ProductBacklog.md', makePb('S18', 'SG18', 'SO', 'SP'))
    gitInit(repo)
    callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's18', prompt: '/ideo-scrum:master plugins/sensor' }, pd)
    rmSync(join(repo, 'plugins', 'sensor', 'scrum', 'ProductBacklog.md'))
    const { out: postWarn } = callHook(repo, {
      hook_event_name: 'PostToolUse',
      session_id: 's18',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: '' },
    }, pd)
    assert.match(JSON.parse(postWarn).hookSpecificOutput.additionalContext, /不可用/)
    assert.doesNotMatch(postWarn, /ROOT_NEVER_FALLBACK/)
    const { out: dedupUps } = callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's18', prompt: 'hi' }, pd)
    assert.equal(dedupUps, '')
  })

  await t.test('S47-19: cross-repository session_id collision refuses silent fallback to foreign repo', () => {
    const repoA = nextDir('r19a')
    const repoB = nextDir('r19b')
    const pd = nextDir('pd19')
    wf(repoA, 'scrum/ProductBacklog.md', makePb('RA', 'RGA', 'RO', 'RP'))
    wf(repoA, 'plugins/sensor/scrum/ProductBacklog.md', makePb('SA', 'SGA', 'SO', 'SP'))
    gitInit(repoA)
    wf(repoB, 'scrum/ProductBacklog.md', makePb('RB', 'FOREIGN_ROOT_GOAL', 'RO', 'RP'))
    gitInit(repoB)
    callHook(repoA, { hook_event_name: 'UserPromptSubmit', session_id: 's19', prompt: '/ideo-scrum:master plugins/sensor' }, pd)
    const { out: foreignSs } = callHook(repoB, { hook_event_name: 'SessionStart', session_id: 's19', source: 'resume' }, pd)
    assert.match(foreignSs, /不可用/)
    assert.doesNotMatch(foreignSs, /FOREIGN_ROOT_GOAL/)
  })

  await t.test('S47-20 (T-12b): Hard Invariant #1 reverse transition — single-root session blocks switching to newly added sub-product', () => {
    const repo = nextDir('r20')
    const pd = nextDir('pd20')
    wf(repo, 'scrum/ProductBacklog.md', makePb('R20', 'RG20', 'RO', 'RP'))
    gitInit(repo)
    callHook(repo, { hook_event_name: 'SessionStart', session_id: 's20', source: 'startup' }, pd)
    wf(repo, 'plugins/added/scrum/ProductBacklog.md', makePb('AddedP', 'ADDED_G', 'AO', 'AP'))
    const { out: preDeny } = callHook(repo, {
      hook_event_name: 'PreToolUse',
      session_id: 's20',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: 'plugins/added' },
    }, pd)
    assert.equal(JSON.parse(preDeny).hookSpecificOutput.permissionDecision, 'deny')
    const { out: slashBlock } = callHook(repo, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's20',
      prompt: '/ideo-scrum:master plugins/added',
    }, pd)
    assert.equal(JSON.parse(slashBlock).decision, 'block')
    assert.equal(callHook(repo, {
      hook_event_name: 'PreToolUse',
      session_id: 's20',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: '' },
    }, pd).out, '')
  })

  await t.test('S47-21 (T-12c): Hard Invariant #2 — unwritable state_dir never declares false lock success', () => {
    const badPd = join(suiteRoot, 'pd21-regular-file')
    writeFileSync(badPd, 'not-a-directory', 'utf8')
    const { out: upsBlock } = callHook(pcRepo, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's21',
      prompt: '/ideo-scrum:master plugins/sensor',
    }, badPd)
    assert.equal(JSON.parse(upsBlock).decision, 'block')
    const { out: postWarn } = callHook(pcRepo, {
      hook_event_name: 'PostToolUse',
      session_id: 's21',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: 'plugins/sensor' },
    }, badPd)
    assert.match(JSON.parse(postWarn).hookSpecificOutput.additionalContext, /未锁轨/)
  })

  await t.test('S47-22 (T-13a): 6-way concurrent lock race achieves atomic winner, JSON block on every loser, zero root/loser leak & consistent .fp', async () => {
    const pd = nextDir('pd22')
    const sd = join(pd, 'ideo-scrum-commitments')
    const spawnRace = idx => new Promise((resolve, reject) => {
      const target = idx % 2 === 0 ? 'plugins/sensor' : 'plugins/viewer'
      const child = spawn('sh', [hookScript], {
        cwd: pcRepo,
        env: {
          ...process.env,
          CLAUDE_PLUGIN_DATA: pd,
          CLAUDE_PROJECT_DIR: pcRepo,
          IDEO_SCRUM_COMMITMENTS: '',
        },
      })
      let stdout = ''
      child.stdout.on('data', chunk => { stdout += chunk.toString('utf8') })
      child.on('error', reject)
      child.on('close', code => resolve({ code, target, stdout: stdout.replace(/\r\n/g, '\n').trim() }))
      child.stdin.end(JSON.stringify({
        hook_event_name: 'UserPromptSubmit',
        session_id: 's22-race',
        prompt: `/ideo-scrum:master ${target}`,
      }))
    })
    const results = await Promise.all([0, 1, 2, 3, 4, 5].map(spawnRace))
    for (const r of results) assert.equal(r.code, 0)
    assert.deepEqual(readdirSync(sd).filter(f => f.startsWith('.tmp.')), [], 'no temp lock files may remain')
    const lines = readFileSync(join(sd, 's22-race.track'), 'utf8').trim().split('\n')
    assert.equal(lines.length, 3)
    assert.match(lines[0], /^common_git_dir=.+$/)
    assert.match(lines[1], /^product_root=plugins\/(?:sensor|viewer)$/)
    assert.equal(lines[2], 'mode=multi')
    const winner = lines[1].slice('product_root='.length)
    const winnerGoal = winner === 'plugins/sensor' ? 'SENSOR_GOAL_9' : 'VIEWER_GOAL_9'
    const loserGoal = winner === 'plugins/sensor' ? 'VIEWER_GOAL_9' : 'SENSOR_GOAL_9'
    let sawWinnerCommitments = 0
    for (const r of results) {
      assert.doesNotMatch(r.stdout, /ROOT_GOAL_9|RootWorkbench|ROOT_SPRINT_GOAL/, 'zero root leak during concurrent lock race')
      assert.equal(r.stdout.includes(loserGoal), false, 'zero loser track commitment leak')
      if (r.target !== winner) {
        assert.ok(r.stdout.startsWith('{'), `every loser must emit JSON block, got: ${r.stdout}`)
        const parsed = JSON.parse(r.stdout)
        assert.equal(parsed.decision, 'block')
        assert.match(parsed.reason, new RegExp(winner.replace('/', '\\/')))
      } else {
        assert.ok(r.stdout.includes(winnerGoal), `winner-side participant must receive ${winnerGoal}`)
        sawWinnerCommitments++
      }
    }
    assert.equal(sawWinnerCommitments, 3)
    const fpText = readFileSync(join(sd, 's22-race.fp'), 'utf8')
    assert.ok(fpText.includes(winnerGoal))
    assert.equal(fpText.includes(loserGoal), false)
    assert.equal(callHook(pcRepo, { hook_event_name: 'UserPromptSubmit', session_id: 's22-race', prompt: 'after race' }, pd).out, '')
  })

  await t.test('S47-23 (T-13b): >200 .fp prune & >1000 .track prune with active mtime touch survival', () => {
    const pd = nextDir('pd23')
    const sd = join(pd, 'ideo-scrum-commitments')
    mkdirSync(sd, { recursive: true })
    const { out: initLock } = callHook(pcRepo, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 'active-desk',
      prompt: '/ideo-scrum:master plugins/sensor',
    }, pd)
    assert.match(initLock, /SENSOR_GOAL_9/)
    const baseSec = Math.floor(Date.now() / 1000) - 5000
    // Age active-desk.track oldest first, then verify read_track_lock refreshes its mtime before >1000 prune
    fs.utimesSync(join(sd, 'active-desk.track'), baseSec - 100, baseSec - 100)
    for (let i = 0; i < 1010; i++) {
      const id = String(i).padStart(4, '0')
      const tf = join(sd, `d${id}.track`)
      writeFileSync(tf, 'common_git_dir=x\nproduct_root=.\nmode=single\n')
      fs.utimesSync(tf, baseSec + i, baseSec + i)
      if (i < 235) {
        const ff = join(sd, `d${id}.fp`)
        writeFileSync(ff, 'fp')
        fs.utimesSync(ff, baseSec + i, baseSec + i)
      }
    }
    // Touch active-desk via locked UserPromptSubmit (read_track_lock refreshes mtime)
    assert.equal(callHook(pcRepo, { hook_event_name: 'UserPromptSubmit', session_id: 'active-desk', prompt: 'keepalive' }, pd).out, '')
    // Trigger both .fp (200) and .track (1000) pruning on startup + new lock creation
    callHook(pcRepo, { hook_event_name: 'SessionStart', session_id: 's23-new', source: 'startup' }, pd)
    const entriesAfterStartup = readdirSync(sd)
    assert.ok(entriesAfterStartup.includes('active-desk.track'), 'mtime-refreshed active .track must survive >1000 prune')
    assert.equal(entriesAfterStartup.includes('d0000.track'), false, 'oldest stale .track must be pruned')
    assert.ok(entriesAfterStartup.filter(f => f.endsWith('.fp')).length <= 200)
    assert.equal(entriesAfterStartup.filter(f => f.endsWith('.track')).length, 1000)
    // Creating one more .track via create_track_lock_once also prunes back to <= 1000 (R-11)
    callHook(pcRepo, { hook_event_name: 'UserPromptSubmit', session_id: 's23-create', prompt: '/ideo-scrum:master plugins/viewer' }, pd)
    const tracksAfterCreate = readdirSync(sd).filter(f => f.endsWith('.track'))
    assert.ok(tracksAfterCreate.includes('active-desk.track'))
    assert.ok(tracksAfterCreate.includes('s23-create.track'))
    assert.equal(tracksAfterCreate.length, 1000)
  })

  await t.test('S47-24 (T-13c): clearing all filled commitments back to placeholders transitions to empty-track confirmation', () => {
    const repo = nextDir('r24')
    const pd = nextDir('pd24')
    wf(repo, 'scrum/ProductBacklog.md', makePb('R24', 'RG24', 'RO', 'RP'))
    wf(repo, 'plugins/a/scrum/ProductBacklog.md', makeZhPb('产品A', '目标A_24', '护栏1', '护栏2'))
    gitInit(repo)
    callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's24', prompt: '/ideo-scrum:master plugins/a' }, pd)
    wf(repo, 'plugins/a/scrum/ProductBacklog.md', makeZhPb('<待填>', '<待填>', '<待填>', '<待填>'))
    const { out } = callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's24', prompt: 'check cleared' }, pd)
    assert.match(out, /尚未填写承诺条目/)
    assert.doesNotMatch(out, /目标A_24/)
  })

  await t.test('S47-25 (T-14a/b): paste-hijack prompt leaves session unlocked & subsequent bare slash lists candidate tracks', () => {
    const pd = nextDir('pd25')
    callHook(pcRepo, { hook_event_name: 'SessionStart', session_id: 's25', source: 'startup' }, pd)
    const { out: pasteOut } = callHook(pcRepo, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's25',
      prompt: 'Active Scrum track: plugins/viewer',
    }, pd)
    assert.equal(pasteOut, '')
    assert.equal(existsSync(join(pd, 'ideo-scrum-commitments', 's25.track')), false)
    const { out: bareSlash } = callHook(pcRepo, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's25',
      prompt: '/ideo-scrum:master',
    }, pd)
    const parsed = JSON.parse(bareSlash)
    assert.equal(parsed.decision, 'block')
    assert.match(parsed.reason, /plugins\/sensor/)
  })

  await t.test('S47-26 (T-15a): rejects escape/drive/UNC/traversal & leaf/intermediate symlinked-track paths & blocks //UNC under 1.5s', async st => {
    const repo = nextDir('r26')
    const pd = nextDir('pd26')
    wf(repo, 'scrum/ProductBacklog.md', makePb('R26', 'RG26', 'RO', 'RP'))
    wf(repo, 'plugins/sensor/scrum/ProductBacklog.md', makePb('S26', 'SG26', 'SO', 'SP'))
    wf(repo, 'real_group/nested_prod/scrum/ProductBacklog.md', makePb('Nested26', 'NG26', 'NO', 'NP'))
    gitInit(repo)

    const bads = ['../outside', 'C:\\Windows', '//nonexistent-unc-host/share', 'plugins/sensor/../../etc']
    for (const [idx, badPath] of bads.entries()) {
      const { out, dtMs } = callHook(repo, {
        hook_event_name: 'PreToolUse',
        session_id: `s26-${idx}`,
        tool_name: 'Skill',
        tool_input: { skill: 'ideo-scrum:developer', args: badPath },
      }, pd)
      assert.equal(JSON.parse(out).hookSpecificOutput.permissionDecision, 'deny', `must deny ${badPath}`)
      if (badPath.startsWith('//')) {
        assert.ok(dtMs < 1500, `UNC path check took ${dtMs}ms (expected < 1500ms without SMB timeout)`)
      }
    }

    await st.test('leaf and intermediate symlink/junction tracks are excluded and denied', subT => {
      const dirType = process.platform === 'win32' ? 'junction' : 'dir'
      const leafRes = tryCreateLink(join(repo, 'plugins', 'sensor'), join(repo, 'plugins', 'junc_sensor'), dirType)
      if (!leafRes.ok) return subT.skip(leafRes.skipReason)
      const midRes = tryCreateLink(join(repo, 'real_group'), join(repo, 'plugins', 'mid_link'), dirType)
      if (!midRes.ok) return subT.skip(midRes.skipReason)

      const { out: ssCard } = callHook(repo, { hook_event_name: 'SessionStart', session_id: 's26-card', source: 'startup' }, pd)
      assert.equal(ssCard.includes('junc_sensor'), false)
      assert.equal(ssCard.includes('mid_link'), false)

      for (const [i, lp] of ['plugins/junc_sensor', 'plugins/mid_link/nested_prod'].entries()) {
        const { out } = callHook(repo, {
          hook_event_name: 'PreToolUse',
          session_id: `s26-link-${i}`,
          tool_name: 'Skill',
          tool_input: { skill: 'ideo-scrum:developer', args: lp },
        }, pd)
        assert.equal(JSON.parse(out).hookSpecificOutput.permissionDecision, 'deny', `must deny symlinked path ${lp}`)
      }
    })
  })

  await t.test('S47-27 (B-2 + R-06): inner .git boundary (valid/malformed/symlink .git, scrum/.git & sprint-*/.git) hard-stops discovery & rendering', async st => {
    const outer = nextDir('r27_outer')
    const pd = nextDir('pd27')
    wf(outer, 'scrum/ProductBacklog.md', makePb('OuterP', 'OUTER_LEAK_GOAL', 'OO', 'OP'))
    wf(outer, 'plugins/sensor/scrum/ProductBacklog.md', makePb('OuterS', 'OUTER_S_GOAL', 'SO', 'SP'))
    wf(outer, 'plugins/sensor/scrum/sprint-01-real/SprintBacklog.md', makeSb('REAL_SPRINT_27', ['RR27']))
    wf(outer, 'plugins/sensor/scrum/sprint-02-gittrap/SprintBacklog.md', makeSb('TRAP_SPRINT_27', ['TR27']))
    wf(outer, 'plugins/scrum-git-trap/scrum/ProductBacklog.md', makePb('TrapTrack', 'TRAP_TRACK_GOAL', 'TO', 'TP'))
    gitInit(outer)
    // Plant inner .git inside plugins/scrum-git-trap/scrum/.git and plugins/sensor/scrum/sprint-02-gittrap/.git (R-06)
    writeFileSync(join(outer, 'plugins', 'scrum-git-trap', 'scrum', '.git'), 'gitdir: ../../../.git/modules/x\n', 'utf8')
    writeFileSync(join(outer, 'plugins', 'sensor', 'scrum', 'sprint-02-gittrap', '.git'), 'gitdir: ../../../../.git/modules/y\n', 'utf8')

    // Discovery must exclude plugins/scrum-git-trap; locking plugins/sensor must ignore sprint-02-gittrap and render REAL_SPRINT_27
    const { out: ssCards } = callHook(outer, { hook_event_name: 'SessionStart', session_id: 's27-cards', source: 'startup' }, pd)
    assert.equal(ssCards.includes('scrum-git-trap'), false, 'scrum/.git must disqualify track')
    const { out: denyScrumGit } = callHook(outer, {
      hook_event_name: 'PreToolUse',
      session_id: 's27-deny',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: 'plugins/scrum-git-trap' },
    }, pd)
    assert.equal(JSON.parse(denyScrumGit).hookSpecificOutput.permissionDecision, 'deny')

    const { out: sensorLock } = callHook(outer, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's27-sensor',
      prompt: '/ideo-scrum:master plugins/sensor',
    }, pd)
    assert.match(sensorLock, /REAL_SPRINT_27/, 'sprint-02-gittrap/.git must be excluded so single valid sprint renders')
    assert.doesNotMatch(sensorLock, /TRAP_SPRINT_27|2 Sprints are open/)

    // Planting scrum/.git on an already-locked track immediately invalidates the lock
    writeFileSync(join(outer, 'plugins', 'sensor', 'scrum', '.git'), 'corrupted\n', 'utf8')
    const { out: invOut } = callHook(outer, { hook_event_name: 'UserPromptSubmit', session_id: 's27-sensor', prompt: 'next' }, pd)
    assert.match(invOut, /不可用/)
    rmSync(join(outer, 'plugins', 'sensor', 'scrum', '.git'))

    // Non-git find_root_set must also reject <dir>/scrum/.git
    const nonGitTrap = nextDir('r27_nongit_trap')
    wf(nonGitTrap, 'scrum/ProductBacklog.md', makePb('NGTrap', 'NG_TRAP_GOAL', 'NO', 'NP'))
    writeFileSync(join(nonGitTrap, 'scrum', '.git'), 'gitdir: fake\n', 'utf8')
    assert.equal(callHook(nonGitTrap, { hook_event_name: 'SessionStart', session_id: 's27-ng', source: 'startup' }, pd).out, '')

    const innerBadFile = join(outer, 'vendor', 'bad-gitfile')
    mkdirSync(innerBadFile, { recursive: true })
    writeFileSync(join(innerBadFile, '.git'), 'corrupted-gitfile-without-gitdir\n', 'utf8')
    assert.equal(callHook(innerBadFile, { hook_event_name: 'SessionStart', session_id: 's27a', source: 'startup' }, pd).out, '')

    await st.test('symlink/junction inner .git hard-stops upward search', subT => {
      const externalTarget = nextDir('r27_ext_git_target')
      const innerLinkedGit = join(outer, 'vendor', 'linked-git')
      mkdirSync(innerLinkedGit, { recursive: true })
      const res = tryCreateLink(externalTarget, join(innerLinkedGit, '.git'), process.platform === 'win32' ? 'junction' : 'dir')
      if (!res.ok) return subT.skip(res.skipReason)
      const { out } = callHook(innerLinkedGit, { hook_event_name: 'SessionStart', session_id: 's27b', source: 'startup' }, pd)
      assert.equal(out, '', 'symlinked/junction inner .git must never leak outer Monorepo tracks')
    })
  })

  await t.test('S47-28 (T-15b/c/e): normalizes .\\plugins\\sensor\\, trailing /scrum suffix & CJK punctuation without space', () => {
    const pd = nextDir('pd28')
    const { out: backslashesOut } = callHook(pcRepo, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's28a',
      prompt: '/ideo-scrum:master .\\plugins\\sensor\\ start',
    }, pd)
    assert.match(backslashesOut, /SENSOR_GOAL_9/)

    const { out: cjkPunctOut } = callHook(pcRepo, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's28b',
      prompt: '/ideo-scrum:master plugins/sensor，开始规划',
    }, pd)
    assert.match(cjkPunctOut, /SENSOR_GOAL_9/)

    assert.equal(callHook(pcRepo, {
      hook_event_name: 'PreToolUse',
      session_id: 's28c',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: 'plugins/sensor/scrum' },
    }, pd).out, '')
    const { out: scrumSuffixPost } = callHook(pcRepo, {
      hook_event_name: 'PostToolUse',
      session_id: 's28c',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: 'plugins/sensor/scrum' },
    }, pd)
    assert.match(JSON.parse(scrumSuffixPost).hookSpecificOutput.additionalContext, /Active Scrum track: plugins\/sensor/)
  })

  await t.test('S47-29 (T-15d): track paths containing spaces lock cleanly via Skill args and quoted slash command', () => {
    const repo = nextDir('r29')
    const pd = nextDir('pd29')
    wf(repo, 'scrum/ProductBacklog.md', makePb('R29', 'RG29', 'RO', 'RP'))
    wf(repo, 'packages/Product A/scrum/ProductBacklog.md', makePb('SpacedProd', 'SPACED_GOAL_29', 'SO', 'SP'))
    gitInit(repo)

    assert.equal(callHook(repo, {
      hook_event_name: 'PreToolUse',
      session_id: 's29a',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: 'packages/Product A' },
    }, pd).out, '')
    const { out: postSpaced } = callHook(repo, {
      hook_event_name: 'PostToolUse',
      session_id: 's29a',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: 'packages/Product A' },
    }, pd)
    assert.match(JSON.parse(postSpaced).hookSpecificOutput.additionalContext, /SPACED_GOAL_29/)

    const { out: slashSpaced } = callHook(repo, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's29b',
      prompt: '/ideo-scrum:master "packages/Product A" plan sprint',
    }, pd)
    assert.match(slashSpaced, /SPACED_GOAL_29/)
  })

  await t.test('S47-30 (B-4): UTF-8 multi-byte CJK Product card truncation preserves code-point boundaries without replacement chars', () => {
    const repo = nextDir('r30')
    const pd = nextDir('pd30')
    const longCjk = '多产品单仓轨道隔离测试'.repeat(8) // 88 CJK chars = 264 UTF-8 bytes (> 90 B cap)
    wf(repo, 'apps/a/scrum/ProductBacklog.md', makeZhPb(longCjk, '目标A', '护栏A', '标准A'))
    wf(repo, 'apps/b/scrum/ProductBacklog.md', makeZhPb('产品B：' + '🚀🌟'.repeat(30), '目标B', '护栏B', '标准B'))
    gitInit(repo)
    const { out } = callHook(repo, { hook_event_name: 'SessionStart', session_id: 's30', source: 'startup' }, pd)
    assert.equal(out.isWellFormed(), true)
    assert.equal(out.includes('\uFFFD'), false, 'UTF-8 truncation must never split multi-byte sequences')
    assert.match(out, /- apps\/a｜多产品单仓轨道隔离测试.*\.\.\./)
    assert.match(out, /- apps\/b｜产品B：🚀🌟.*\.\.\./)
  })

  await t.test('S47-31 (T-16a): excludes 13 fixture/test/build/hidden directories while discovering untracked child products', () => {
    const repo = nextDir('r31')
    const pd = nextDir('pd31')
    wf(repo, 'scrum/ProductBacklog.md', makePb('R31', 'RG31', 'RO', 'RP'))
    wf(repo, 'plugins/real/scrum/ProductBacklog.md', makePb('RealP', 'REALG', 'RO2', 'RP2'))
    const excluded = [
      'fixtures/f1', 'testdata/t1', '__fixtures__/f2', 'tests/t2', 'test/t3',
      'spec/s1', 'e2e/e1', 'examples/app1', 'samples/s2', 'node_modules/pkg',
      'dist/d1', 'build/b1', '.hidden/h1',
    ]
    for (const ex of excluded) {
      wf(repo, `${ex}/scrum/ProductBacklog.md`, makePb(`Ex_${ex}`, `ExG_${ex}`, 'EO', 'EP'))
    }
    gitInit(repo)
    wf(repo, 'plugins/untracked_new/scrum/ProductBacklog.md', makePb('UntrackedP', 'UNT_G', 'UO', 'UP'))
    const { out } = callHook(repo, { hook_event_name: 'SessionStart', session_id: 's31', source: 'startup' }, pd)
    assert.match(out, /- plugins\/real｜RealP/)
    assert.match(out, /- plugins\/untracked_new｜UntrackedP/)
    for (const ex of excluded) {
      assert.equal(out.includes(ex), false, `excluded dir ${ex} must not appear in discovered tracks`)
    }
  })

  await t.test('S47-32 (T-16b): authoritative .ideo-scrum-tracks overrides default exclusions and blocks unlisted tracks', () => {
    const repo = nextDir('r32')
    const pd = nextDir('pd32')
    wf(repo, 'examples/app1/scrum/ProductBacklog.md', makePb('ExampleApp', 'EX_G', 'EO', 'EP'))
    wf(repo, 'plugins/real/scrum/ProductBacklog.md', makePb('RealP', 'REAL_G', 'RO', 'RP'))
    wf(repo, 'plugins/unlisted/scrum/ProductBacklog.md', makePb('UnlistedP', 'UNL_G', 'UO', 'UP'))
    wf(repo, '.ideo-scrum-tracks', '# explicit manifest\nexamples/app1\nplugins/real\n')
    gitInit(repo)
    const { out } = callHook(repo, { hook_event_name: 'SessionStart', session_id: 's32', source: 'startup' }, pd)
    assert.match(out, /- examples\/app1｜ExampleApp/)
    assert.match(out, /- plugins\/real｜RealP/)
    assert.equal(out.includes('plugins/unlisted'), false)
    const { out: denyUnlisted } = callHook(repo, {
      hook_event_name: 'PreToolUse',
      session_id: 's32',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: 'plugins/unlisted' },
    }, pd)
    assert.equal(JSON.parse(denyUnlisted).hookSpecificOutput.permissionDecision, 'deny')
  })

  await t.test('S47-33 (T-16c): malformed .ideo-scrum-tracks warns explicitly and never falls back to single-root fast path', () => {
    const repo = nextDir('r33')
    const pd = nextDir('pd33')
    wf(repo, 'scrum/ProductBacklog.md', makePb('Root33', 'SINGLE_FALLBACK_LEAK_33', 'RO', 'RP'))
    wf(repo, '.ideo-scrum-tracks', '.\nplugins/nonexistent_typo\n')
    gitInit(repo)
    const { out: c1 } = callHook(repo, { hook_event_name: 'SessionStart', session_id: 's33a', source: 'startup' }, pd)
    assert.match(c1, /无效路径/)
    assert.doesNotMatch(c1, /SINGLE_FALLBACK_LEAK_33/)

    wf(repo, '.ideo-scrum-tracks', 'plugins/only_typo\n')
    const { out: c2 } = callHook(repo, { hook_event_name: 'SessionStart', session_id: 's33b', source: 'startup' }, pd)
    assert.match(c2, /无效路径/)
    assert.doesNotMatch(c2, /SINGLE_FALLBACK_LEAK_33/)
  })

  await t.test('S47-35: subagent Skill calls (non-empty agent_id) never create or overwrite parent .track/.fp & cannot cross tracks in multi or single mode', () => {
    const pd = nextDir('pd35')
    // Unlocked parent: subagent PostToolUse(Skill) must not create parent .track
    callHook(pcRepo, {
      hook_event_name: 'PostToolUse',
      session_id: 's35-unlocked',
      agent_id: 'subagent-01',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: 'plugins/sensor' },
    }, pd)
    assert.equal(existsSync(join(pd, 'ideo-scrum-commitments', 's35-unlocked.track')), false)

    // Locked multi-track parent: subagent PreToolUse(Skill) denies cross-track args, PostToolUse leaves parent .track/.fp intact
    callHook(pcRepo, { hook_event_name: 'UserPromptSubmit', session_id: 's35-locked', prompt: '/ideo-scrum:master plugins/sensor' }, pd)
    const fpBefore = readFileSync(join(pd, 'ideo-scrum-commitments', 's35-locked.fp'), 'utf8')
    const { out: subDeny } = callHook(pcRepo, {
      hook_event_name: 'PreToolUse',
      session_id: 's35-locked',
      agent_id: 'subagent-02',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: 'plugins/viewer' },
    }, pd)
    assert.equal(JSON.parse(subDeny).hookSpecificOutput.permissionDecision, 'deny')
    callHook(pcRepo, {
      hook_event_name: 'PostToolUse',
      session_id: 's35-locked',
      agent_id: 'subagent-02',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: '' },
    }, pd)
    const fpAfter = readFileSync(join(pd, 'ideo-scrum-commitments', 's35-locked.fp'), 'utf8')
    assert.equal(fpAfter, fpBefore)

    // R-09: mode=single locked parent — subagent ALSO enforces mode=single (denies newly added eligible child track, allows natural prose)
    const singleRepo = nextDir('r35_single')
    wf(singleRepo, 'scrum/ProductBacklog.md', makePb('Single35', 'SG35', 'SO35', 'SP35'))
    gitInit(singleRepo)
    callHook(singleRepo, { hook_event_name: 'SessionStart', session_id: 's35-single', source: 'startup' }, pd)
    wf(singleRepo, 'plugins/added/scrum/ProductBacklog.md', makePb('Added35', 'AG35', 'AO35', 'AP35'))
    const { out: subSingleDeny } = callHook(singleRepo, {
      hook_event_name: 'PreToolUse',
      session_id: 's35-single',
      agent_id: 'subagent-single',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: 'plugins/added' },
    }, pd)
    assert.equal(JSON.parse(subSingleDeny).hookSpecificOutput.permissionDecision, 'deny')
    assert.equal(callHook(singleRepo, {
      hook_event_name: 'PreToolUse',
      session_id: 's35-single',
      agent_id: 'subagent-single',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: '继续做 PBI-141' },
    }, pd).out, '')
  })

  await t.test('S47-36: PreToolUse(start_session) stays silent when unlocked & guards locked sessions while allowing offer & none', () => {
    const pd = nextDir('pd36')
    // Unlocked non-Scrum session: zero interference on start_session
    assert.equal(callHook(pcRepo, {
      hook_event_name: 'PreToolUse',
      session_id: 's36-unlocked',
      tool_name: 'mcp__ccd_session__start_session',
      tool_input: { initiation: 'user_asked', title: 'Generic refactor', prompt: 'Refactor shared utils' },
    }, pd).out, '')

    // Locked multi-track session: offer without prompt/background & explicit none are allowed; missing directive is denied
    callHook(pcRepo, { hook_event_name: 'UserPromptSubmit', session_id: 's36', prompt: '/ideo-scrum:master plugins/sensor' }, pd)
    const { out: offerAllow } = callHook(pcRepo, {
      hook_event_name: 'PreToolUse',
      session_id: 's36',
      tool_name: 'mcp__ccd_session__start_session',
      tool_input: { initiation: 'offer', title: 'Split off CI check' },
    }, pd)
    assert.equal(offerAllow, '', 'offer card without prompt/background must never be blocked')

    const { out: noneAllow } = callHook(pcRepo, {
      hook_event_name: 'PreToolUse',
      session_id: 's36',
      tool_name: 'mcp__ccd_session__start_session',
      tool_input: { initiation: 'own_initiative', title: 'Helper', prompt: 'Audit docs.\nActive Scrum track: none' },
    }, pd)
    assert.equal(noneAllow, '')

    const { out: missingDeny } = callHook(pcRepo, {
      hook_event_name: 'PreToolUse',
      session_id: 's36',
      tool_name: 'mcp__ccd_session__start_session',
      tool_input: { initiation: 'user_asked', title: 'Dev', prompt: 'Run /ideo-scrum:developer on Sprint 47' },
    }, pd)
    assert.equal(JSON.parse(missingDeny).hookSpecificOutput.permissionDecision, 'deny')
  })

  await t.test('S47-37 (B-1): PreToolUse(start_session) when locked parses CJK & spaced tracks + trailing CJK punctuation & rejects mismatches', () => {
    const repo = nextDir('r37')
    const pd = nextDir('pd37')
    wf(repo, 'scrum/ProductBacklog.md', makePb('R37', 'RG37', 'RO', 'RP'))
    wf(repo, 'packages/工具包/scrum/ProductBacklog.md', makeZhPb('中文工具包', '中文目标37', '护栏1', '护栏2'))
    wf(repo, 'packages/Product A/scrum/ProductBacklog.md', makePb('ProdA', 'GA37', 'OA', 'PA'))
    gitInit(repo)

    // Lock to CJK directory track packages/工具包
    callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's37-cjk', prompt: '/ideo-scrum:master packages/工具包' }, pd)
    assert.equal(callHook(repo, {
      hook_event_name: 'PreToolUse',
      session_id: 's37-cjk',
      tool_name: 'mcp__ccd_session__start_session',
      tool_input: {
        initiation: 'user_asked',
        title: 'Dev CJK',
        prompt: '请推进冲刺（Active Scrum track: packages/工具包）。',
      },
    }, pd).out, '', 'CJK track followed by ） and 。 must be parsed cleanly via octal outside brackets')

    // Mismatched track & conflicting dual directives must be denied
    const { out: wrongDeny } = callHook(repo, {
      hook_event_name: 'PreToolUse',
      session_id: 's37-cjk',
      tool_name: 'mcp__ccd_session__start_session',
      tool_input: { initiation: 'user_asked', title: 'Wrong', prompt: 'Active Scrum track: .' },
    }, pd)
    assert.equal(JSON.parse(wrongDeny).hookSpecificOutput.permissionDecision, 'deny')

    const { out: dualDeny } = callHook(repo, {
      hook_event_name: 'PreToolUse',
      session_id: 's37-cjk',
      tool_name: 'mcp__ccd_session__start_session',
      tool_input: {
        initiation: 'user_asked',
        title: 'Dual',
        prompt: 'Active Scrum track: packages/工具包',
        background: 'Active Scrum track: none',
      },
    }, pd)
    assert.equal(JSON.parse(dualDeny).hookSpecificOutput.permissionDecision, 'deny')

    // Lock to spaced track packages/Product A and verify unquoted & quoted directive matching
    callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's37-sp', prompt: '/ideo-scrum:master "packages/Product A"' }, pd)
    assert.equal(callHook(repo, {
      hook_event_name: 'PreToolUse',
      session_id: 's37-sp',
      tool_name: 'mcp__ccd_session__start_session',
      tool_input: { initiation: 'user_asked', title: 'Spaced1', prompt: 'Active Scrum track: "packages/Product A"' },
    }, pd).out, '')
    assert.equal(callHook(repo, {
      hook_event_name: 'PreToolUse',
      session_id: 's37-sp',
      tool_name: 'mcp__ccd_session__start_session',
      tool_input: { initiation: 'user_asked', title: 'Spaced2', prompt: 'Active Scrum track: packages/Product A\nBuild slice 1.' },
    }, pd).out, '')
  })

  await t.test('S47-38 (T-17a + R-11): IDEO_SCRUM_COMMITMENTS=" off " & multiline " \\noff " silence all 5 events & preserve compact role hint', () => {
    const pd = nextDir('pd38')
    // Pre-lock s38-locked so SubagentStart and start_session would fire if not silenced by off
    callHook(pcRepo, { hook_event_name: 'UserPromptSubmit', session_id: 's38-locked', prompt: '/ideo-scrum:master plugins/sensor' }, pd)
    const tp = join(pd, 'tp38.jsonl')
    writeFileSync(tp, `${JSON.stringify({ type: 'user', message: { role: 'user', content: '<command-name>/ideo-scrum:master</command-name>' } })}\n`)
    for (const offVal of [' off \r', ' \noff ', '\t\r\noff\r\n ']) {
      assert.equal(callHook(pcRepo, { hook_event_name: 'SessionStart', session_id: 's38', source: 'startup' }, pd, { IDEO_SCRUM_COMMITMENTS: offVal }).rawStdout, '')
      assert.equal(callHook(pcRepo, { hook_event_name: 'UserPromptSubmit', session_id: 's38', prompt: '/ideo-scrum:master' }, pd, { IDEO_SCRUM_COMMITMENTS: offVal }).rawStdout, '')
      assert.equal(callHook(pcRepo, {
        hook_event_name: 'PreToolUse',
        session_id: 's38',
        tool_name: 'Skill',
        tool_input: { skill: 'ideo-scrum:developer', args: '' },
      }, pd, { IDEO_SCRUM_COMMITMENTS: offVal }).rawStdout, '')
      assert.equal(callHook(pcRepo, {
        hook_event_name: 'PreToolUse',
        session_id: 's38-locked',
        tool_name: 'mcp__ccd_session__start_session',
        tool_input: { initiation: 'user_asked', title: 'Off check', prompt: 'no directive needed when off' },
      }, pd, { IDEO_SCRUM_COMMITMENTS: offVal }).rawStdout, '')
      assert.equal(callHook(pcRepo, {
        hook_event_name: 'PostToolUse',
        session_id: 's38',
        tool_name: 'Skill',
        tool_input: { skill: 'ideo-scrum:developer', args: 'plugins/sensor' },
      }, pd, { IDEO_SCRUM_COMMITMENTS: offVal }).rawStdout, '')
      assert.equal(callHook(pcRepo, {
        hook_event_name: 'SubagentStart',
        session_id: 's38-locked',
        agent_id: 'ag38',
        agent_type: 'claude',
      }, pd, { IDEO_SCRUM_COMMITMENTS: offVal }).rawStdout, '')
    }
    const { out: cmpOut } = callHook(
      pcRepo,
      { hook_event_name: 'SessionStart', session_id: 's38-locked', source: 'compact', transcript_path: tp },
      pd,
      { IDEO_SCRUM_COMMITMENTS: ' \noff ' },
    )
    assert.match(cmpOut, /active role: master/)
    assert.doesNotMatch(cmpOut, /plugins\/sensor|SENSOR_GOAL_9/)
  })

  await t.test('S47-39 (T-17b + R-09): large Monorepo (1000+ directories) SessionStart < 10s & locked UPS + slash command O(depth) < 1.2s', () => {
    const repo = nextDir('r39')
    const pd = nextDir('pd39')
    wf(repo, 'scrum/ProductBacklog.md', makePb('LargeRoot', 'LRG', 'LO', 'LP') + '\n- item\n'.repeat(120))
    wf(repo, 'plugins/p1/scrum/ProductBacklog.md', makePb('LargeP1', 'LP1G', 'LO1', 'LP1P') + '\n- item\n'.repeat(120))
    wf(repo, 'plugins/p2/scrum/ProductBacklog.md', makePb('LargeP2', 'LP2G', 'LO2', 'LP2P'))
    for (let i = 0; i < 40; i++) {
      for (let j = 0; j < 25; j++) {
        mkdirSync(join(repo, 'src', `m${String(i).padStart(2, '0')}`, `s${String(j).padStart(2, '0')}`), { recursive: true })
      }
    }
    gitInit(repo)
    const { out: ssOut, dtMs: ssMs } = callHook(repo, { hook_event_name: 'SessionStart', session_id: 's39', source: 'startup' }, pd)
    assert.match(ssOut, /- plugins\/p1｜LargeP1/)
    assert.ok(ssMs < 10000, `SessionStart took ${ssMs}ms (expected < 10000ms)`)
    callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's39', prompt: '/ideo-scrum:master plugins/p1' }, pd)
    const { out: upsOut, dtMs: upsMs } = callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's39', prompt: 'fast path' }, pd)
    assert.equal(upsOut, '')
    assert.ok(upsMs < 1200, `locked UserPromptSubmit took ${upsMs}ms (expected O(depth) < 1200ms)`)
    const { out: slashOut, dtMs: slashMs } = callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's39', prompt: '/ideo-scrum:master 继续推进' }, pd)
    assert.equal(slashOut, '')
    assert.ok(slashMs < 1200, `locked slash UserPromptSubmit took ${slashMs}ms (expected O(depth) zero-BFS < 1200ms)`)
  })

  await t.test('S47-40 (R-01): 0-byte or partial .track race file fails closed across UPS, PreToolUse & PostToolUse with zero root leak', () => {
    const pd = nextDir('pd40')
    const sd = join(pd, 'ideo-scrum-commitments')
    mkdirSync(sd, { recursive: true })
    for (const [idx, corrupted] of ['', 'common_git_dir=only_one_line\n', 'common_git_dir=x\nproduct_root=\nmode=multi\n'].entries()) {
      const sid = `s40-${idx}`
      writeFileSync(join(sd, `${sid}.track`), corrupted, 'utf8')
      const { out: upsOut } = callHook(pcRepo, {
        hook_event_name: 'UserPromptSubmit',
        session_id: sid,
        prompt: '/ideo-scrum:master plugins/sensor',
      }, pd)
      assert.equal(JSON.parse(upsOut).decision, 'block')
      assert.doesNotMatch(upsOut, /ROOT_GOAL_9|SENSOR_GOAL_9/)

      const { out: postOut } = callHook(pcRepo, {
        hook_event_name: 'PostToolUse',
        session_id: sid,
        tool_name: 'Skill',
        tool_input: { skill: 'ideo-scrum:developer', args: 'plugins/sensor' },
      }, pd)
      const parsedPost = JSON.parse(postOut)
      assert.equal(parsedPost.decision, 'block')
      assert.doesNotMatch(postOut, /ROOT_GOAL_9|SENSOR_GOAL_9/)
    }
  })

  await t.test('S47-41 (R-02): $hook_cwd takes priority over process cwd & locked Git session never falls back to non-Git or broken-.git root', () => {
    const repoA = nextDir('r41a')
    const repoB = nextDir('r41b')
    const nonGit = nextDir('r41_nongit')
    const brokenGit = nextDir('r41_broken')
    const pd = nextDir('pd41')
    wf(repoA, 'scrum/ProductBacklog.md', makePb('RepoA', 'GOAL_REPO_A', 'OA', 'PA'))
    gitInit(repoA)
    wf(repoB, 'scrum/ProductBacklog.md', makePb('RepoB', 'GOAL_REPO_B', 'OB', 'PB'))
    wf(repoB, 'plugins/sensor/scrum/ProductBacklog.md', makePb('SensorB', 'GOAL_SENSOR_B', 'OSB', 'PSB'))
    gitInit(repoB)
    wf(nonGit, 'scrum/ProductBacklog.md', makePb('NonGitTrap', 'NONGIT_ROOT_LEAK_41', 'NO', 'NP'))
    wf(brokenGit, 'scrum/ProductBacklog.md', makePb('BrokenGitTrap', 'BROKEN_GIT_LEAK_41', 'BO', 'BP'))
    writeFileSync(join(brokenGit, '.git'), 'corrupted-gitfile\n', 'utf8')

    // Process cwd is repoA, but payload cwd ($hook_cwd) points to repoB: $hook_cwd must win!
    const { out: ssPriority } = callHook(repoA, {
      hook_event_name: 'SessionStart',
      session_id: 's41-cwd',
      source: 'startup',
      cwd: repoB,
    }, pd)
    assert.match(ssPriority, /plugins\/sensor｜SensorB/)
    assert.doesNotMatch(ssPriority, /GOAL_REPO_A/)

    // Lock s41-locked to repoB's plugins/sensor, then move into nonGit and brokenGit
    callHook(repoB, { hook_event_name: 'UserPromptSubmit', session_id: 's41-locked', prompt: '/ideo-scrum:master plugins/sensor' }, pd)
    for (const badDir of [nonGit, brokenGit]) {
      const { out: ssBad } = callHook(badDir, { hook_event_name: 'SessionStart', session_id: 's41-locked', source: 'compact' }, pd)
      assert.match(ssBad, /不可用/)
      assert.doesNotMatch(ssBad, /NONGIT_ROOT_LEAK_41|BROKEN_GIT_LEAK_41/)
      // Subsequent UserPromptSubmit deduplicates via .fp and never renders non-Git root
      assert.equal(callHook(badDir, { hook_event_name: 'UserPromptSubmit', session_id: 's41-locked', prompt: 'hi' }, pd).out, '')
      const { out: preBad } = callHook(badDir, {
        hook_event_name: 'PreToolUse',
        session_id: 's41-locked',
        tool_name: 'Skill',
        tool_input: { skill: 'ideo-scrum:developer', args: '' },
      }, pd)
      assert.equal(JSON.parse(preBad).hookSpecificOutput.permissionDecision, 'deny')
    }
  })

  await t.test('S47-42 (R-03): single-root implicit mode=single lock validates unwritable state_dir (lrc=1) and foreign/conflicting .track (lrc=2)', () => {
    const sRepo = nextDir('r42_single')
    wf(sRepo, 'scrum/ProductBacklog.md', makePb('Single42', 'SINGLE_42_GOAL', 'SO', 'SP'))
    gitInit(sRepo)

    // Unwritable state_dir (regular file at CLAUDE_PLUGIN_DATA)
    const badPd = join(suiteRoot, 'pd42-regular-file')
    writeFileSync(badPd, 'file-not-dir', 'utf8')
    assert.match(callHook(sRepo, { hook_event_name: 'SessionStart', session_id: 's42-bad', source: 'startup' }, badPd).out, /无法持久化写入/)
    assert.equal(JSON.parse(callHook(sRepo, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's42-bad',
      prompt: '/ideo-scrum:master',
    }, badPd).out).decision, 'block')
    assert.equal(JSON.parse(callHook(sRepo, {
      hook_event_name: 'PreToolUse',
      session_id: 's42-bad',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:master', args: '' },
    }, badPd).out).hookSpecificOutput.permissionDecision, 'deny')
    assert.equal(JSON.parse(callHook(sRepo, {
      hook_event_name: 'PostToolUse',
      session_id: 's42-bad',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:master', args: '' },
    }, badPd).out).decision, 'block')

    // Pre-existing 0-byte .track on single-root repo triggers lrc=2 corruption guard without leaking root commitments
    const pd2 = nextDir('pd42_ok')
    const sd2 = join(pd2, 'ideo-scrum-commitments')
    mkdirSync(sd2, { recursive: true })
    writeFileSync(join(sd2, 's42-corrupt.track'), '', 'utf8')
    const { out: ssCorrupt } = callHook(sRepo, { hook_event_name: 'SessionStart', session_id: 's42-corrupt', source: 'startup' }, pd2)
    assert.match(ssCorrupt, /损坏|未完成/)
    assert.doesNotMatch(ssCorrupt, /SINGLE_42_GOAL/)
  })

  await t.test('S47-43 (R-04): depth-6 uninspected directory sets scan_complete=0 (prevents false single-root & guides 0-track Scrum entry)', () => {
    // Case A: Root "." + depth-6 child track -> scan_complete=0 must emit neutral card, NOT implicit single-root!
    const repoWithRoot = nextDir('r43_with_root')
    const pdA = nextDir('pd43a')
    wf(repoWithRoot, 'scrum/ProductBacklog.md', makePb('Root43', 'ROOT_43_NO_FASTPATH', 'RO', 'RP'))
    wf(repoWithRoot, 'd1/d2/d3/d4/d5/d6/scrum/ProductBacklog.md', makePb('Deep43', 'DEEP_43_GOAL', 'DO', 'DP'))
    gitInit(repoWithRoot)
    const { out: cardA } = callHook(repoWithRoot, { hook_event_name: 'SessionStart', session_id: 's43a', source: 'startup' }, pdA)
    assert.match(cardA, /\.ideo-scrum-tracks/)
    assert.doesNotMatch(cardA, /ROOT_43_NO_FASTPATH/)
    assert.equal(existsSync(join(pdA, 'ideo-scrum-commitments', 's43a.track')), false)

    // Case B: 0 shallow tracks + depth-6 track -> bare Scrum entry gives explicit .ideo-scrum-tracks guidance; explicit deep path locks!
    const repoDeepOnly = nextDir('r43_deep_only')
    const pdB = nextDir('pd43b')
    wf(repoDeepOnly, 'd1/d2/d3/d4/d5/d6/scrum/ProductBacklog.md', makePb('OnlyDeep', 'ONLY_DEEP_GOAL_43', 'DO', 'DP'))
    gitInit(repoDeepOnly)
    const { out: bareUps } = callHook(repoDeepOnly, { hook_event_name: 'UserPromptSubmit', session_id: 's43b', prompt: '/ideo-scrum:master' }, pdB)
    const parsedBare = JSON.parse(bareUps)
    assert.equal(parsedBare.decision, 'block')
    assert.match(parsedBare.reason, /\.ideo-scrum-tracks/)
    const { out: barePre } = callHook(repoDeepOnly, {
      hook_event_name: 'PreToolUse',
      session_id: 's43b',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:master', args: '' },
    }, pdB)
    assert.equal(JSON.parse(barePre).hookSpecificOutput.permissionDecision, 'deny')

    // Explicitly passing the valid depth-6 path locks cleanly!
    const { out: deepLock } = callHook(repoDeepOnly, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's43b',
      prompt: '/ideo-scrum:master d1/d2/d3/d4/d5/d6',
    }, pdB)
    assert.match(deepLock, /ONLY_DEEP_GOAL_43/)
  })

  await t.test('S47-44 (R-05): empty, all-invalid, or symlinked .ideo-scrum-tracks blocks Scrum entrypoints while leaving normal chat free', async st => {
    const repo = nextDir('r44')
    const pd = nextDir('pd44')
    wf(repo, 'scrum/ProductBacklog.md', makePb('Root44', 'ROOT_44_SECRET', 'RO', 'RP'))
    gitInit(repo)

    for (const [idx, badManifest] of ['# empty manifest\n   \n', 'plugins/does_not_exist\n../escape\n'].entries()) {
      wf(repo, '.ideo-scrum-tracks', badManifest)
      const sid = `s44-${idx}`
      const { out: ssWarn } = callHook(repo, { hook_event_name: 'SessionStart', session_id: sid, source: 'startup' }, pd)
      assert.match(ssWarn, /\.ideo-scrum-tracks/)
      assert.doesNotMatch(ssWarn, /ROOT_44_SECRET/)
      // Ordinary chat remains unblocked so user/AI can fix .ideo-scrum-tracks
      assert.equal(callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: sid, prompt: 'fix .ideo-scrum-tracks' }, pd).out, '')
      // Scrum slash command, PreToolUse(Skill), and PostToolUse(Skill) are all rejected
      assert.equal(JSON.parse(callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: sid, prompt: '/ideo-scrum:master .' }, pd).out).decision, 'block')
      assert.equal(JSON.parse(callHook(repo, {
        hook_event_name: 'PreToolUse',
        session_id: sid,
        tool_name: 'Skill',
        tool_input: { skill: 'ideo-scrum:master', args: '.' },
      }, pd).out).hookSpecificOutput.permissionDecision, 'deny')
      assert.equal(JSON.parse(callHook(repo, {
        hook_event_name: 'PostToolUse',
        session_id: sid,
        tool_name: 'Skill',
        tool_input: { skill: 'ideo-scrum:master', args: '.' },
      }, pd).out).decision, 'block')
    }

    await st.test('symlinked .ideo-scrum-tracks blocks entry and invalidates existing lock', subT => {
      rmSync(join(repo, '.ideo-scrum-tracks'), { force: true })
      const extManifest = join(suiteRoot, 'ext-manifest-44.txt')
      writeFileSync(extManifest, '.\n', 'utf8')
      const res = tryCreateLink(extManifest, join(repo, '.ideo-scrum-tracks'), 'file')
      if (!res.ok) return subT.skip(res.skipReason)
      const { out: ssLink } = callHook(repo, { hook_event_name: 'SessionStart', session_id: 's44-link', source: 'startup' }, pd)
      assert.match(ssLink, /非可读普通文件/)
      assert.doesNotMatch(ssLink, /ROOT_44_SECRET/)
      assert.equal(JSON.parse(callHook(repo, {
        hook_event_name: 'PreToolUse',
        session_id: 's44-link',
        tool_name: 'Skill',
        tool_input: { skill: 'ideo-scrum:master', args: '.' },
      }, pd).out).hookSpecificOutput.permissionDecision, 'deny')
    })
  })

  await t.test('S47-45 (R-07 & R-08): vanished target on PostToolUse never steals root lock; locked PreToolUse/PostToolUse enforce liveness & .fp dedup', () => {
    const repo = nextDir('r45')
    const pd = nextDir('pd45')
    wf(repo, 'scrum/ProductBacklog.md', makePb('Root45', 'ROOT_45_NEVER_STEAL', 'RO', 'RP'))
    wf(repo, 'Product A/scrum/ProductBacklog.md', makePb('ProdA45', 'PRODA_45_GOAL', 'AO', 'AP'))
    gitInit(repo)

    // PreToolUse passes for "Product A", then "Product A" directory vanishes before PostToolUse
    assert.equal(callHook(repo, {
      hook_event_name: 'PreToolUse',
      session_id: 's45-vanish',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: 'Product A' },
    }, pd).out, '')
    rmRetry(join(repo, 'Product A'))
    const { out: postVanish } = callHook(repo, {
      hook_event_name: 'PostToolUse',
      session_id: 's45-vanish',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: 'Product A' },
    }, pd)
    const parsedVanish = JSON.parse(postVanish)
    assert.equal(parsedVanish.decision, 'block')
    assert.match(parsedVanish.reason, /保持未锁轨状态/)
    assert.doesNotMatch(postVanish, /ROOT_45_NEVER_STEAL/)
    assert.equal(existsSync(join(pd, 'ideo-scrum-commitments', 's45-vanish.track')), false, 'must NOT create root .track lock')
    // Duplicate PostToolUse with same vanished target is deduplicated via .fp
    assert.equal(callHook(repo, {
      hook_event_name: 'PostToolUse',
      session_id: 's45-vanish',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: 'Product A' },
    }, pd).out, '')

    // R-08: Already-locked session whose track vanishes -> PreToolUse(Skill) & PreToolUse(start_session Scrum) deny,
    // while offer card & Active Scrum track: none still pass, and PostToolUse deduplicates via .fp
    wf(repo, 'plugins/sub/scrum/ProductBacklog.md', makePb('Sub45', 'SUB_45_G', 'SO', 'SP'))
    callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's45-locked', prompt: '/ideo-scrum:master plugins/sub' }, pd)
    rmRetry(join(repo, 'plugins', 'sub'))

    assert.equal(JSON.parse(callHook(repo, {
      hook_event_name: 'PreToolUse',
      session_id: 's45-locked',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: '' },
    }, pd).out).hookSpecificOutput.permissionDecision, 'deny')
    assert.equal(JSON.parse(callHook(repo, {
      hook_event_name: 'PreToolUse',
      session_id: 's45-locked',
      tool_name: 'mcp__ccd_session__start_session',
      tool_input: { initiation: 'user_asked', title: 'Child', prompt: 'Active Scrum track: plugins/sub' },
    }, pd).out).hookSpecificOutput.permissionDecision, 'deny')
    assert.equal(callHook(repo, {
      hook_event_name: 'PreToolUse',
      session_id: 's45-locked',
      tool_name: 'mcp__ccd_session__start_session',
      tool_input: { initiation: 'offer', title: 'Offer card' },
    }, pd).out, '')
    assert.equal(callHook(repo, {
      hook_event_name: 'PreToolUse',
      session_id: 's45-locked',
      tool_name: 'mcp__ccd_session__start_session',
      tool_input: { initiation: 'own_initiative', title: 'Helper', prompt: 'Fix branch.\nActive Scrum track: none' },
    }, pd).out, '')

    const { out: postLocked1 } = callHook(repo, {
      hook_event_name: 'PostToolUse',
      session_id: 's45-locked',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: '' },
    }, pd)
    assert.match(JSON.parse(postLocked1).hookSpecificOutput.additionalContext, /不可用/)
    assert.equal(callHook(repo, {
      hook_event_name: 'PostToolUse',
      session_id: 's45-locked',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: '' },
    }, pd).out, '', '.fp must deduplicate repeated PostToolUse unavailable warning')
  })

  await t.test('S47-46 (R-09 single-root): mode=single passes natural-language Skill args & prose while blocking real newly added non-root tracks', () => {
    const repo = nextDir('r46')
    const pd = nextDir('pd46')
    wf(repo, 'scrum/ProductBacklog.md', makePb('Single46', 'SG46', 'SO', 'SP'))
    gitInit(repo)
    callHook(repo, { hook_event_name: 'SessionStart', session_id: 's46', source: 'startup' }, pd)

    for (const proseArg of ['继续做 PBI-141', '看下Why/What与CI/CD', 'Q: 待办']) {
      assert.equal(callHook(repo, {
        hook_event_name: 'PreToolUse',
        session_id: 's46',
        tool_name: 'Skill',
        tool_input: { skill: 'ideo-scrum:developer', args: proseArg },
      }, pd).out, '', `mode=single must pass natural-language args=${proseArg}`)
      assert.equal(callHook(repo, {
        hook_event_name: 'UserPromptSubmit',
        session_id: 's46',
        prompt: `/ideo-scrum:developer ${proseArg}`,
      }, pd).out, '')
    }

    // Add a real eligible spaced non-root track mid-session -> both Skill args and slash command block switching to it!
    wf(repo, 'packages/New Sub/scrum/ProductBacklog.md', makePb('NewSub', 'NSG46', 'NO', 'NP'))
    assert.equal(JSON.parse(callHook(repo, {
      hook_event_name: 'PreToolUse',
      session_id: 's46',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: 'packages/New Sub' },
    }, pd).out).hookSpecificOutput.permissionDecision, 'deny')
    assert.equal(JSON.parse(callHook(repo, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's46',
      prompt: '/ideo-scrum:master packages/New Sub',
    }, pd).out).decision, 'block')
  })

  await t.test('S47-47 (R-09 multi-track): locked session passes slash prose with / or : while blocking spaced sibling track packages/Product A', () => {
    const repo = nextDir('r47')
    const pd = nextDir('pd47')
    wf(repo, 'packages/Product/scrum/ProductBacklog.md', makePb('BaseProd', 'BASE_PROD_G47', 'BO', 'BP'))
    wf(repo, 'packages/Product A/scrum/ProductBacklog.md', makePb('SiblingA', 'SIBLING_A_G47', 'AO', 'AP'))
    gitInit(repo)

    callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's47', prompt: '/ideo-scrum:master packages/Product' }, pd)

    // Natural-language remarks containing /, leading /, or : must pass without false track-switch block
    for (const remark of ['看下Why/What', 'CI/CD挂了', '/compact刚跑完', 'Q: 待办', 'packages/Product 继续推进']) {
      assert.equal(callHook(repo, {
        hook_event_name: 'UserPromptSubmit',
        session_id: 's47',
        prompt: `/ideo-scrum:developer ${remark}`,
      }, pd).out, '', `locked slash must allow prose: ${remark}`)
    }
    assert.equal(callHook(repo, {
      hook_event_name: 'PreToolUse',
      session_id: 's47',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: '看下Why/What' },
    }, pd).out, '')

    // Sibling spaced track "packages/Product A" (both unquoted and quoted) MUST be caught before prefix "packages/Product"!
    for (const switchPrompt of [
      '/ideo-scrum:developer packages/Product A',
      '/ideo-scrum:developer "packages/Product A"',
      '/ideo-scrum:developer packages/Product A 开始施工',
      '/ideo-scrum:developer ../outside',
      '/ideo-scrum:developer .',
    ]) {
      const { out } = callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's47', prompt: switchPrompt }, pd)
      assert.equal(JSON.parse(out).decision, 'block', `must block track switch: ${switchPrompt}`)
    }
    assert.equal(JSON.parse(callHook(repo, {
      hook_event_name: 'PreToolUse',
      session_id: 's47',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: 'packages/Product A' },
    }, pd).out).hookSpecificOutput.permissionDecision, 'deny')
  })

  await t.test('S47-48 (R-10): PreToolUse(start_session) supports Markdown bold/italic/period/parens, catches CJK consecutive conflict & blocks turn-0 bare child slash', () => {
    const repo = nextDir('r48')
    const pd = nextDir('pd48')
    wf(repo, 'plugins/sensor/scrum/ProductBacklog.md', makePb('Sensor48', 'SG48', 'SO', 'SP'))
    wf(repo, 'plugins/viewer/scrum/ProductBacklog.md', makePb('Viewer48', 'VG48', 'VO', 'VP'))
    wf(repo, 'packages/Product A/scrum/ProductBacklog.md', makePb('ProdA48', 'AG48', 'AO', 'AP'))
    gitInit(repo)

    callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's48', prompt: '/ideo-scrum:master plugins/sensor' }, pd)

    for (const validBrief of [
      '- **Active Scrum track**: **plugins/sensor**',
      '*Active Scrum track*: _plugins/sensor_.',
      'Context: `Active Scrum track: plugins/sensor`.',
      'Active Scrum track: plugins/sensor. Proceed with slice 1.',
      'Helper session. Active Scrum track: none.',
      '/ideo-scrum:developer plugins/sensor 开始施工\nActive Scrum track: plugins/sensor',
    ]) {
      assert.equal(callHook(repo, {
        hook_event_name: 'PreToolUse',
        session_id: 's48',
        tool_name: 'mcp__ccd_session__start_session',
        tool_input: { initiation: 'user_asked', title: 'OK', prompt: validBrief },
      }, pd).out, '', `must allow valid Markdown brief: ${validBrief}`)
    }

    for (const invalidBrief of [
      'Active Scrum track: plugins/sensor，Active Scrum track: plugins/viewer',
      'Active Scrum track: ..',
      'Active Scrum track: plugins/..',
      '/ideo-scrum:developer\nActive Scrum track: plugins/sensor',
      '/ideo-scrum:developer 开始施工\nActive Scrum track: plugins/sensor',
    ]) {
      const { out } = callHook(repo, {
        hook_event_name: 'PreToolUse',
        session_id: 's48',
        tool_name: 'mcp__ccd_session__start_session',
        tool_input: { initiation: 'user_asked', title: 'Bad', prompt: invalidBrief },
      }, pd)
      assert.equal(JSON.parse(out).hookSpecificOutput.permissionDecision, 'deny', `must deny invalid brief: ${invalidBrief}`)
    }

    // Spaced track with parenthetical role note + quoted leading child slash command
    callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's48-sp', prompt: '/ideo-scrum:master "packages/Product A"' }, pd)
    assert.equal(callHook(repo, {
      hook_event_name: 'PreToolUse',
      session_id: 's48-sp',
      tool_name: 'mcp__ccd_session__start_session',
      tool_input: {
        initiation: 'user_asked',
        title: 'Spaced Dev',
        prompt: '/ideo-scrum:developer "packages/Product A" 执行第 4 章\nActive Scrum track: packages/Product A (Developer)',
      },
    }, pd).out, '')
  })

  await t.test('S47-49 (R-11): 1..3-space indented headings parse cleanly without ERE intervals & never leak indented 1.2 Product Goal into neutral card', () => {
    const repo = nextDir('r49')
    const pd = nextDir('pd49')
    wf(repo, 'apps/filled/scrum/ProductBacklog.md', [
      '# Product Backlog',
      '  ## 1. Product',
      '   ### 1.1 Product',
      '| Commitment | IndentedFilledApp: works cleanly. |',
      '| --- | --- |',
      '  ### 1.2 Product Goal',
      '| Commitment | INDENTED_FILLED_GOAL_49 |',
      '| --- | --- |',
      ' ### 1.3 Definition of Done',
      '**Output Done**',
      '| Guardrail | Standard |',
      '| --- | --- |',
      '| IndentedGuard49 | strict |',
    ].join('\n'))
    wf(repo, 'apps/placeholder/scrum/ProductBacklog.md', [
      '# Product Backlog',
      ' ## 1. Product',
      '   ### 1.1 Product',
      '| Commitment | <placeholder> |',
      '| --- | --- |',
      '  ### 1.2 Product Goal',
      '| Commitment | INDENTED_GOAL_MUST_NOT_LEAK_49 |',
      '| --- | --- |',
    ].join('\n'))
    gitInit(repo)

    const { out: ssCard } = callHook(repo, { hook_event_name: 'SessionStart', session_id: 's49', source: 'startup' }, pd)
    assert.match(ssCard, /- apps\/filled｜IndentedFilledApp: works cleanly\./)
    assert.match(ssCard, /- apps\/placeholder\n/)
    assert.doesNotMatch(ssCard, /INDENTED_GOAL_MUST_NOT_LEAK_49|INDENTED_FILLED_GOAL_49/)

    const { out: lockFilled } = callHook(repo, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's49',
      prompt: '/ideo-scrum:master apps/filled',
    }, pd)
    assert.match(lockFilled, /INDENTED_FILLED_GOAL_49/)
    assert.match(lockFilled, /IndentedGuard49/)
  })

  await t.test('S47-50 (R-12): quoted spaced example track, unquoted spaced slash lock, uninitialized safe dir hint & anti-guess card footer', () => {
    const repo = nextDir('r50')
    const pd = nextDir('pd50')
    wf(repo, 'packages/Product A/scrum/ProductBacklog.md', makePb('SpacedFirst', 'SPACED_FIRST_G50', 'AO', 'AP'))
    wf(repo, 'packages/Product B/scrum/ProductBacklog.md', makePb('SpacedSecond', 'SPACED_SECOND_G50', 'BO', 'BP'))
    mkdirSync(join(repo, 'packages', 'uninit-pkg'), { recursive: true })
    gitInit(repo)

    // Anti-guess footer in SessionStart neutral card
    const { out: ssCard } = callHook(repo, { hook_event_name: 'SessionStart', session_id: 's50', source: 'startup' }, pd)
    assert.match(ssCard, /切勿猜测锁轨/)
    assert.match(ssCard, /"packages\/Product A"/)

    // Bare slash command quotes spaced $__example_track
    const { out: bareBlock } = callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's50', prompt: '/ideo-scrum:master' }, pd)
    assert.match(JSON.parse(bareBlock).reason, /\/ideo-scrum:master "packages\/Product A"/)

    // Existing safe directory lacking scrum/ProductBacklog.md emits explicit initialization guidance
    const { out: uninitSlash } = callHook(repo, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's50',
      prompt: '/ideo-scrum:master packages/uninit-pkg',
    }, pd)
    assert.match(JSON.parse(uninitSlash).reason, /该目录尚无 packages\/uninit-pkg\/scrum\/ProductBacklog\.md，请先按模板创建产品日志后再锁轨/)

    const { out: uninitPre } = callHook(repo, {
      hook_event_name: 'PreToolUse',
      session_id: 's50',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:master', args: 'packages/uninit-pkg' },
    }, pd)
    assert.match(JSON.parse(uninitPre).hookSpecificOutput.permissionDecisionReason, /该目录尚无 packages\/uninit-pkg\/scrum\/ProductBacklog\.md/)

    // Unquoted spaced track path on unlocked slash command locks cleanly via longest-prefix matching!
    const { out: unquotedLock } = callHook(repo, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's50',
      prompt: '/ideo-scrum:master packages/Product A start planning',
    }, pd)
    assert.match(unquotedLock, /SPACED_FIRST_G50/)
  })

  await t.test('S47-51 (R-15a..d): corrupt .track fail-closed (incl. non-Git), find_root_set scrum/.git stop, vanished CJK single-seg .pending guard & trailing empty directive', () => {
    const pd = nextDir('pd51')
    const sd = join(pd, 'ideo-scrum-commitments')
    mkdirSync(sd, { recursive: true })

    // 1. R-15a: 0-byte .track fails closed across non-Git SessionStart/UserPromptSubmit AND PreToolUse/PostToolUse/SubagentStart
    const nonGit = nextDir('r51_nongit')
    wf(nonGit, 'scrum/ProductBacklog.md', makePb('NG51', 'NONGIT_CORRUPT_LEAK_51', 'NO', 'NP'))
    writeFileSync(join(sd, 's51-corrupt.track'), '', 'utf8')
    const { out: ngSs } = callHook(nonGit, { hook_event_name: 'SessionStart', session_id: 's51-corrupt', source: 'startup' }, pd)
    assert.match(ngSs, /损坏|未完成/)
    assert.doesNotMatch(ngSs, /NONGIT_CORRUPT_LEAK_51/)
    assert.equal(callHook(nonGit, { hook_event_name: 'UserPromptSubmit', session_id: 's51-corrupt', prompt: 'hello' }, pd).out, '', '.fp deduplicates corrupt warning')
    assert.equal(JSON.parse(callHook(nonGit, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's51-corrupt',
      prompt: '/ideo-scrum:master',
    }, pd).out).decision, 'block')
    assert.equal(JSON.parse(callHook(pcRepo, {
      hook_event_name: 'PreToolUse',
      session_id: 's51-corrupt',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:master', args: 'plugins/sensor' },
    }, pd).out).hookSpecificOutput.permissionDecision, 'deny')
    assert.equal(JSON.parse(callHook(pcRepo, {
      hook_event_name: 'PreToolUse',
      session_id: 's51-corrupt',
      tool_name: 'mcp__ccd_session__start_session',
      tool_input: { initiation: 'user_asked', title: 'Child', prompt: 'Active Scrum track: plugins/sensor' },
    }, pd).out).hookSpecificOutput.permissionDecision, 'deny')
    assert.equal(JSON.parse(callHook(pcRepo, {
      hook_event_name: 'PostToolUse',
      session_id: 's51-corrupt',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:master', args: 'plugins/sensor' },
    }, pd).out).decision, 'block')
    const { out: subCorrupt } = callHook(pcRepo, {
      hook_event_name: 'SubagentStart',
      session_id: 's51-corrupt',
      agent_id: 'ag51',
      agent_type: 'claude',
    }, pd)
    assert.match(JSON.parse(subCorrupt).hookSpecificOutput.additionalContext, /损坏|未完成/)

    // 2. R-15b: Non-Git find_root_set hard-stops at inner scrum/.git and never climbs to outer non-Git scrum/ProductBacklog.md
    const outerNg = nextDir('r51_outer_ng')
    wf(outerNg, 'scrum/ProductBacklog.md', makePb('OuterNG', 'OUTER_NONGIT_LEAK_51', 'OO', 'OP'))
    wf(outerNg, 'sub/scrum/ProductBacklog.md', makePb('InnerNG', 'INNER_NONGIT_51', 'IO', 'IP'))
    writeFileSync(join(outerNg, 'sub', 'scrum', '.git'), 'gitdir: fake\n', 'utf8')
    const innerDeep = join(outerNg, 'sub', 'deep')
    mkdirSync(innerDeep, { recursive: true })
    assert.equal(callHook(innerDeep, { hook_event_name: 'SessionStart', session_id: 's51-ngstop', source: 'startup' }, pd).out, '')
    assert.equal(callHook(innerDeep, { hook_event_name: 'UserPromptSubmit', session_id: 's51-ngstop', prompt: 'hi' }, pd).out, '')

    // 3. R-15c: Single-segment CJK track "产品甲" approved in PreToolUse then deleted before PostToolUse never steals root "." lock
    const cjkVanishRepo = nextDir('r51_cjk_vanish')
    wf(cjkVanishRepo, 'scrum/ProductBacklog.md', makePb('Root51', 'ROOT_51_NEVER_STEAL', 'RO', 'RP'))
    wf(cjkVanishRepo, '产品甲/scrum/ProductBacklog.md', makeZhPb('产品甲', '甲目标51', '护栏甲', '标准甲'))
    gitInit(cjkVanishRepo)
    assert.equal(callHook(cjkVanishRepo, {
      hook_event_name: 'PreToolUse',
      session_id: 's51-cjk',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: '产品甲' },
    }, pd).out, '')
    assert.equal(existsSync(join(sd, 's51-cjk.pending')), true)
    rmRetry(join(cjkVanishRepo, '产品甲'))
    const { out: postCjkVanish } = callHook(cjkVanishRepo, {
      hook_event_name: 'PostToolUse',
      session_id: 's51-cjk',
      tool_name: 'Skill',
      tool_input: { skill: 'ideo-scrum:developer', args: '产品甲' },
    }, pd)
    const parsedCjkVanish = JSON.parse(postCjkVanish)
    assert.equal(parsedCjkVanish.decision, 'block')
    assert.match(parsedCjkVanish.reason, /产品甲/)
    assert.doesNotMatch(postCjkVanish, /ROOT_51_NEVER_STEAL/)
    assert.equal(existsSync(join(sd, 's51-cjk.pending')), false, '.pending marker must be cleaned on PostToolUse')
    assert.equal(existsSync(join(sd, 's51-cjk.track')), false, 'must NOT create root .track lock')

    // 4. R-15d: trailing empty "Active Scrum track:" rejected, 0-track incomplete SessionStart card, mode=multi vs persist_single_root_lock & UPS .fp prune
    callHook(pcRepo, { hook_event_name: 'UserPromptSubmit', session_id: 's51-dir', prompt: '/ideo-scrum:master plugins/sensor' }, pd)
    for (const trailingEmpty of [
      'Active Scrum track: plugins/sensor\nActive Scrum track:',
      'Active Scrum track: plugins/sensor\nActive Scrum track: ""',
      'Active Scrum track: plugins/sensor，Active Scrum track: 。',
    ]) {
      const { out: denyEmpty } = callHook(pcRepo, {
        hook_event_name: 'PreToolUse',
        session_id: 's51-dir',
        tool_name: 'mcp__ccd_session__start_session',
        tool_input: { initiation: 'user_asked', title: 'EmptyTail', prompt: trailingEmpty },
      }, pd)
      assert.equal(JSON.parse(denyEmpty).hookSpecificOutput.permissionDecision, 'deny', `must deny trailing empty directive: ${trailingEmpty}`)
    }

    // 0-track depth-6 incomplete scan emits .ideo-scrum-tracks guidance on SessionStart too
    const deepZeroRepo = nextDir('r51_deep_zero')
    wf(deepZeroRepo, 'd1/d2/d3/d4/d5/d6/scrum/ProductBacklog.md', makePb('Deep51', 'DEEP_51_G', 'DO', 'DP'))
    gitInit(deepZeroRepo)
    const { out: ssDeepZero } = callHook(deepZeroRepo, { hook_event_name: 'SessionStart', session_id: 's51-deep0', source: 'startup' }, pd)
    assert.match(ssDeepZero, /\.ideo-scrum-tracks/)

    // Non-startup .fp write (via UserPromptSubmit) prunes .fp <= 200
    for (let i = 0; i < 210; i++) {
      writeFileSync(join(sd, `fp51-${i}.fp`), 'x', 'utf8')
    }
    callHook(pcRepo, { hook_event_name: 'UserPromptSubmit', session_id: 's51-fpprune', prompt: '/ideo-scrum:master plugins/viewer' }, pd)
    assert.ok(readdirSync(sd).filter(f => f.endsWith('.fp')).length <= 200)
  })

  await t.test('S48-01 (PBI-144..146): retained prototype-only scrum/ideo-*/ emits zero commitment noise across CC & DSH, MIT methods stay <= 50 LF lines, and two-tier Stakeholder cards preserve tool/name bounds', () => {
    const cleanRepo = nextDir('r48_clean')
    const cleanPd = nextDir('pd48_clean')
    const pbContent = makePb('ProtoKeepApp', 'PROTO_KEEP_GOAL_48', 'PK_OUT', 'PK_STD')
    wf(cleanRepo, 'scrum/ProductBacklog.md', pbContent)
    gitInit(cleanRepo)

    const repo = nextDir('r48_proto')
    const pd = nextDir('pd48_proto')
    wf(repo, 'scrum/ProductBacklog.md', pbContent)
    // Retained unapplied prototype after IdeoBacklog.md was deleted at closeout (containing commitment-shaped decoys)
    wf(repo, 'scrum/ideo-unapplied-ui/prototype/demo.md', [
      '# Retained Unapplied Prototype',
      '### 1.1 Product',
      '| Commitment | FAKE_PROTOTYPE_PRODUCT_LEAK |',
      '| --- | --- |',
      '### 1.1 Sprint Goal',
      '| Commitment | FAKE_PROTOTYPE_SPRINT_GOAL_LEAK |',
      '| --- | --- |',
    ].join('\n'))
    wf(repo, 'scrum/ideo-unapplied-ui/prototype/app.js', 'console.log("retained prototype")\n')
    gitInit(repo)

    // DSH commitments reader ignores prototype-only scrum/ideo-*/ cleanly and matches clean baseline byte-for-byte
    const cleanDshSnap = readCommitments(cleanRepo)
    const dshSnap = readCommitments(repo)
    assert.match(dshSnap, /PROTO_KEEP_GOAL_48/)
    assert.doesNotMatch(dshSnap, /FAKE_PROTOTYPE_|ideo-unapplied-ui/)
    assert.equal(dshSnap, cleanDshSnap, 'DSH commitments must match clean baseline byte-for-byte when prototype-only scrum/ideo-*/ exists')

    // CC commitments.sh single-root SessionStart & UserPromptSubmit match clean baseline byte-for-byte with empty stderr
    const cleanSs = callHook(cleanRepo, { hook_event_name: 'SessionStart', session_id: 's48-clean', source: 'startup' }, cleanPd)
    const protoSs = callHook(repo, { hook_event_name: 'SessionStart', session_id: 's48-proto', source: 'startup' }, pd)
    assert.match(protoSs.out, /PROTO_KEEP_GOAL_48/)
    assert.doesNotMatch(protoSs.out, /FAKE_PROTOTYPE_|ideo-unapplied-ui/)
    assert.equal(protoSs.rawStdout, cleanSs.rawStdout, 'CC commitments.sh stdout must match clean baseline byte-for-byte')
    assert.equal(protoSs.stderr, '')
    assert.equal(cleanSs.stderr, '')
    const protoUps = callHook(repo, { hook_event_name: 'UserPromptSubmit', session_id: 's48-proto', prompt: 'status check' }, pd)
    assert.equal(protoUps.rawStdout, '')
    assert.equal(protoUps.stderr, '')

    // MIT methods in ideo-kernel stay <= 50 LF lines
    for (const mitMethod of ['independent-solution-sketches.md', 'cross-domain-reference-scan.md', 'interaction-storyboard.md', 'scope-the-challenge.md']) {
      const mText = readFileSync(join(plugin, 'skills', 'ideo-kernel', 'methods', mitMethod), 'utf8').replaceAll('\r\n', '\n')
      const lineCount = mText.endsWith('\n') ? mText.slice(0, -1).split('\n').length : mText.split('\n').length
      assert.ok(lineCount <= 50, `${mitMethod} must stay <= 50 LF lines, got ${lineCount}`)
    }

    const parseAgentCard = relPath => {
      const txt = readFileSync(join(root, relPath), 'utf8').replaceAll('\r\n', '\n')
      const fmMatch = txt.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/)
      assert.ok(fmMatch, `${relPath} must start with YAML frontmatter`)
      const fm = {}
      for (const line of fmMatch[1].split('\n')) {
        const idx = line.indexOf(':')
        assert.ok(idx > 0, `${relPath} frontmatter line missing ':': ${line}`)
        fm[line.slice(0, idx).trim()] = line.slice(idx + 1).trim()
      }
      const splitSet = raw => {
        const items = (raw || '').split(',').map(s => s.trim()).filter(Boolean)
        const set = new Set(items)
        assert.equal(set.size, items.length, `${relPath} has duplicate tool entries in '${raw}'`)
        return [...set].sort()
      }
      return {
        name: fm.name,
        tools: splitSet(fm.tools),
        disallowedTools: splitSet(fm.disallowedTools),
        body: fmMatch[2],
      }
    }

    // Stakeholder is a full-permission evaluator; local role cards are retired in the archive slice.
    const stakeholderCard = parseAgentCard('plugins/ideo-scrum/agents/stakeholder.md')
    assert.equal(stakeholderCard.name, 'stakeholder')
    assert.deepEqual(stakeholderCard.tools, [])
    assert.deepEqual(stakeholderCard.disallowedTools, [])
    assert.match(stakeholderCard.body, /Keep the boundary/)
    for (const [relPath, expectedName] of [
      ['.claude/agents/veteran-user.md', 'veteran-user'],
      ['.claude/agents/first-time-user.md', 'first-time-user'],
    ]) {
      const card = parseAgentCard(relPath)
      assert.equal(card.name, expectedName)
      assert.deepEqual(card.tools, ['Bash', 'Glob', 'Grep', 'Read', 'Skill'], `${relPath} must enable Tier-2 Bash`)
      assert.deepEqual(card.disallowedTools, ['Agent', 'Edit', 'NotebookEdit', 'Write'], `${relPath} must bar Write/Edit/NotebookEdit/Agent`)
      assert.match(card.body, /第一档（只读审阅[\s\S]*?全程调用 `0` 次 `Bash`/)
      assert.match(card.body, /%TEMP%[\s\S]*\/tmp/)
      assert.match(card.body, /HOME`?\s*\/\s*`?USERPROFILE[\s\S]*GIT_CONFIG_GLOBAL[\s\S]*GIT_CONFIG_NOSYSTEM=1[\s\S]*隔离的应用／插件配置与数据目录/)
      assert.match(card.body, /建／删分支[\s\S]*\.git[\s\S]*(?:父会话|协调方|SM|Scrum Master)[\s\S]*git status --porcelain[\s\S]*HEAD/)
      assert.match(card.body, /严禁执行任何 `git push` 或 `gh` 命令/)
      assert.match(card.body, /严禁读取或改写[\s\S]*`~\/\.claude`[\s\S]*`~\/\.dsh`[\s\S]*junction[\s\S]*清理所建的 `%TEMP%` \/ `\$TMPDIR` \/ `\/tmp` 临时沙盒目录/)
      assert.match(card.body, /0 B/)
    }
  })
})
