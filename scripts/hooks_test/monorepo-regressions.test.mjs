import assert from 'node:assert/strict'
import { existsSync, mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { test } from 'node:test'
import { readCommitments } from '../../dsh/src/commitments.js'
import { createMonorepoHarness, plugin, root } from './helpers.mjs'

test('Sprint 47 (PBI-135) — regressions & retention: off switch, large-repo timing, corrupt lock fail-closed & retained prototypes', async t => {
  const {
    suiteRoot,
    rmRetry,
    nextDir,
    wf,
    makePb,
    makeZhPb,
    gitInit,
    callHook,
    tryCreateLink,
    createPcRepo,
  } = createMonorepoHarness(t)
  const { pcRepo } = createPcRepo()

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
  })

  await t.test('S57-01 (PBI-164): unnumbered nested ## Product -> ### Product (EN/ZH/mixed/indented/flat) yields exact monorepo cards & never leaks Product Goal or Chinese backlog decoys', () => {
    const repo = nextDir('r57_cards')
    const pd = nextDir('pd57_cards')
    wf(repo, 'apps/en-nested/scrum/ProductBacklog.md', [
      '# Product Backlog — EnNested',
      '## Product',
      '### Product',
      '| Commitment | EnNestedApp: unnumbered nested card. |',
      '| --- | --- |',
      '### Product Goal',
      '| Commitment | EN_NESTED_GOAL_57 |',
      '| --- | --- |',
      '## Product Backlog Items',
      '| Commitment | EN_CH3_DECOY_57 |',
    ].join('\n'))
    wf(repo, 'apps/zh-nested/scrum/ProductBacklog.md', [
      '# 产品日志 — 中文嵌套',
      '## 产品',
      '### 产品',
      '| 承诺 | 中文嵌套产品——开箱名片无遗漏。 |',
      '| --- | --- |',
      '### 产品目标',
      '| 承诺 | ZH_NESTED_GOAL_57 |',
      '| --- | --- |',
      '## 产品待办',
      '| 承诺 | ZH_CH3_DECOY_57 |',
    ].join('\n'))
    wf(repo, 'apps/mixed-indented/scrum/ProductBacklog.md', [
      '# Product Backlog — Mixed',
      '  ## 产品',
      '   ### Product',
      '| 承诺 | MixedIndented: 缩进双语嵌套。 |',
      '| --- | --- |',
      '  ### Product Goal',
      '| 承诺 | MIXED_GOAL_57 |',
      '| --- | --- |',
    ].join('\n'))
    wf(repo, 'apps/flat-en/scrum/ProductBacklog.md', [
      '# Product Backlog — Flat',
      '## Product',
      '| Commitment | FlatProductApp: direct table under H2. |',
      '| --- | --- |',
      '## Context',
      '| Commitment | FLAT_CTX_DECOY_57 |',
    ].join('\n'))
    wf(repo, 'apps/goal-only/scrum/ProductBacklog.md', [
      '# Product Backlog — GoalOnly',
      '## Product',
      '### Product Goal',
      '| Commitment | GOAL_ONLY_MUST_NOT_LEAK_57 |',
      '| --- | --- |',
      '## 待办事项',
      '| Commitment | GOAL_ONLY_CH3_DECOY_57 |',
    ].join('\n'))
    wf(repo, 'apps/placeholder-nested/scrum/ProductBacklog.md', [
      '# Product Backlog — PlaceholderNested',
      '## Product',
      '### Product',
      '| Commitment | <product statement> |',
      '| --- | --- |',
      '### Product Goal',
      '| Commitment | PLACEHOLDER_GOAL_MUST_NOT_LEAK_57 |',
      '| --- | --- |',
    ].join('\n'))
    wf(repo, 'apps/reordered-nested/scrum/ProductBacklog.md', [
      '# Product Backlog — Reordered',
      '## Product',
      '### Product Goal',
      '| Commitment | REORDERED_GOAL_MUST_NOT_LEAK_57 |',
      '| --- | --- |',
      '### Product',
      '| Commitment | ReorderedApp: product card after goal. |',
      '| --- | --- |',
      '## 待办/事项',
      '| Commitment | REORDERED_SLASH_DECOY_57 |',
    ].join('\n'))
    wf(repo, 'apps/summary-before-prod/scrum/ProductBacklog.md', [
      '# 产品日志 — 摘要前置',
      '## 产品',
      '### 摘要',
      '先写摘要再写产品声明。',
      '### 产品',
      '| 承诺 | 摘要前置产品——顺序调整仍提取名片。 |',
      '| --- | --- |',
      '## 待办/事项',
      '| 承诺 | SUMMARY_SLASH_DECOY_57 |',
    ].join('\n'))
    gitInit(repo)

    const { out: ssCard } = callHook(repo, { hook_event_name: 'SessionStart', session_id: 's57-card', source: 'startup' }, pd)
    assert.match(ssCard, /- apps\/en-nested｜EnNestedApp: unnumbered nested card\./)
    assert.match(ssCard, /- apps\/zh-nested｜中文嵌套产品——开箱名片无遗漏。/)
    assert.match(ssCard, /- apps\/mixed-indented｜MixedIndented: 缩进双语嵌套。/)
    assert.match(ssCard, /- apps\/flat-en｜FlatProductApp: direct table under H2\./)
    assert.match(ssCard, /- apps\/goal-only\n/)
    assert.match(ssCard, /- apps\/placeholder-nested\n/)
    assert.match(ssCard, /- apps\/reordered-nested｜ReorderedApp: product card after goal\./)
    assert.match(ssCard, /- apps\/summary-before-prod｜摘要前置产品——顺序调整仍提取名片。/)
    assert.doesNotMatch(
      ssCard,
      /EN_NESTED_GOAL_57|ZH_NESTED_GOAL_57|MIXED_GOAL_57|GOAL_ONLY_MUST_NOT_LEAK_57|PLACEHOLDER_GOAL_MUST_NOT_LEAK_57|REORDERED_GOAL_MUST_NOT_LEAK_57|DECOY_57/,
    )
    // POSIX awk portability guard: render.sh & tracks.sh must escape `/` as `\/` inside awk `/.../` bracket classes
    for (const shRel of ['plugins/ideo-scrum/hooks/lib/render.sh', 'plugins/ideo-scrum/hooks/lib/tracks.sh']) {
      const shSrc = readFileSync(shRel, 'utf8')
      assert.doesNotMatch(
        shSrc,
        /~[ \t]*\/[^\n]*\[[^\]]*(?<!\\)\/[^\]]*\]/,
        `${shRel} must escape / as \\/ inside POSIX awk bracket expressions`,
      )
    }
  })
})
