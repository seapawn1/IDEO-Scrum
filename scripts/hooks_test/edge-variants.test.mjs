import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import fs, { existsSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync, symlinkSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { test } from 'node:test'
import { readCommitments } from '../../dsh/src/commitments.js'
import { fixture, plugin } from './helpers.mjs'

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
  const pathLibScript = join(plugin, 'hooks', 'lib', 'path.sh')
  const rl2Probe = spawnSync('sh', [
    '-c',
    '. "$1"; OS= MSYSTEM= norm_dir "$2"; printf "posix=%s\\n" "$__path"; OS= MSYSTEM= norm_dir "$3"; printf "drive=%s\\n" "$__path"; OS= MSYSTEM= norm_dir "$4"; printf "unc=%s\\n" "$__path"',
    'sh',
    pathLibScript,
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

