import assert from 'node:assert/strict'
import { spawn } from 'node:child_process'
import fs, { existsSync, mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { test } from 'node:test'
import { createMonorepoHarness, root } from './helpers.mjs'

test('Sprint 47 (PBI-135) — security & guards: collisions, races, pruning, symlinks, manifests & start_session', async t => {
  const {
    hookScript,
    suiteRoot,
    nextDir,
    wf,
    makePb,
    makeZhPb,
    makeSb,
    gitInit,
    callHook,
    tryCreateLink,
    createPcRepo,
  } = createMonorepoHarness(t)
  const { pcRepo } = createPcRepo()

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

})
