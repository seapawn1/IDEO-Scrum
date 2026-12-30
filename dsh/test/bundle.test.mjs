import assert from 'node:assert/strict'
import { existsSync, readdirSync, readFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'
import { test } from 'node:test'
import * as dshIndexMod from '../src/index.js'
import {
  Config,
  createFallbackSchema,
  roles as exportedRoles,
} from '../src/index.js'
import {
  cpLen,
  DSH_CATALOG_MAX_LENGTH,
  DSH_COMPACT_DESCRIPTIONS,
  DSH_PRUNER_THRESHOLD_CP,
  normalizeCatalogDescription,
  renderDshSkillContent,
} from '../src/chunks.js'
import {
  canonical,
  catalogDescription,
  collectParts,
  kernels,
  legacySmRole,
  mount,
  plugin,
  reassembleChunks,
  retiredAdvisor,
  retiredCompanion,
  retiredRulesLayer,
  retiredSecondOpinion,
  retiredWiki,
  roles,
  root,
  simulatePruner,
  skillDirOf,
  skillFile,
  walkMd,
} from './helpers.mjs'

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
      assert.match(entry.content.slice(0, i), /The IDEO and Scrum kernels are already loaded below, in full and in that order/)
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

  // Semantic guardrails and zero-rules-layer reverse-reference sentinels on the 3 compact kernel descriptions
  assert.match(skills.get('ideo-kernel').description, /^Use when /)
  assert.match(skills.get('ideo-kernel').description, /Empathize, Define, Ideate, Prototype, Test/)
  assert.match(skills.get('ideo-kernel').description, /Does not itself summon Scrum\.$/)
  assert.match(skills.get('scrum-kernel').description, /^Use only when summoned/)
  assert.match(skills.get('scrum-kernel').description, /ProductBacklog\.md.*产品日志/)
  assert.match(skills.get('scrum-kernel').description, /answer normally without loading/)
  assert.match(skills.get('scrum-kernel').description, /not running a Sprint/)
  assert.match(skills.get('sprint-kernel').description, /^Use only when summoned/)
  assert.match(skills.get('sprint-kernel').description, /SprintBacklog\.md.*冲刺日志/)
  assert.match(skills.get('sprint-kernel').description, /answer normally without loading/)
  assert.match(skills.get('sprint-kernel').description, /no end date/)
  for (const kernelName of kernels) {
    const srcDesc = canonical(skillFile(kernelName)).description
    const compactDesc = skills.get(kernelName).description
    assert.equal(new RegExp(`Memory|${retiredWiki}|${retiredRulesLayer}`, 'i').test(srcDesc), false, `${kernelName} SKILL.md description must stay decoupled`)
    assert.equal(new RegExp(`Memory|${retiredWiki}|${retiredRulesLayer}`, 'i').test(compactDesc), false, `${kernelName} compact description must stay decoupled`)
  }

  // Every chunk of every model-invocable core kernel resolves all concrete relative resource links (.md/.html/.py/etc.) in <=2 parent hops
  const relRefRe = /(?:`|\]\()((?:\.\.\/)*(?:(?:methods|references|modes|events|assets|template|board|[a-z]+-kernel)\/[A-Za-z0-9._/-]+\.(?:md|html|py|sh|js|mjs|json|png|svg)))(?:`|#|\))/g
  let verifiedLinkCount = 0
  const verifiedLinks = new Set()
  for (const baseName of kernels) {
    for (const part of collectParts(skills, baseName)) {
      for (const m of part.content.matchAll(relRefRe)) {
        const rel = m[1]
        const parentHops = rel.split('/').filter(seg => seg === '..').length
        assert.ok(parentHops <= 2, `${part.name} relative link ${rel} exceeds 2 parent hops`)
        assert.equal(existsSync(join(part.resourceBase.path, rel)), true, `${part.name} relative link ${rel} must exist`)
        verifiedLinks.add(rel)
        verifiedLinkCount++
      }
    }
  }
  assert.ok(verifiedLinkCount >= 60, `expected >=60 concrete relative links across core kernel chunks, got ${verifiedLinkCount}`)
  assert.ok(verifiedLinks.has('../../board/scrum-board-server.py'), 'scrum-kernel must resolve ../../board/scrum-board-server.py')
  assert.ok(verifiedLinks.has('../../board/scrum-board-template.html'), 'scrum-kernel must resolve ../../board/scrum-board-template.html')

  // Every sub-document under skills/<kernel>/**/*.md resolves concrete relative links against its skill Base directory
  let verifiedSubdocLinkCount = 0
  for (const baseName of kernels) {
    const skillDir = skillDirOf(baseName)
    for (const mdPath of walkMd(skillDir)) {
      if (mdPath === join(skillDir, 'SKILL.md')) continue
      const text = readFileSync(mdPath, 'utf8')
      for (const m of text.matchAll(relRefRe)) {
        const rel = m[1]
        const parentHops = rel.split('/').filter(seg => seg === '..').length
        assert.ok(parentHops <= 2, `${mdPath} relative link ${rel} exceeds 2 parent hops`)
        assert.equal(existsSync(join(skillDir, rel)), true, `${mdPath} relative link ${rel} must exist relative to ${skillDir}`)
        verifiedSubdocLinkCount++
      }
    }
  }
  assert.ok(verifiedSubdocLinkCount >= 20, `expected >=20 concrete relative links across core skill sub-documents, got ${verifiedSubdocLinkCount}`)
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

test('single-plugin bundle, Config, Stakeholder wiring, icon and locale exports agree', async () => {
  const read = path => readFileSync(join(root, path))
  const manifest = JSON.parse(read('package.json'))
  const mainPluginJson = JSON.parse(read('plugins/ideo-scrum/.claude-plugin/plugin.json'))
  const marketplace = JSON.parse(read('.claude-plugin/marketplace.json'))
  assert.equal(manifest.version, mainPluginJson.version)
  assert.deepEqual(marketplace.plugins.map(p => [p.name, p.source]), [['ideo-scrum', './plugins/ideo-scrum']])
  assert.ok(!manifest.dependencies && !manifest.scripts)
  assert.equal(manifest.exports['.'], './dsh/src/index.js')
  const rootExportPath = join(root, manifest.exports['.'])
  assert.equal(existsSync(rootExportPath), true, 'package.json exports["."] target must exist on disk')
  const resolvedRootExport = await import(pathToFileURL(rootExportPath).href)
  assert.equal(resolvedRootExport.apply, dshIndexMod.apply, 'package.json exports["."] must resolve to dsh/src/index.js')
  assert.ok(!manifest.files.some(f => f.startsWith('raws')))
  assert.ok(manifest.files.includes('plugins/ideo-scrum/agents/'))
  assert.equal(manifest.files.some(f => f.includes(retiredCompanion)), false)
  assert.equal(dshIndexMod.name, 'ideo-scrum')
  assert.deepEqual(dshIndexMod.inject, ['skills', 'systemPrompt', 'workingDirectory'])
  assert.equal('volatile' in dshIndexMod, false)
  assert.equal('resolveRules' in dshIndexMod, false)
  assert.deepEqual(Config({}), {})

  // Standard Schema v1 (~standard.validate) contract on both exported Config and explicit createFallbackSchema()
  const fbSchema = createFallbackSchema()
  const fbEmptyConfig = fbSchema.object({})
  for (const [label, schemaFn] of [['exported Config', Config], ['fallback empty Config', fbEmptyConfig]]) {
    const std = schemaFn['~standard']
    assert.ok(std && typeof std === 'object', `${label} must expose Standard Schema v1 ~standard`)
    assert.equal(std.version, 1, `${label} ~standard.version must be 1`)
    assert.equal(typeof std.vendor, 'string')
    assert.deepEqual(std.validate(undefined), { value: {} })
    assert.deepEqual(std.validate({}), { value: {} })
    for (const badInput of ['not-an-object', [], 42]) {
      const badRes = std.validate(badInput)
      assert.ok(Array.isArray(badRes.issues) && badRes.issues.length > 0, `${label} must return issues for invalid input`)
      assert.equal('value' in badRes, false)
    }
  }
  const fbUnionConfig = fbSchema.object({
    mode: fbSchema.union([
      fbSchema.const('alpha').description('Alpha mode'),
      fbSchema.const('beta').description('Beta mode'),
    ]).default('alpha').description('Selection mode'),
  })
  assert.deepEqual(fbUnionConfig['~standard'].validate(undefined), { value: { mode: 'alpha' } })
  assert.deepEqual(fbUnionConfig['~standard'].validate({}), { value: { mode: 'alpha' } })
  assert.deepEqual(fbUnionConfig['~standard'].validate({ mode: 'beta' }), { value: { mode: 'beta' } })
  assert.equal(fbUnionConfig.toJSON().type, 'object')
  const badUnion = fbUnionConfig['~standard'].validate({ mode: 'gamma' })
  assert.ok(Array.isArray(badUnion.issues) && badUnion.issues.length > 0)
  assert.equal('value' in badUnion, false)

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
  assert.match(
    patchText,
    /- id: tool-bash\r?\n\s+name: '@deepseek-ai\/dsh-tool-bash'\r?\n\s+disabled: !!js "process\.platform === 'win32'"/,
    'tool-bash must be disabled on win32 and enabled on non-win32',
  )
  assert.match(
    patchText,
    /- id: tool-pwsh\r?\n\s+name: '@deepseek-ai\/dsh-tool-pwsh'\r?\n\s+disabled: !!js "process\.platform !== 'win32'"/,
    'tool-pwsh must be enabled on win32 and disabled on non-win32',
  )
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
      if (folder === 'template') {
        assert.doesNotMatch(text, /<!--/, `${rel} must carry zero HTML guidance comments`)
        const stripFences = s => s.replace(/^ {0,3}(`{3,}|~{3,})[^\n]*\n[\s\S]*?^ {0,3}\1[ \t]*$/gm, '')
        if (name === 'sprint-backlog-template.md') {
          const howSkeletonRe = /^(?:[ \t]*\n)*\|[ \t]*Done[ \t]*\|[ \t]*Slice[ \t]*\|[ \t]*Actionable Plan[ \t]*\|[ \t]*\n\|[ \t]*:---:[ \t]*\|[ \t]*---[ \t]*\|[ \t]*---[ \t]*\|[ \t]*\n(?:[ \t]*\n)+- \[ \] Gate \(How → Increment\)[ \t]*(?:\n[ \t]*)*$/
          const validateHowSec = sec => {
            if (typeof sec !== 'string' || /^ {0,3}(?:`{3,}|~{3,})/m.test(sec)) return false
            return howSkeletonRe.test(stripFences(sec))
          }
          const mHowSec = text.match(/^## How\b[^\n]*\n([\s\S]*?)(?=^## Increment\b)/m)
          assert.ok(
            mHowSec && validateHowSec(mHowSec[1]),
            'sprint-backlog-template.md ## How must carry pure 2-line 3-column | Done | Slice | Actionable Plan | skeleton directly above unchecked bare - [ ] Gate (How → Increment)',
          )
          const legacy2ColSample = '\n| ' + 'Slice | Actionable Plan |\n| --- | --- |\n\n- [ ] Gate (How → Increment)\n'
          const placeholderRowSample = '\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | <Slice> | <Plan> |\n\n- [ ] Gate (How → Increment)\n'
          const fencedSpoofSample = '\n```markdown\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n\n- [ ] Gate (How → Increment)\n```\n'
          const multilineCellSample = '\n|\nDone | Slice | Actionable Plan |\n| :---: | --- | --- |\n\n- [ ] Gate (How → Increment)\n'
          const preTableProseSample = '\nExtra prose.\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n\n- [ ] Gate (How → Increment)\n'
          const checkedGateSample = '\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n\n- [x] Gate (How → Increment)\n'
          const trailingTextGateSample = '\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n\n- [ ] Gate (How → Increment): Pending\n'
          assert.equal(validateHowSec(legacy2ColSample), false, '3-column How skeleton guard must reject legacy 2-column table')
          assert.equal(validateHowSec(placeholderRowSample), false, '3-column How skeleton guard must reject placeholder rows')
          assert.equal(validateHowSec(fencedSpoofSample), false, '3-column How skeleton guard must reject fenced spoof blocks')
          assert.equal(validateHowSec(multilineCellSample), false, '3-column How skeleton guard must reject multiline cell padding')
          assert.equal(validateHowSec(preTableProseSample), false, '3-column How skeleton guard must reject extra pre-Gate prose or tables')
          assert.equal(validateHowSec(checkedGateSample), false, '3-column How skeleton guard must reject pre-checked Gate')
          assert.equal(validateHowSec(trailingTextGateSample), false, '3-column How skeleton guard must reject Gate with trailing text')
          assert.match(
            text,
            /^## Why\n[\s\S]*?^### Sprint Goal\n[\s\S]*?^### Risk & Fear Questions\n[\s\S]*?^## Refinement\n\n- \[ \] Gate \(Refinement → What\)\n\n## What\n\n### Map\n[\s\S]*?^### HMW\n\n- \[ \] Gate \(What → How\)\n\n## How\n/m,
            'sprint-backlog-template.md must follow S1 unnumbered structure (Why without Gate -> Refinement -> What with Map & bare HMW -> How)',
          )
          const mWhySec = text.match(/^## Why\n([\s\S]*?)(?=^## Refinement\b)/m)
          assert.ok(mWhySec && !/Gate\s*\(/i.test(stripFences(mWhySec[1])), 'sprint-backlog-template.md ## Why must not contain a Gate')
          assert.match(
            text,
            /^## Increment\b[\s\S]*?^- \[ \] Gate \(Increment → Test\)$[\s\S]*?^## Test\b/m,
            'sprint-backlog-template.md must close ## Increment with bare unchecked - [ ] Gate (Increment → Test) before ## Test',
          )
          const sprintLines = stripFences(text).split('\n')
          const expectedSprintGates = [
            '- [ ] Gate (Refinement → What)',
            '- [ ] Gate (What → How)',
            '- [ ] Gate (How → Increment)',
            '- [ ] Gate (Increment → Test)',
            '- [ ] Gate (Test → Close)',
          ]
          for (const gLine of expectedSprintGates) {
            const count = sprintLines.filter(l => l === gLine).length
            assert.equal(count, 1, `sprint-backlog-template.md must contain exact bare unchecked '${gLine}' once (found ${count})`)
          }
          const sprintGateLike = sprintLines.filter(l => /Gate\s*\(/i.test(l))
          assert.equal(sprintGateLike.length, 5, `sprint-backlog-template.md must contain exactly 5 Gate lines (found ${sprintGateLike.length})`)
        }
        if (name === 'product-backlog-template.md') {
          const pbUnfenced = stripFences(text)
          assert.doesNotMatch(
            pbUnfenced,
            /^#{2,3}[ \t]+[1-9](?:\.[1-9])?(?:\.|[ \t]|、)/m,
            'product-backlog-template.md must carry zero numbered ##/### headings',
          )
          assert.match(
            pbUnfenced,
            /^# Product Backlog — <product>\n\n## Product\n\n### Product\n[\s\S]*?^### Product Goal\n[\s\S]*?^### Definition of Done\n\n\*\*Outcome Done\*\*\n\n\| Guardrail \| Signal \|\n\| --- \| --- \|\n\n\*\*Output Done\*\*\n\n\| Guardrail \| Standard \|\n\| --- \| --- \|\n\n## Context\n\n### Stakeholders\n[\s\S]*?^### Architecture\n[\s\S]*?^## Product Backlog Items\n\n### <ID>: <Title>\n/m,
            'product-backlog-template.md must follow unified unnumbered structure (Product -> Context -> Product Backlog Items)',
          )
        }
        if (name === 'ideo-backlog-template.md') {
          const ideoUnfenced = stripFences(text)
          assert.doesNotMatch(
            ideoUnfenced,
            /^#{2,3}[ \t]+[1-9](?:\.[1-9])?(?:\.|[ \t]|、)/m,
            'ideo-backlog-template.md must carry zero numbered ##/### headings',
          )
          assert.match(
            ideoUnfenced,
            /^# IDEO Backlog — <suffix>\n[\s\S]*?^## Empathize\n[\s\S]*?^## Define\n\n### Point of View\n[\s\S]*?\*\*We met\*\* <user>\. \*\*We were surprised to notice\*\* <observation>\. \*\*We wonder if this means\*\* <insight>\. \*\*It would be game-changing to\*\* <direction>\.\n\n### How Might We\n[\s\S]*?^## Ideate\n[\s\S]*?^## Prototype\n[\s\S]*?^## Test\n/m,
            'ideo-backlog-template.md must follow unified unnumbered five-mode structure preserving Bootleg POV frame',
          )
          const mIdeateSec = text.match(/^## Ideate\b[^\n]*\n([\s\S]*?)(?=^##? |(?![\s\S]))/m)
          assert.ok(mIdeateSec, 'ideo-backlog-template.md must carry ## Ideate')
          const ideateUnfenced = stripFences(mIdeateSec[1])
          const propMatches = [...ideateUnfenced.matchAll(/^### Proposal$/gm)]
          const mIdeateGate = /^- \[ \] Gate \(Ideate → <Next mode or Close>\)$/m.exec(ideateUnfenced)
          assert.ok(
            propMatches.length === 1 && mIdeateGate && propMatches[0].index < mIdeateGate.index,
            'ideo-backlog-template.md must carry standalone unnumbered ### Proposal under ## Ideate before bare unchecked - [ ] Gate (Ideate → <Next mode or Close>)',
          )
          const mProtoSec = text.match(/^## Prototype\b[^\n]*\n([\s\S]*?)(?=^##? |(?![\s\S]))/m)
          assert.ok(
            mProtoSec && /^- \[ \] Gate \(Prototype → <Next mode or Close>\)$/m.test(mProtoSec[1]),
            'ideo-backlog-template.md must close ## Prototype with bare unchecked - [ ] Gate (Prototype → <Next mode or Close>) before ## Test',
          )
          const ideoLines = stripFences(text).split('\n')
          const expectedIdeoGates = [
            '- [ ] Gate (Empathize → <Next mode or Close>)',
            '- [ ] Gate (Define → <Next mode or Close>)',
            '- [ ] Gate (Ideate → <Next mode or Close>)',
            '- [ ] Gate (Prototype → <Next mode or Close>)',
            '- [ ] Gate (Test → <Next mode or Close>)',
          ]
          for (const gLine of expectedIdeoGates) {
            const count = ideoLines.filter(l => l === gLine).length
            assert.equal(count, 1, `ideo-backlog-template.md must contain exact bare unchecked '${gLine}' once (found ${count})`)
          }
          const ideoGateLike = ideoLines.filter(l => /Gate\s*\(/i.test(l))
          assert.equal(ideoGateLike.length, 5, `ideo-backlog-template.md must contain exactly 5 Gate lines (found ${ideoGateLike.length})`)
        }
      }
    }
  }
  const hookLibFiles = readdirSync(join(plugin, 'hooks', 'lib'))
    .filter(name => name.endsWith('.sh'))
    .sort()
    .map(name => join(plugin, 'hooks', 'lib', name))
  const decoupledFiles = [
    ...roles.map(r => join(plugin, 'commands', `${r}.md`)),
    join(plugin, 'agents', 'stakeholder.md'),
    ...Object.values(moved).flat().map((name, index) => join(plugin, index < 3 ? 'template' : 'board', name)),
    join(plugin, 'hooks', 'hooks.json'),
    join(plugin, 'hooks', 'commitments.sh'),
    ...hookLibFiles,
    ...kernels.map(k => skillFile(k)),
  ]
  for (const file of decoupledFiles) assert.doesNotMatch(readFileSync(file, 'utf8'), new RegExp(`${retiredRulesLayer}|${retiredSecondOpinion}|${retiredCompanion}`, 'i'), `${file} must stay pure-core`)
})


test('S53-02: scripts/check_dsh.mjs aggregator imports the exact on-disk *.test.mjs set across dsh/test and scripts/hooks_test', () => {
  const aggregatorPath = join(root, 'scripts', 'check_dsh.mjs')
  const raw = readFileSync(aggregatorPath, 'utf8').replace(/\r\n/g, '\n')
  const nonCommentLines = raw
    .split('\n')
    .map(l => l.trim())
    .filter(l => l && !l.startsWith('//'))
  assert.ok(nonCommentLines.length > 0, 'scripts/check_dsh.mjs must import test modules')

  const imported = []
  for (const line of nonCommentLines) {
    const m = /^import\s+'([^']+)'$/.exec(line)
    assert.ok(m, `scripts/check_dsh.mjs must stay a pure static import aggregator (unexpected line: ${line})`)
    const resolved = fileURLToPath(new URL(m[1], pathToFileURL(aggregatorPath)))
    const rel = resolved.slice(root.length).replaceAll('\\', '/').replace(/^\//, '')
    imported.push(rel)
  }
  assert.equal(new Set(imported).size, imported.length, 'scripts/check_dsh.mjs must not duplicate imports')

  const scanDir = relDir => readdirSync(join(root, relDir))
    .filter(name => name.endsWith('.test.mjs'))
    .map(name => `${relDir}/${name}`)
  const onDisk = [...scanDir('dsh/test'), ...scanDir('scripts/hooks_test')].sort()
  assert.deepEqual([...imported].sort(), onDisk, 'scripts/check_dsh.mjs imports must match 100% of on-disk *.test.mjs files')

  for (const rel of onDisk) {
    const body = readFileSync(join(root, rel), 'utf8')
    const stripped = body.replace(
      /\/\*[\s\S]*?\*\/|\/\/[^\n]*|'(?:\\.|[^'\\])*'|"(?:\\.|[^"\\])*"|`(?:\\.|[^`\\])*`/g,
      m => (m.startsWith('/') ? ' ' : '""'),
    )
    assert.match(stripped, /\btest\(/, `${rel} must register at least one uncommented test()`)
  }
})

test('Sprint 56 (PBI-160, PBI-161, PBI-162): ideo-kernel trim/stage alignment, sprint-kernel budget/license boundary, and Stakeholder cold-start/call-chain guards', () => {
  const { skills, dispose } = mount()
  try {
    const ideoRaw = readFileSync(skillFile('ideo-kernel'), 'utf8')
    const sprintRaw = readFileSync(skillFile('sprint-kernel'), 'utf8')
    const ideoBody = canonical(skillFile('ideo-kernel')).content.replace(/\r\n?/g, '\n')
    const sprintBody = canonical(skillFile('sprint-kernel')).content.replace(/\r\n?/g, '\n')

    // Risk #3 hot-path & DSH chunk budget: ideo-kernel strictly shrinks (<18190 B / <16925 cp / <=3 chunks),
    // sprint-kernel stays <=2 chunks, and combined ideo+sprint bytes stay strictly below baseline (31267 B).
    assert.ok(Buffer.byteLength(ideoRaw, 'utf8') < 18190, `ideo-kernel bytes (${Buffer.byteLength(ideoRaw, 'utf8')}) must stay < 18190`)
    assert.ok(cpLen(ideoBody) < 16925, `ideo-kernel body cp (${cpLen(ideoBody)}) must stay < 16925`)
    assert.ok(collectParts(skills, 'ideo-kernel').length <= 3, 'ideo-kernel must stay <= 3 DSH chunks')
    assert.equal(collectParts(skills, 'sprint-kernel').length, 2, 'sprint-kernel must stay strictly 2 DSH chunks')
    assert.ok(
      Buffer.byteLength(ideoRaw, 'utf8') + Buffer.byteLength(sprintRaw, 'utf8') < 31267,
      `combined ideo+sprint bytes (${Buffer.byteLength(ideoRaw, 'utf8') + Buffer.byteLength(sprintRaw, 'utf8')}) must stay < 31267`,
    )

    // PBI-161: Use Protocol has exactly 2 rules, uniform body (no 38-vs-4 or Bootleg prose distinction below ## The Shared Toolbox),
    // while top > Source: / > License: retain exact d.school CC BY-NC-SA + MIT attribution.
    assert.match(ideoBody, /^> Source: Stanford d\.school \*Design Process Mini-Guide\*[\s\S]*?38 of 42 `methods\/`/m)
    assert.match(ideoBody, /^> License: d\.school 2010 material CC BY-NC-SA 3\.0 Unported, 2018 \*Bootleg\* CC BY-NC-SA 4\.0/m)
    const afterToolbox = ideoBody.slice(ideoBody.indexOf('## The Shared Toolbox'))
    assert.doesNotMatch(afterToolbox, /38 of 42|4 original|Bootleg `Cleaned Transcription`|CC BY-NC-SA/i)
    const useProto = ideoBody.match(/^## Use Protocol\n([\s\S]*?)(?=^## )/m)?.[1] ?? ''
    const protoItems = useProto.match(/^\d+\.\s+\*\*/gm) ?? []
    assert.equal(protoItems.length, 2, `ideo-kernel Use Protocol must have exactly 2 numbered rules (got ${protoItems.length})`)

    // PBI-161: 5 former Why methods aligned to Refinement + How Might We Questions aligned to What
    for (const [methodName, expectedStage] of [
      ['Interview for Empathy', 'Refinement'],
      ['Journey Map', 'Refinement, What'],
      ['Scope the Challenge', 'Refinement'],
      ['Why-How Laddering', 'Refinement, What'],
      ['Point of View', 'Refinement'],
      ['How Might We Questions', 'What'],
    ]) {
      const escaped = methodName.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
      assert.match(
        ideoBody,
        new RegExp(`^\\| ${escaped} \\| [^|]+ \\| ${expectedStage} \\|`, 'm'),
        `ideo-kernel Method Catalog must tag ${methodName} as ${expectedStage}`,
      )
    }

    // PBI-160: zero CC BY-NC-SA leak in sprint-kernel, <=50 LF lines in sprint-kernel/methods/*.md,
    // and dual-track HMW + anti-self-exemption + early Stakeholder cues present.
    assert.doesNotMatch(sprintRaw, /CC BY-NC-SA/i, 'sprint-kernel/SKILL.md must contain zero CC BY-NC-SA material')
    for (const mf of readdirSync(join(plugin, 'skills', 'sprint-kernel', 'methods')).filter(f => f.endsWith('.md'))) {
      const mText = readFileSync(join(plugin, 'skills', 'sprint-kernel', 'methods', mf), 'utf8')
      assert.doesNotMatch(mText, /CC BY-NC-SA/i, `sprint-kernel/methods/${mf} must contain zero CC BY-NC-SA`)
      const lfLines = mText.replace(/\r\n/g, '\n').replace(/\n$/, '').split('\n').length
      assert.ok(lfLines <= 50, `sprint-kernel/methods/${mf} (${lfLines} lines) must stay <= 50 LF lines`)
    }
    assert.match(sprintBody, /how-might-we-questions\.md/)
    assert.match(sprintBody, /may not self-exempt/i)
    assert.match(sprintBody, /skip on mechanical internal fixes/i)

    // PBI-162: stakeholder.md conditional kernel preload, formative vs formal Sprint Review boundary, intact # Identity,
    // plus master/developer Code of Conduct cues and DSH dynamic Stakeholder identity wording.
    const stakeholderText = readFileSync(join(plugin, 'agents', 'stakeholder.md'), 'utf8')
    assert.doesNotMatch(stakeholderText, /\*\*Load the kernels first\.\*\*/)
    assert.match(stakeholderText, /\*\*Load kernels only when needed\.\*\*[\s\S]*Skip loading/)
    assert.match(stakeholderText, /early or mid-Sprint formative consultations[\s\S]*Product Owner, Scrum Master, or Developers/i)
    assert.match(stakeholderText, /formal Sprint Review remains Product Owner- or Scrum Master-initiated/i)
    for (const cat of ['Customers', 'Users', 'Decision-makers', 'Legislators and policy makers', 'Financial sponsors', 'Subject matter experts', 'Governance', 'Non-human Stakeholders']) {
      assert.match(stakeholderText, new RegExp(`- \\*\\*${cat}\\*\\*`), `stakeholder.md # Identity must keep ${cat}`)
    }
    const masterText = readFileSync(join(plugin, 'commands', 'master.md'), 'utf8')
    const devText = readFileSync(join(plugin, 'commands', 'developer.md'), 'utf8')
    assert.match(masterText, /stakeholder.*fitted to the current question[\s\S]*mechanical internal fixes/i)
    assert.match(devText, /stakeholder.*fitted to the current question[\s\S]*mechanical internal fixes/i)
    const dshIndexText = readFileSync(join(root, 'dsh', 'src', 'index.js'), 'utf8')
    const cordisText = readFileSync(join(root, 'cordis.patch.yml'), 'utf8')
    assert.match(dshIndexText, /one specific identity fitted to the current question/i)
    assert.match(cordisText, /one specific identity fitted to the current question/i)
  } finally {
    dispose()
  }
})
