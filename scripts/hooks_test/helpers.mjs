import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { existsSync, mkdirSync, mkdtempSync, rmSync, symlinkSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { dirname, join } from 'node:path'
import {
  fixture,
  legacySmRole,
  legacySprintArchiveDir,
  plugin,
  retiredAdvisor,
  retiredCompanion,
  retiredRulesLayer,
  retiredSecondOpinion,
  retiredWiki,
  roles,
  root,
} from '../../dsh/test/helpers.mjs'

export {
  fixture,
  legacySmRole,
  legacySprintArchiveDir,
  plugin,
  retiredAdvisor,
  retiredCompanion,
  retiredRulesLayer,
  retiredSecondOpinion,
  retiredWiki,
  roles,
  root,
}

export function createMonorepoHarness(t) {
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

  const createPcRepo = () => {
    const pcRepo = nextDir('r_pc')
    const deceptiveHeading = '\n### 1.2 Product Strategy\n| Field | Value |\n| --- | --- |\n| Commitment | DECEPTIVE_STRATEGY_LEAK |\n'
    wf(pcRepo, 'scrum/ProductBacklog.md', makePb('RootWorkbench', 'ROOT_GOAL_9', 'ROOT_OUTC_9', 'ROOT_OUTP_9'))
    wf(pcRepo, 'scrum/sprint-12-root/SprintBacklog.md', makeSb('ROOT_SPRINT_GOAL', ['ROOT_RISK_1']))
    wf(pcRepo, 'plugins/sensor/scrum/ProductBacklog.md', makePb('SensorPlugin', 'SENSOR_GOAL_9', 'SENSOR_OUTC_9', 'SENSOR_OUTP_9'))
    wf(pcRepo, 'plugins/viewer/scrum/ProductBacklog.md', makePb('<placeholder>', 'VIEWER_GOAL_9', 'VIEWER_OUTC_9', 'VIEWER_OUTP_9', deceptiveHeading))
    wf(pcRepo, 'plugins/blank-zh/scrum/ProductBacklog.md', makeZhPb('<待填>', '<待填>', '<待填>', '<待填>'))
    wf(pcRepo, 'plugins/blank-en/scrum/ProductBacklog.md', makePb('<tbd>', '<tbd>', '<tbd>', '<tbd>'))
    gitInit(pcRepo)
    return { pcRepo, deceptiveHeading }
  }

  return {
    hookScript,
    hooksJsonPath,
    suiteRoot,
    rmRetry,
    nextDir,
    wf,
    makePb,
    makeZhPb,
    makeSb,
    gitInit,
    addWorktree,
    callHook,
    tryCreateLink,
    protoLogTok,
    protoLaneTok,
    createPcRepo,
  }
}
