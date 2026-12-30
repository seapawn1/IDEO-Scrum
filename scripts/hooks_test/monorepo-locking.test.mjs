import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { existsSync, mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { test } from 'node:test'
import { readCommitments } from '../../dsh/src/commitments.js'
import {
  createMonorepoHarness,
  plugin,
  retiredAdvisor,
  retiredRulesLayer,
  retiredSecondOpinion,
  retiredWiki,
  root,
} from './helpers.mjs'

test('Sprint 47 (PBI-135) — locking & events: manifest, module loading, single-root fast path, dual-lane locking & cross-worktree', async t => {
  const {
    hookScript,
    hooksJsonPath,
    rmRetry,
    nextDir,
    wf,
    makePb,
    makeZhPb,
    makeSb,
    gitInit,
    addWorktree,
    callHook,
    protoLogTok,
    protoLaneTok,
    createPcRepo,
  } = createMonorepoHarness(t)

  await t.test('S47-01: 5-event hooks.json manifest, commitments.sh + 8 hooks/lib/*.sh LF-only, zero prototype/bashism leaks & exact 2-line tail', () => {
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
    const hookLibDir = join(plugin, 'hooks', 'lib')
    const expectedLibMods = ['compact.sh', 'handlers.sh', 'json.sh', 'path.sh', 'render.sh', 'routing.sh', 'state.sh', 'tracks.sh']
    const actualLibMods = readdirSync(hookLibDir).filter(n => n.endsWith('.sh')).sort()
    assert.deepEqual(actualLibMods, expectedLibMods, 'hooks/lib/ must contain the exact 8 expected POSIX sh modules')

    const allHookSh = [hookScript, ...actualLibMods.map(n => join(hookLibDir, n))]
    for (const shPath of allHookSh) {
      const shBytes = readFileSync(shPath)
      assert.equal(shBytes.includes(13), false, `${shPath} must be LF-only`)
      const shText = shBytes.toString('utf8')
      assert.equal(shText.includes(protoLogTok), false, `${shPath}: debug hook log env must be stripped`)
      assert.equal(shText.includes(protoLaneTok), false, `${shPath}: third-lane prototype flag must be stripped`)
      assert.doesNotMatch(shText, new RegExp(`\\b(?:${retiredWiki}|${retiredRulesLayer})\\b`, 'i'), `${shPath}: retired token leak`)
      assert.equal(shText.includes('memory'), false, `${shPath}: retired memory token leak`)
      assert.doesNotMatch(shText, /\/[^/\n]*\{[0-9]+,?[0-9]*\}[^/\n]*\//, `${shPath}: awk regexes must avoid ERE {m,n} intervals for mawk portability`)
      assert.doesNotMatch(shText, /(^|[;&|(\s])find\s/m, `${shPath}: must avoid external find command`)
      assert.doesNotMatch(shText, /(^|[;&|(\s])local\s/m, `${shPath}: must avoid non-POSIX local keyword`)
      const shSyntax = spawnSync('sh', ['-n', shPath], { encoding: 'utf8' })
      assert.equal(shSyntax.status, 0, `${shPath} syntax error: ${shSyntax.stderr}`)
    }
    const entryText = readFileSync(hookScript, 'utf8')
    assert.deepEqual(entryText.trimEnd().split('\n').slice(-2), ['main 2>/dev/null', 'exit 0'])
  })

  await t.test('S53-01: commitments.sh loads all 8 hooks/lib/*.sh modules via 0-fork $0 resolution and fails safe (exit 0, empty stdout/stderr) when any single module is missing', () => {
    const hookLibDir = join(plugin, 'hooks', 'lib')
    const mods = ['path', 'json', 'compact', 'state', 'tracks', 'render', 'routing', 'handlers']
    const expectedFns = [
      'norm_dir',
      'parse_hook_json',
      'detect_transcript_role',
      'create_track_lock_once',
      'discover_tracks',
      'render_commitments_for_track',
      'parse_slash_role_prompt_text',
      'handle_session_start',
      'main',
    ]

    // 1. Copy hooks/ to a temp directory and prove all 8 modules load via real $0 resolution (without relying on CLAUDE_PLUGIN_ROOT)
    const stage = nextDir('s53-load')
    const stageLib = join(stage, 'lib')
    mkdirSync(stageLib, { recursive: true })
    for (const m of mods) {
      writeFileSync(join(stageLib, `${m}.sh`), readFileSync(join(hookLibDir, `${m}.sh`)))
    }
    const probeScript = join(stage, 'commitments.sh')
    const entryRaw = readFileSync(hookScript, 'utf8')
    const fnCheckTail = expectedFns.map(fn => `command -v ${fn} >/dev/null 2>&1 && printf "%s\\n" "${fn}"`).join('\n')
    writeFileSync(probeScript, entryRaw.replace(/\nmain 2>\/dev\/null\nexit 0\s*$/, `\n${fnCheckTail}\nexit 0\n`))
    const loadRes = spawnSync('sh', [probeScript], {
      cwd: root,
      encoding: 'utf8',
      env: { ...process.env, CLAUDE_PLUGIN_ROOT: '/nonexistent/should-not-be-used' },
    })
    assert.equal(loadRes.status, 0, loadRes.stderr)
    assert.deepEqual(loadRes.stdout.replace(/\r\n/g, '\n').trim().split('\n'), expectedFns)

    // 2. Deliberately remove each of the 8 modules one at a time and verify silent fail-safe (exit 0, empty stdout & stderr)
    const pd = nextDir('s53-missing-pd')
    for (const dropMod of mods) {
      const mdir = nextDir(`s53-miss-${dropMod}`)
      const mlib = join(mdir, 'lib')
      mkdirSync(mlib, { recursive: true })
      const mEntry = join(mdir, 'commitments.sh')
      writeFileSync(mEntry, entryRaw)
      for (const m of mods) {
        if (m === dropMod) continue
        writeFileSync(join(mlib, `${m}.sh`), readFileSync(join(hookLibDir, `${m}.sh`)))
      }
      const res = spawnSync('sh', [mEntry], {
        cwd: root,
        input: JSON.stringify({ hook_event_name: 'SessionStart', session_id: `miss-${dropMod}`, source: 'startup' }),
        encoding: 'utf8',
        env: { ...process.env, CLAUDE_PLUGIN_DATA: pd, IDEO_SCRUM_COMMITMENTS: '' },
      })
      assert.equal(res.status, 0, `missing ${dropMod}.sh must fail safe with exit 0 (stderr: ${res.stderr})`)
      assert.equal(res.stdout, '', `missing ${dropMod}.sh must emit empty stdout`)
      assert.equal(res.stderr, '', `missing ${dropMod}.sh must emit empty stderr`)
    }

    // 3. Exercise the `command . "$__lib" 2>/dev/null || exit 0` runtime failure path (present readable file returning nonzero)
    {
      const rdir = nextDir('s53-return1')
      const rlib = join(rdir, 'lib')
      mkdirSync(rlib, { recursive: true })
      const rEntry = join(rdir, 'commitments.sh')
      writeFileSync(rEntry, entryRaw)
      for (const m of mods) {
        writeFileSync(
          join(rlib, `${m}.sh`),
          m === 'render'
            ? 'printf "dirty-stderr\\n" >&2\nreturn 1\n'
            : readFileSync(join(hookLibDir, `${m}.sh`)),
        )
      }
      const res = spawnSync('sh', [rEntry], {
        cwd: root,
        input: JSON.stringify({ hook_event_name: 'SessionStart', session_id: 'ret1-render', source: 'startup' }),
        encoding: 'utf8',
        env: { ...process.env, CLAUDE_PLUGIN_DATA: pd, IDEO_SCRUM_COMMITMENTS: '' },
      })
      assert.equal(res.status, 0, `nonzero-returning lib must fail safe with exit 0 (stderr: ${res.stderr})`)
      assert.equal(res.stdout, '', 'nonzero-returning lib must emit empty stdout')
      assert.equal(res.stderr, '', 'nonzero-returning lib must suppress stderr')
    }

    // 4. Non-regular file (directory in place of a lib module) must fail safe cleanly via `[ -f "$__lib" ]`
    {
      const ddir = nextDir('s53-dirlib')
      const dlib = join(ddir, 'lib')
      mkdirSync(dlib, { recursive: true })
      const dEntry = join(ddir, 'commitments.sh')
      writeFileSync(dEntry, entryRaw)
      for (const m of mods) {
        if (m === 'tracks') mkdirSync(join(dlib, `${m}.sh`))
        else writeFileSync(join(dlib, `${m}.sh`), readFileSync(join(hookLibDir, `${m}.sh`)))
      }
      const res = spawnSync('sh', [dEntry], {
        cwd: root,
        input: JSON.stringify({ hook_event_name: 'SessionStart', session_id: 'dir-tracks', source: 'startup' }),
        encoding: 'utf8',
        env: { ...process.env, CLAUDE_PLUGIN_DATA: pd, IDEO_SCRUM_COMMITMENTS: '' },
      })
      assert.equal(res.status, 0, `directory lib entry must fail safe with exit 0 (stderr: ${res.stderr})`)
      assert.equal(res.stdout, '', 'directory lib entry must emit empty stdout')
      assert.equal(res.stderr, '', 'directory lib entry must emit empty stderr')
    }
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
  const { pcRepo } = createPcRepo()

  await t.test('S47-34: SubagentStart injects locked track commitments into execution/stakeholder/non-advisor agents & skips neutral/Explore/*:advisor|advisor', () => {
    const pd = nextDir('pd34')
    callHook(pcRepo, { hook_event_name: 'UserPromptSubmit', session_id: 's34', prompt: '/ideo-scrum:master plugins/sensor' }, pd)

    for (const agentType of [
      'general-purpose',
      'claude',
      'ideo-scrum:stakeholder',
      'veteran-user',
      `${retiredAdvisor}-x`,
      `custom:${retiredAdvisor}-x`,
      `${retiredSecondOpinion}:other`,
      'worker',
    ]) {
      const { out } = callHook(pcRepo, {
        hook_event_name: 'SubagentStart',
        session_id: 's34',
        agent_id: `ag-${agentType}`,
        agent_type: agentType,
      }, pd)
      const parsed = JSON.parse(out)
      assert.equal(parsed.hookSpecificOutput.hookEventName, 'SubagentStart')
      assert.match(parsed.hookSpecificOutput.additionalContext, /SENSOR_GOAL_9/)
      assert.doesNotMatch(parsed.hookSpecificOutput.additionalContext, /ROOT_GOAL_9/)
    }

    for (const skippedType of [
      '',
      'Explore',
      'claude-code-guide',
      'statusline-setup',
      retiredAdvisor,
      `${retiredSecondOpinion}:${retiredAdvisor}`,
      `custom:${retiredAdvisor}`,
      'first-time-user',
      'custom-stranger-probe',
      'public-reader',
    ]) {
      const { rawStdout } = callHook(pcRepo, {
        hook_event_name: 'SubagentStart',
        session_id: 's34',
        agent_id: 'ag-skip',
        agent_type: skippedType,
      }, pd)
      assert.equal(rawStdout, '', `SubagentStart must skip agent_type=${JSON.stringify(skippedType)}`)
    }
  })

  await t.test('S47-07 (T-09a): narrow card parser rejects deceptive Product Strategy heading & renders placeholder as bare path', () => {
    const pd = nextDir('pd07')
    const { out } = callHook(pcRepo, { hook_event_name: 'SessionStart', session_id: 's07', source: 'startup' }, pd)
    assert.match(out, /- \.｜RootWorkbench/)
    assert.match(out, /- plugins\/sensor｜SensorPlugin/)
    assert.match(out, /- plugins\/viewer\n/)
    assert.doesNotMatch(out, /ROOT_GOAL_9|ROOT_OUTC_9|SENSOR_GOAL_9|VIEWER_GOAL_9|DECEPTIVE_STRATEGY_LEAK|ROOT_SPRINT_GOAL/)
  })

  await t.test('S47-08 (T-09b): Lane 1 slash role command locks child track with zero parent leak & qualified DoD pointer', () => {
    const pd = nextDir('pd08')
    const { out } = callHook(pcRepo, {
      hook_event_name: 'UserPromptSubmit',
      session_id: 's08',
      prompt: '/ideo-scrum:master plugins/sensor start planning',
    }, pd)
    assert.match(out, /Active Scrum track: plugins\/sensor/)
    assert.match(out, /SENSOR_GOAL_9/)
    assert.match(out, /\(See plugins\/sensor\/scrum\/ProductBacklog\.md for full DoD guardrail signals and standards\.\)/)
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

})
