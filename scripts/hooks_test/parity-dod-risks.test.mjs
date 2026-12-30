import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { mkdtempSync, readFileSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { test } from 'node:test'
import { readCommitments } from '../../dsh/src/commitments.js'
import { fixture, legacySprintArchiveDir, plugin, root } from './helpers.mjs'

test('PBI-113: commitments.sh and dsh/commitments.js extract §1.3 DoD anchors, Sprint risks, multi-Sprint suppression & legacy archive boundaries identically', t => {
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
        ...envOverrides,
      },
    })
    assert.equal(res.status, 0, `commitments.sh must always exit 0 (stderr: ${res.stderr})`)
    return res.stdout.replace(/\r\n/g, '\n').replace(/\n$/, '')
  }

  const stateBase = mkdtempSync(join(tmpdir(), 'ideo-scrum-hook-state-'))
  t.after(() => rmSync(stateBase, { recursive: true, force: true }))

  // 1. Live repository parity (Chinese Outcome Done + Output Done guardrails + neutral DoD pointer)
  const liveJs = readCommitments(root)
  const liveSh = runHook(root, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 'live-repo')
  assert.equal(liveSh, liveJs)
  assert.match(liveJs, /Outcome Done：角色守规约、少靠口述；压缩重开与换端可续接/)
  assert.match(liveJs, /Output Done：源文忠实与授权合规；自足、无死链与旧值/)
  assert.match(liveJs, /（DoD 护栏的信号与标准细则见 scrum\/ProductBacklog\.md）/)
  assert.doesNotMatch(liveJs, /Outcome Done：信号|Output Done：标准|多项目日常按角色入口|第三方摘录忠实原版/)

  // 2. Bilingual, heading-subblock, single-table, escaped-pipe, legacy-header, Sprint Risks, template, and change-detection parity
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
    '| Guardrail | Signal |',
    '| :--- | :--- |',
    '| Zero-setup first run | A new user captures a note within 10s without reading docs |',
    '| Pipe \\| and\ttab safe | Escaped pipes and internal tabs stay intact while long signals stay out |',
    '#### Outcome Done',
    '| Guardrail | Signal |',
    '| --- | --- |',
    '| Duplicate table without blank line | Ignored because first table per subblock wins |',
    '#### Output Done',
    '| Guardrail | Standard |',
    '| --- | --- |',
    '| Offline & strict tests | All checks pass offline with zero network calls |',
    '| <unfilled placeholder> | Ignored |',
    '## 2. Context',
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
    '(See scrum/ProductBacklog.md for full DoD guardrail signals and standards.)',
  ].join('\n'))

  // UserPromptSubmit: unchanged DoD outputs nothing; modified DoD guardrail triggers re-injection
  assert.equal(runHook(dir, 'UserPromptSubmit', { CLAUDE_PLUGIN_DATA: stateBase }, 'en-sess'), '')
  put('scrum/ProductBacklog.md', enDoc.replace('Offline & strict tests', 'Offline, strict & deterministic'))
  const updatedJs = readCommitments(dir)
  assert.match(updatedJs, /Output Done: Offline, strict & deterministic/)
  assert.equal(runHook(dir, 'UserPromptSubmit', { CLAUDE_PLUGIN_DATA: stateBase }, 'en-sess'), updatedJs)
  assert.equal(runHook(dir, 'UserPromptSubmit', { CLAUDE_PLUGIN_DATA: stateBase }, 'en-sess'), '')

  // Unfilled product-backlog-template.md and sprint-backlog-template.md produce empty output on both hosts
  put('scrum/ProductBacklog.md', readFileSync(join(plugin, 'template', 'product-backlog-template.md'), 'utf8'))
  put('scrum/sprint-01-tpl/SprintBacklog.md', readFileSync(join(plugin, 'template', 'sprint-backlog-template.md'), 'utf8'))
  assert.equal(readCommitments(dir), '')
  assert.equal(runHook(dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 'tpl-sess'), '')
  rmSync(join(dir, 'scrum', 'sprint-01-tpl'), { recursive: true, force: true })

  // Legacy DoD headers — including retired Commitment/承诺 DoD headers (split literals keep grep at 0) — are rejected cleanly
  const oldHdrA = `| ${'Mea' + 'sure'} | ${'Sig' + 'nal'} |`
  const oldHdrB = `| ${'Dimen' + 'sion'} | ${'Stan' + 'dard'} |`
  const oldHdrZh = `| ${'度' + '量'} | ${'目标' + '信号'} |`
  const oldCommitEnA = `| ${'Commit' + 'ment'} | ${'Sig' + 'nal'} |`
  const oldCommitEnB = `| ${'Commit' + 'ment'} | ${'Stan' + 'dard'} |`
  const oldCommitZhA = `| ${'承' + '诺'} | ${'信' + '号'} |`
  const oldCommitZhB = `| ${'承' + '诺'} | ${'标' + '准'} |`
  put('scrum/ProductBacklog.md', [
    '### 1.1 Product',
    '| Commitment | Legacy project. |',
    '| --- | --- |',
    '### 1.3 Product DoD',
    '**Outcome Done**',
    oldHdrA,
    '| --- | --- |',
    '| Old row | Should be skipped without error |',
    oldCommitEnA,
    '| --- | --- |',
    '| Retired DoD Commitment row | Must be rejected after destructive Guardrail switch |',
    '**Output Done**',
    oldHdrB,
    '| --- | --- |',
    '| Old output | Also skipped |',
    oldCommitEnB,
    '| --- | --- |',
    '| Retired DoD Standard row | Rejected |',
    oldHdrZh,
    '| --- | --- |',
    '| 旧行 | 同样跳过 |',
    oldCommitZhA,
    '| --- | --- |',
    '| 旧承诺信号 | 破坏性切换后拒认 |',
    oldCommitZhB,
    '| --- | --- |',
    '| 旧承诺标准 | 破坏性切换后拒认 |',
  ].join('\n'))
  const legJs = readCommitments(dir)
  const legSh = runHook(dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 'leg-sess')
  assert.equal(legSh, legJs)
  assert.equal(legJs, "Commitments from this project's logs (verbatim):\nProduct: Legacy project.")

  // Sprint §1.2 Risk / 风险 extraction, dash/placeholder skipping (including Chinese ——), multi-sprint suppression, and 5-tier language fallback
  put('scrum/sprint-01-core/SprintBacklog.md', [
    '## 1. Why',
    '### 1.1 Sprint Goal',
    '| Commitment | Ship single-command note capture. |',
    '| --- | --- |',
    '### 1.2 Risk & Fear Questions',
    '| Note | Non-target table skipped |',
    '| --- | --- |',
    '| Ignored | Ignored |',
    '',
    '| Risk | Question |',
    '| --- | --- |',
    '| <placeholder> | Ignored |',
    '| — | Single em-dash skipped |',
    '| —— | Double Chinese em-dash skipped |',
    '| -- | ASCII dashes skipped |',
    '| – | En-dash skipped |',
    '',
    '| Risk | Question |',
    '| --- | --- |',
    '| Shell quoting mangles UTF-8 arguments | Does UTF-8 survive? |',
    '| Slow startup over 50ms | Is cold start under 50ms? |',
    '## 2. What',
    '### 1.2 Fake Risk',
    '| Risk | Question |',
    '| --- | --- |',
    '| Post-Ch1 risk leak | Must not leak |',
  ].join('\n'))
  const riskEnJs = readCommitments(dir)
  const riskEnSh = runHook(dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 'risk-en')
  assert.equal(riskEnSh, riskEnJs)
  assert.equal(riskEnJs, [
    "Commitments from this project's logs (verbatim):",
    'Product: Legacy project.',
    'Sprint Goal (sprint-01-core): Ship single-command note capture.',
    'Sprint Risks (sprint-01-core): Shell quoting mangles UTF-8 arguments; Slow startup over 50ms',
  ].join('\n'))
  assert.equal(runHook(dir, 'UserPromptSubmit', { CLAUDE_PLUGIN_DATA: stateBase }, 'risk-en'), '')

  // Multi-sprint suppresses both Sprint Goal and Sprint Risks; empty product + multi-sprint stays silent
  put('scrum/sprint-02-extra/SprintBacklog.md', '## 1. Why\n### 1.1 Sprint Goal\n| Commitment | Second sprint. |\n| --- | --- |\n### 1.2 Risks\n| Risk | Question |\n| --- | --- |\n| Concurrent edit | Conflict? |\n')
  const multiJs = readCommitments(dir)
  const multiSh = runHook(dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 'risk-multi')
  assert.equal(multiSh, multiJs)
  assert.equal(multiJs, "Commitments from this project's logs (verbatim):\nProduct: Legacy project.\n2 Sprints are open; see the board")
  put('scrum/ProductBacklog.md', readFileSync(join(plugin, 'template', 'product-backlog-template.md'), 'utf8'))
  assert.equal(readCommitments(dir), '')
  assert.equal(runHook(dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 'risk-multi-empty'), '')
  rmSync(join(dir, 'scrum', 'sprint-02-extra'), { recursive: true, force: true })

  // 5-tier Chinese language fallback: DoD-only (护栏) and Sprint-Risks-only (风险)
  put('scrum/sprint-01-core/SprintBacklog.md', '## 1. Why\n### 1.2 风险与恐惧\n| 风险 | 验证问题 |\n| --- | --- |\n| 仅填风险一 | 问题一？ |\n| —— | 跳过双破折号 |\n| 仅填风险二 | 问题二？ |\n')
  const onlyRiskZhJs = readCommitments(dir)
  const onlyRiskZhSh = runHook(dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 'only-risk-zh')
  assert.equal(onlyRiskZhSh, onlyRiskZhJs)
  assert.equal(onlyRiskZhJs, '本项目日志里的承诺（原文）：\n本期风险（sprint-01-core）：仅填风险一；仅填风险二')

  rmSync(join(dir, 'scrum', 'sprint-01-core'), { recursive: true, force: true })
  put('scrum/ProductBacklog.md', '## 1. 产品\n### 1.3 完成的定义\n**结果完成**\n| 护栏 | 信号 |\n| --- | --- |\n| 仅填护栏甲 | 信号甲 |\n| 仅填护栏乙 | 信号乙 |\n# 二、上下文\n| 承诺 | 不得越界 |\n')
  const onlyDodZhJs = readCommitments(dir)
  const onlyDodZhSh = runHook(dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 'only-dod-zh')
  assert.equal(onlyDodZhSh, onlyDodZhJs)
  assert.equal(onlyDodZhJs, '本项目日志里的承诺（原文）：\nOutcome Done：仅填护栏甲；仅填护栏乙\n（DoD 护栏的信号与标准细则见 scrum/ProductBacklog.md）')

  put('scrum/ProductBacklog.md', '### 1.1 Product\n| Commitment | Legacy project. |\n| --- | --- |\n')

  // IDEO_SCRUM_COMMITMENTS=off suppresses commitments on both hosts
  assert.equal(runHook(dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase, IDEO_SCRUM_COMMITMENTS: 'off' }, 'off-c'), '')

  // 3-shape legacy archive negative test
  const archiveFix = fixture(t)
  archiveFix.put('scrum/ProductBacklog.md', [
    '## 1. Product',
    '### 1.1 Product',
    '| Commitment | Archive Guard Product. |',
    '| --- | --- |',
    '### 1.2 Product Goal',
    '| Commitment | Zero archive bleed across hosts. |',
    '| --- | --- |',
    '### 1.3 Definition of Done',
    '#### Output Done',
    '| Guardrail | Standard |',
    '| --- | --- |',
    '| Clean archive boundary | legacy archive dirs never leak into hooks |',
  ].join('\n'))
  const pureProductBaselineJs = readCommitments(archiveFix.dir)
  const pureProductBaselineSh = runHook(archiveFix.dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 'arch-pure-baseline')
  assert.equal(pureProductBaselineSh, pureProductBaselineJs)
  assert.equal(pureProductBaselineJs, [
    "Commitments from this project's logs (verbatim):",
    'Product: Archive Guard Product.',
    'Product Goal: Zero archive bleed across hosts.',
    'Output Done: Clean archive boundary',
    '(See scrum/ProductBacklog.md for full DoD guardrail signals and standards.)',
  ].join('\n'))

  archiveFix.put(`${legacySprintArchiveDir}/sprint-00-closed.md`, '## 1. Why\n### 1.1 Sprint Goal\n| Commitment | ARCHIVED_FLAT_GOAL |\n| --- | --- |\n### 1.2 Risk & Fear Questions\n| Risk | Question |\n| --- | --- |\n| ARCHIVED_FLAT_RISK | Leak? |\n')
  archiveFix.put(`${legacySprintArchiveDir}/SprintBacklog.md`, '## 1. Why\n### 1.1 Sprint Goal\n| Commitment | ARCHIVED_ROOT_GOAL |\n| --- | --- |\n### 1.2 Risk & Fear Questions\n| Risk | Question |\n| --- | --- |\n| ARCHIVED_ROOT_RISK | Leak? |\n')
  archiveFix.put(`${legacySprintArchiveDir}/sprint-99-dir/SprintBacklog.md`, '## 1. Why\n### 1.1 Sprint Goal\n| Commitment | ARCHIVED_NESTED_GOAL |\n| --- | --- |\n### 1.2 Risk & Fear Questions\n| Risk | Question |\n| --- | --- |\n| ARCHIVED_NESTED_RISK | Leak? |\n')

  const archOnlyJs = readCommitments(archiveFix.dir)
  const archOnlySh = runHook(archiveFix.dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 'arch-only')
  assert.equal(archOnlyJs, pureProductBaselineJs)
  assert.equal(archOnlySh, pureProductBaselineJs)

  archiveFix.put('scrum/sprint-38-live/SprintBacklog.md', [
    '## 1. Why',
    '### 1.1 Sprint Goal',
    '| Commitment | Live core sprint cutover. |',
    '| --- | --- |',
    '### 1.2 Risk & Fear Questions',
    '| Risk | Question |',
    '| --- | --- |',
    '| Archive isolation holds | Do all three legacy archive shapes stay ignored? |',
  ].join('\n'))
  const archPlusLiveJs = readCommitments(archiveFix.dir)
  const archPlusLiveSh = runHook(archiveFix.dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 'arch-plus-live')
  assert.equal(archPlusLiveSh, archPlusLiveJs)
  assert.match(archPlusLiveJs, /Sprint Goal \(sprint-38-live\): Live core sprint cutover\./)
  assert.match(archPlusLiveJs, /Sprint Risks \(sprint-38-live\): Archive isolation holds/)
  assert.doesNotMatch(archPlusLiveJs, /ARCHIVED_/)

  // Flattened chapter-3 ProductBacklog.md + legacy uncleaned archive index
  const chunkFix = fixture(t)
  chunkFix.put('scrum/ProductBacklog.md', [
    '# Product Backlog — ChunkDemo',
    '## 1. 产品',
    '### 1.1 Product',
    '| 承诺 | ChunkDemo——分块产品日志双端同构测试。 |',
    '| --- | --- |',
    '### 1.2 Product Goal',
    '| 承诺 | 轻薄日志与忠实看板。 |',
    '| --- | --- |',
    '### 1.3 Definition of Done',
    '**Outcome Done**',
    '| 护栏 | 信号 |',
    '| --- | --- |',
    '| 日志轻薄易读 | 不触发大文件截断 |',
    '**Output Done**',
    '| 护栏 | 标准 |',
    '| --- | --- |',
    '| 双端逐字节一致 | commitments.sh 与 dsh/commitments.js 输出全等 |',
    '## 2. Context',
    '### 2.2 Architecture',
    '```mermaid',
    'flowchart TD',
    '    A["PO"] --> B["Board"]',
    '```',
    '## 3. Product Backlog Items',
    '### PBI-129：分块产品日志与归档迁出',
    '- **状态**：在冲刺中',
    '- **规模**：M',
    '- **位置**：核心模板',
    '- **用户故事**：作为 PO，我想产品日志长期轻薄。',
    '- **精化**：不应泄露此行下方伪表',
    '  | 承诺 | LEAK_FROM_CHUNKED_CH3 |',
  ].join('\n'))
  chunkFix.put(`${legacySprintArchiveDir}/README.md`, [
    '# 冲刺与条目归档总索引',
    '### 1.1 Sprint Goal',
    '| 承诺 | ARCHIVED_README_GOAL |',
    '| --- | --- |',
  ].join('\n'))
  chunkFix.put('scrum/sprint-40-sync/SprintBacklog.md', [
    '## 1. Why',
    '### 1.1 Sprint Goal',
    '| 承诺 | 轻薄产品日志与忠实看板。 |',
    '| --- | --- |',
    '### 1.2 Risk & Fear Questions',
    '| 风险 | 验证问题 |',
    '| --- | --- |',
    '| 产品日志重排波及双端承诺注入 | 双端输出是否逐字节一致？ |',
    'Gate (Why → What): 2026-12-13 — PO',
    '## 3. How',
    '| Done | Slice | Actionable Plan |',
    '| :---: | --- | --- |',
    '| ✓ | 分块产品日志 (PBI-129) | 迁出归档索引 |',
  ].join('\n'))
  const chunkJs = readCommitments(chunkFix.dir)
  const chunkSh = runHook(chunkFix.dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 'chunk-s40')
  assert.equal(chunkSh, chunkJs)
  assert.equal(chunkJs, [
    '本项目日志里的承诺（原文）：',
    'Product：ChunkDemo——分块产品日志双端同构测试。',
    'Product Goal：轻薄日志与忠实看板。',
    'Outcome Done：日志轻薄易读',
    'Output Done：双端逐字节一致',
    '（DoD 护栏的信号与标准细则见 scrum/ProductBacklog.md）',
    'Sprint Goal（sprint-40-sync）：轻薄产品日志与忠实看板。',
    '本期风险（sprint-40-sync）：产品日志重排波及双端承诺注入',
  ].join('\n'))
  assert.doesNotMatch(chunkJs, /LEAK_FROM_CHUNKED_CH3|ARCHIVED_README_GOAL/)
  const tplFix = fixture(t)
  tplFix.put('scrum/ProductBacklog.md', readFileSync(join(plugin, 'template', 'product-backlog-template.md'), 'utf8'))
  assert.equal(readCommitments(tplFix.dir), '')
  assert.equal(runHook(tplFix.dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 'chunk-empty-tpl'), '')

  // Sprint 56 (PBI-160 / P1-5): unnumbered S1 Sprint log stops cleanly at ## Refinement and ## 精化 (plain / ： / （）) on both hosts
  const s56Fix = fixture(t)
  s56Fix.put('scrum/ProductBacklog.md', '## 1. Product\n### 1.1 Product\n| Commitment | S56 Unnumbered Product. |\n| --- | --- |\n')
  s56Fix.put('scrum/sprint-56-s1/SprintBacklog.md', [
    '# Sprint Backlog — Sprint 56 (s1)',
    '## Why',
    '### Sprint Goal',
    '| Commitment | Unnumbered goal stays verbatim. |',
    '| --- | --- |',
    '### Risk & Fear Questions',
    '| Risk | Question |',
    '| --- | --- |',
    '| Real risk under Why | Does it stay visible? |',
    '## Refinement',
    '### Sprint Goal',
    '| Commitment | Decoy goal inside Refinement must not overwrite |',
    '| --- | --- |',
    '### Risk & Fear Questions',
    '| Risk | Question |',
    '| --- | --- |',
    '| Decoy risk inside Refinement | Must not leak |',
    '## What',
    '### Map',
    '## How',
  ].join('\n'))
  const s56EnJs = readCommitments(s56Fix.dir)
  const s56EnSh = runHook(s56Fix.dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 's56-en')
  assert.equal(s56EnSh, s56EnJs)
  assert.equal(s56EnJs, [
    "Commitments from this project's logs (verbatim):",
    'Product: S56 Unnumbered Product.',
    'Sprint Goal (sprint-56-s1): Unnumbered goal stays verbatim.',
    'Sprint Risks (sprint-56-s1): Real risk under Why',
  ].join('\n'))

  for (const [idx, zhHeading] of [
    '## 精化', '## 精化：范围对齐', '## 精化（补充）',
    '## 做什么', '## 如何做：切片', '## 增量（自检）', '## 测试',
  ].entries()) {
    s56Fix.put('scrum/ProductBacklog.md', '## 1. 产品\n### 1.1 产品\n| 承诺 | 无序号中文产品。 |\n| --- | --- |\n')
    s56Fix.put('scrum/sprint-56-s1/SprintBacklog.md', [
      '# Sprint Backlog — Sprint 56 (zh)',
      '## Why',
      '### 冲刺目标',
      '| 承诺 | 中文无序号目标。 |',
      '| --- | --- |',
      '### 风险与恐惧',
      '| 风险 | 验证问题 |',
      '| --- | --- |',
      '| 真风险 | 是否可见？ |',
      zhHeading,
      '### 风险',
      '| 风险 | 验证问题 |',
      '| --- | --- |',
      '| 精化段假风险 | 绝不能泄露 |',
    ].join('\n'))
    const zhJs = readCommitments(s56Fix.dir)
    const zhSh = runHook(s56Fix.dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, `s56-zh-${idx}`)
    assert.equal(zhSh, zhJs, `Chinese ${zhHeading} boundary must match across hosts`)
    assert.equal(zhJs, [
      '本项目日志里的承诺（原文）：',
      'Product：无序号中文产品。',
      'Sprint Goal（sprint-56-s1）：中文无序号目标。',
      '本期风险（sprint-56-s1）：真风险',
    ].join('\n'))
  }

  // Sprint 57 (PBI-164): unnumbered ProductBacklog.md (EN & ZH nested ## Product -> ### Product, Goal-only, and Chinese Ch3 stops) parity across hosts
  const s57Fix = fixture(t)
  s57Fix.put('scrum/ProductBacklog.md', [
    '# Product Backlog — Unified',
    '## Product',
    '### Product',
    '| Commitment | Unified CLI: zero numbered log headers. |',
    '| --- | --- |',
    '### Product Goal',
    '| Commitment | Every template shares one clean style. |',
    '| --- | --- |',
    '### Definition of Done',
    '**Outcome Done**',
    '| Guardrail | Signal |',
    '| --- | --- |',
    '| Smooth authoring | Authors edit headings without renumbering |',
    '**Output Done**',
    '| Guardrail | Standard |',
    '| --- | --- |',
    '| Dual host parity | CC and DSH match byte-for-byte |',
    '## Context',
    '| Commitment | Decoy in Context must not leak |',
    '## Product Backlog Items',
    '| Commitment | Decoy in Ch3 must not leak |',
  ].join('\n'))
  const s57EnJs = readCommitments(s57Fix.dir)
  const s57EnSh = runHook(s57Fix.dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 's57-pb-en')
  assert.equal(s57EnSh, s57EnJs)
  assert.equal(s57EnJs, [
    "Commitments from this project's logs (verbatim):",
    'Product: Unified CLI: zero numbered log headers.',
    'Product Goal: Every template shares one clean style.',
    'Outcome Done: Smooth authoring',
    'Output Done: Dual host parity',
    '(See scrum/ProductBacklog.md for full DoD guardrail signals and standards.)',
  ].join('\n'))

  for (const [idx, zhStop] of [
    '## 产品待办', '## 产品待办事项：本季', '## 产品待办列表',
    '## 产品日志条目', '## 待办', '## 待办/事项', '## 待办事项（高优）', '## 待办列表',
  ].entries()) {
    s57Fix.put('scrum/ProductBacklog.md', [
      '# 产品日志 — 无序号测试',
      '## 产品',
      '### 产品',
      '| 承诺 | 无序号中文产品——开箱双兼容。 |',
      '| --- | --- |',
      '### 产品目标',
      '| 承诺 | 零漂移跨章截断。 |',
      '| --- | --- |',
      '### 完成的定义',
      '**产出完成**',
      '| 护栏 | 标准 |',
      '| --- | --- |',
      '| 双端同构 | 逐字节一致 |',
      zhStop,
      '### 产品',
      '| 承诺 | 绝不能泄露待办后伪承诺 |',
      '| --- | --- |',
    ].join('\n'))
    const s57ZhJs = readCommitments(s57Fix.dir)
    const s57ZhSh = runHook(s57Fix.dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, `s57-pb-zh-${idx}`)
    assert.equal(s57ZhSh, s57ZhJs, `Chinese ProductBacklog stop ${zhStop} must match across hosts`)
    assert.equal(s57ZhJs, [
      '本项目日志里的承诺（原文）：',
      'Product：无序号中文产品——开箱双兼容。',
      'Product Goal：零漂移跨章截断。',
      'Output Done：双端同构',
      '（DoD 护栏的信号与标准细则见 scrum/ProductBacklog.md）',
    ].join('\n'))
  }

  // Goal-only unnumbered ProductBacklog with Chinese H1 `# 产品待办 — 纯目标` must not misclassify H1 as Product or stop early
  s57Fix.put('scrum/ProductBacklog.md', [
    '# 产品待办 — 纯目标',
    '## 产品',
    '### 产品目标',
    '| 承诺 | 仅填产品目标时不误判。 |',
    '| --- | --- |',
    '## 产品待办',
    '| 承诺 | 绝不能把待办当产品 |',
    '| --- | --- |',
  ].join('\n'))
  const s57GoalJs = readCommitments(s57Fix.dir)
  const s57GoalSh = runHook(s57Fix.dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 's57-pb-goal-only')
  assert.equal(s57GoalSh, s57GoalJs)
  assert.equal(s57GoalJs, '本项目日志里的承诺（原文）：\nProduct Goal：仅填产品目标时不误判。')

  // Prose-extended H2 headings must NOT prematurely terminate Chapter 1 across CC and DSH, while `## 待办/事项` DOES stop
  s57Fix.put('scrum/ProductBacklog.md', [
    '# Product Backlog — ProseGuard',
    '## Product',
    '### Product',
    '| Commitment | ProseGuard: tight stop boundaries. |',
    '| --- | --- |',
    '## Architecture Decision Record',
    'Notes inside chapter 1.',
    '## Backlog Items Notes',
    'More notes.',
    '## 架构 原则讨论',
    '中文散文标题。',
    '## 待办 说明',
    '不提前截断第一章。',
    '### Product Goal',
    '| Commitment | Reached after prose H2 headings. |',
    '| --- | --- |',
    '## 待办/事项',
    '### Product Goal',
    '| Commitment | Decoy after slash stop |',
    '| --- | --- |',
  ].join('\n'))
  const s57ProseJs = readCommitments(s57Fix.dir)
  const s57ProseSh = runHook(s57Fix.dir, 'SessionStart', { CLAUDE_PLUGIN_DATA: stateBase }, 's57-pb-prose-nonstop')
  assert.equal(s57ProseSh, s57ProseJs)
  assert.equal(s57ProseJs, [
    "Commitments from this project's logs (verbatim):",
    'Product: ProseGuard: tight stop boundaries.',
    'Product Goal: Reached after prose H2 headings.',
  ].join('\n'))
})
