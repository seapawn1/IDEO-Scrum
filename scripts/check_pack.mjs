#!/usr/bin/env node
/**
 * Validate `npm pack --dry-run --json --ignore-scripts` manifest contents for IDEO-Scrum.
 *
 * Usage:
 *   node scripts/check_pack.mjs            validate live npm pack manifest against positive & negative rules
 *   node scripts/check_pack.mjs --selftest prove every positive, negative, and parser check fails on planted defects
 */
import { spawnSync } from 'node:child_process'
import { existsSync, readdirSync, readFileSync } from 'node:fs'
import { join, relative } from 'node:path'
import { fileURLToPath } from 'node:url'

const ROOT = fileURLToPath(new URL('../', import.meta.url))

const REQUIRED_EXACT_PATHS = [
  'package.json',
  'cordis.patch.yml',
  'ATTRIBUTION.md',
  'LICENSE',
  'README.md',
  'README.zh-CN.md',
  'dsh/src/index.js',
  'dsh/src/chunks.js',
  'dsh/src/commitments.js',
  'dsh/locale/en.json',
  'dsh/locale/zh.json',
  'plugins/ideo-scrum/skills/ideo-kernel/SKILL.md',
  'plugins/ideo-scrum/skills/scrum-kernel/SKILL.md',
  'plugins/ideo-scrum/skills/sprint-kernel/SKILL.md',
  'plugins/ideo-scrum/commands/master.md',
  'plugins/ideo-scrum/commands/developer.md',
  'plugins/ideo-scrum/commands/supporter.md',
  'plugins/ideo-scrum/agents/stakeholder.md',
  'plugins/ideo-scrum/template/product-backlog-template.md',
  'plugins/ideo-scrum/template/sprint-backlog-template.md',
  'plugins/ideo-scrum/template/ideo-backlog-template.md',
  'plugins/ideo-scrum/board/scrum-board-template.html',
  'plugins/ideo-scrum/board/scrum-board-server.py',
  'plugins/ideo-scrum/icon.png',
]

const MIN_SKILL_REF_FILES = 4

const REQUIRED_NONEMPTY_PREFIXES = [
  'plugins/ideo-scrum/skills/ideo-kernel/modes/',
  'plugins/ideo-scrum/skills/ideo-kernel/methods/',
  'plugins/ideo-scrum/skills/scrum-kernel/assets/',
  'plugins/ideo-scrum/skills/sprint-kernel/events/',
  'plugins/ideo-scrum/skills/sprint-kernel/methods/',
]

// Top-level directories/files that must never be packed into the published DSH bundle.
// Matching top-level segments avoids false positives on `plugins/*/skills/*/references/`.
const FORBIDDEN_TOP_LEVEL_PREFIXES = [
  'raws',
  'references',
  'scrum',
  'scripts',
  '.github',
  '.claude',
  '.claude-plugin',
  'docs',
]

function toPosixRel(pathStr) {
  return pathStr.replaceAll('\\', '/').replace(/^(?:\.\/)+/, '')
}

function walkFiles(dir, baseRoot = ROOT) {
  if (!existsSync(dir)) return []
  const out = []
  for (const ent of readdirSync(dir, { withFileTypes: true })) {
    const full = join(dir, ent.name)
    if (ent.isDirectory()) {
      out.push(...walkFiles(full, baseRoot))
    } else if (ent.isFile()) {
      out.push(toPosixRel(relative(baseRoot, full)))
    }
  }
  return out.sort()
}

function discoverExpectedSkillReferences(repoRoot = ROOT) {
  const skillsDir = join(repoRoot, 'plugins', 'ideo-scrum', 'skills')
  if (!existsSync(skillsDir)) return []
  const found = []
  for (const ent of readdirSync(skillsDir, { withFileTypes: true })) {
    if (!ent.isDirectory()) continue
    const refsDir = join(skillsDir, ent.name, 'references')
    for (const rel of walkFiles(refsDir, repoRoot)) {
      if (rel.endsWith('.md')) found.push(rel)
    }
  }
  return found.sort()
}

function parsePackJson(stdout) {
  const errors = []
  let parsed
  try {
    parsed = JSON.parse(stdout)
  } catch (err) {
    return { pkg: null, files: [], errors: [`npm pack stdout is not valid JSON: ${err.message}`] }
  }
  if (!Array.isArray(parsed) || parsed.length !== 1 || typeof parsed[0] !== 'object' || parsed[0] === null) {
    return { pkg: null, files: [], errors: ['npm pack JSON must be a 1-element array'] }
  }
  const pkg = parsed[0]
  if (typeof pkg.id !== 'string' || !pkg.id) {
    errors.push('npm pack JSON entry is missing string id')
  }
  if (!Array.isArray(pkg.files) || pkg.files.length === 0) {
    errors.push('npm pack JSON entry has empty or non-array files list')
    return { pkg, files: [], errors }
  }
  if (pkg.entryCount !== pkg.files.length) {
    errors.push(`entryCount mismatch: entryCount=${pkg.entryCount}, files.length=${pkg.files.length}`)
  }
  const files = []
  for (let i = 0; i < pkg.files.length; i++) {
    const item = pkg.files[i]
    if (!item || typeof item.path !== 'string' || !item.path.trim()) {
      errors.push(`files[${i}] is missing a non-empty string path`)
      continue
    }
    files.push(item.path)
  }
  return { pkg, files, errors }
}

function validatePackFiles(rawFiles, { expectedSkillRefs, rootExportPath = null }) {
  const errors = []
  const seen = new Set()
  const normalized = []

  for (const raw of rawFiles) {
    const p = toPosixRel(raw)
    if (!p || p.startsWith('/') || p.split('/').includes('..')) {
      errors.push(`invalid packed path: ${raw}`)
      continue
    }
    if (seen.has(p)) {
      errors.push(`duplicate packed path: ${p}`)
      continue
    }
    seen.add(p)
    normalized.push(p)
  }

  for (const req of REQUIRED_EXACT_PATHS) {
    if (!seen.has(req)) {
      errors.push(`missing required packed file: ${req}`)
    }
  }

  if (rootExportPath !== null) {
    const expPath = typeof rootExportPath === 'string' ? toPosixRel(rootExportPath) : ''
    if (!expPath || !seen.has(expPath)) {
      errors.push(`missing packed package.json exports["."]: ${rootExportPath}`)
    }
  }

  for (const prefix of REQUIRED_NONEMPTY_PREFIXES) {
    if (!normalized.some(p => p.startsWith(prefix))) {
      errors.push(`missing required packed directory content: ${prefix}`)
    }
  }

  if (expectedSkillRefs.length < MIN_SKILL_REF_FILES) {
    errors.push(`expected at least ${MIN_SKILL_REF_FILES} disk skills/*/references/*.md files, found ${expectedSkillRefs.length}`)
  }
  for (const refFile of expectedSkillRefs) {
    if (!seen.has(refFile)) {
      errors.push(`missing required skill reference excerpt: ${refFile}`)
    }
  }

  for (const p of normalized) {
    for (const seg of FORBIDDEN_TOP_LEVEL_PREFIXES) {
      if (p === seg || p.startsWith(`${seg}/`)) {
        errors.push(`forbidden path packed into bundle (${seg}/): ${p}`)
        break
      }
    }
  }

  for (const p of normalized) {
    if (p.split('/').includes('__pycache__') || p.endsWith('.pyc')) {
      errors.push(`forbidden Python bytecode in bundle: ${p}`)
    }
    if (p === 'dsh' || p.startsWith('dsh/')) {
      const allowedDsh = /^dsh\/(?:src|locale)\/.+$/.test(p)
      if (!allowedDsh || p.startsWith('dsh/test/') || p.endsWith('.test.mjs')) {
        errors.push(`unauthorized path under dsh/ (closure allows only dsh/src/** and dsh/locale/**): ${p}`)
      }
    }
    if (p === 'plugins' || p.startsWith('plugins/')) {
      const parts = p.split('/')
      if (parts.length < 3 || parts[1] !== 'ideo-scrum') {
        errors.push(`unexpected path under plugins/ (single-plugin boundary allows only plugins/ideo-scrum/): ${p}`)
      }
    }
  }

  const packedSkillRefs = normalized.filter(p => /^plugins\/ideo-scrum\/skills\/[^/]+\/references\/.+\.md$/.test(p))
  return {
    ok: errors.length === 0,
    entryCount: normalized.length,
    skillReferenceFiles: packedSkillRefs.length,
    errors,
  }
}

function runNpmPack(repoRoot = ROOT) {
  const res =
    process.platform === 'win32'
      ? spawnSync(process.env.ComSpec || 'cmd.exe', ['/d', '/s', '/c', 'npm pack --dry-run --json --ignore-scripts'], {
          cwd: repoRoot,
          encoding: 'utf8',
          maxBuffer: 16 * 1024 * 1024,
        })
      : spawnSync('npm', ['pack', '--dry-run', '--json', '--ignore-scripts'], {
          cwd: repoRoot,
          encoding: 'utf8',
          maxBuffer: 16 * 1024 * 1024,
          shell: false,
        })

  if (res.error) {
    return { ok: false, stdout: '', stderr: res.stderr || '', error: `failed to invoke npm pack: ${res.error.message}` }
  }
  if (res.status !== 0) {
    return {
      ok: false,
      stdout: res.stdout || '',
      stderr: res.stderr || '',
      error: `npm pack exited with status ${res.status}: ${(res.stderr || '').trim()}`,
    }
  }
  return { ok: true, stdout: res.stdout || '', stderr: res.stderr || '', error: '' }
}

function checkLive() {
  const expectedSkillRefs = discoverExpectedSkillReferences(ROOT)
  let rootExportPath = ''
  try {
    const pkgJson = JSON.parse(readFileSync(join(ROOT, 'package.json'), 'utf8'))
    rootExportPath = pkgJson?.exports?.['.'] ?? ''
  } catch (err) {
    const out = { ok: false, id: null, entryCount: 0, skillReferenceFiles: 0, errors: [`failed to read package.json: ${err.message}`] }
    console.log(JSON.stringify(out, null, 2))
    return 1
  }
  const pack = runNpmPack(ROOT)
  if (!pack.ok) {
    const out = { ok: false, id: null, entryCount: 0, skillReferenceFiles: 0, errors: [pack.error] }
    console.log(JSON.stringify(out, null, 2))
    return 1
  }
  const parsed = parsePackJson(pack.stdout)
  const checked = validatePackFiles(parsed.files, { expectedSkillRefs, rootExportPath })
  const errors = [...parsed.errors, ...checked.errors]
  const out = {
    ok: errors.length === 0,
    id: parsed.pkg?.id ?? null,
    entryCount: checked.entryCount,
    skillReferenceFiles: checked.skillReferenceFiles,
    errors,
  }
  console.log(JSON.stringify(out, null, 2))
  return out.ok ? 0 : 1
}

function selftest() {
  const expectedSkillRefs = discoverExpectedSkillReferences(ROOT)
  const samplePrefixFiles = [
    'plugins/ideo-scrum/skills/ideo-kernel/modes/empathize.md',
    'plugins/ideo-scrum/skills/ideo-kernel/methods/how-might-we.md',
    'plugins/ideo-scrum/skills/scrum-kernel/assets/scrum-guide-2020.md',
    'plugins/ideo-scrum/skills/sprint-kernel/events/scrum-event-sprint.md',
    'plugins/ideo-scrum/skills/sprint-kernel/methods/end-state-goal.md',
  ]
  const cleanFiles = Array.from(
    new Set([...REQUIRED_EXACT_PATHS, ...samplePrefixFiles, ...expectedSkillRefs]),
  ).sort()

  const failures = []
  let cases = 0

  const assertCase = (label, errors, expectSubstring) => {
    cases += 1
    if (!expectSubstring) {
      if (errors.length > 0) failures.push(`${label}: expected no errors, got ${JSON.stringify(errors)}`)
    } else if (!errors.some(e => e.includes(expectSubstring))) {
      failures.push(`${label}: expected error containing ${JSON.stringify(expectSubstring)}, got ${JSON.stringify(errors)}`)
    }
  }

  // 1. Clean baseline passes (includes plugins/ideo-scrum/skills/scrum-kernel/references/*.md without triggering root references/ ban)
  assertCase(
    'clean baseline with skills/*/references/ and root export',
    validatePackFiles(cleanFiles, { expectedSkillRefs, rootExportPath: './dsh/src/index.js' }).errors,
    null,
  )
  assertCase(
    'unpacked package.json exports["."] fails',
    validatePackFiles(cleanFiles, { expectedSkillRefs, rootExportPath: './dsh/src/missing-entry.js' }).errors,
    'missing packed package.json exports["."]',
  )

  // 2. Positive assertions: dropping required items must fail
  const requiredDropCases = [
    ['drop cordis.patch.yml', 'cordis.patch.yml', 'missing required packed file: cordis.patch.yml'],
    ['drop dsh/src/index.js', 'dsh/src/index.js', 'missing required packed file: dsh/src/index.js'],
    ['drop dsh/src/chunks.js', 'dsh/src/chunks.js', 'missing required packed file: dsh/src/chunks.js'],
    ['drop dsh/src/commitments.js', 'dsh/src/commitments.js', 'missing required packed file: dsh/src/commitments.js'],
    ['drop sprint-kernel SKILL.md', 'plugins/ideo-scrum/skills/sprint-kernel/SKILL.md', 'missing required packed file'],
    ['drop master command', 'plugins/ideo-scrum/commands/master.md', 'missing required packed file'],
    ['drop stakeholder agent', 'plugins/ideo-scrum/agents/stakeholder.md', 'missing required packed file'],
    ['drop sprint template', 'plugins/ideo-scrum/template/sprint-backlog-template.md', 'missing required packed file'],
    ['drop board template', 'plugins/ideo-scrum/board/scrum-board-template.html', 'missing required packed file'],
    ['drop board server', 'plugins/ideo-scrum/board/scrum-board-server.py', 'missing required packed file'],
    [
      'drop skill reference excerpt',
      expectedSkillRefs[0],
      `missing required skill reference excerpt: ${expectedSkillRefs[0]}`,
    ],
  ]
  for (const [label, dropPath, expectSub] of requiredDropCases) {
    const mutated = cleanFiles.filter(p => p !== dropPath)
    assertCase(label, validatePackFiles(mutated, { expectedSkillRefs }).errors, expectSub)
  }

  // 3. Negative assertions: injecting forbidden top-level roots or unauthorized dsh/ paths must fail
  const forbiddenInjectCases = [
    ['inject raws/', 'raws/01-test.md', 'forbidden path packed into bundle (raws/)'],
    ['inject bare raws', 'raws', 'forbidden path packed into bundle (raws/)'],
    ['inject backslash raws', 'raws\\01-test.md', 'forbidden path packed into bundle (raws/)'],
    ['inject root references/', 'references/guide.pdf', 'forbidden path packed into bundle (references/)'],
    ['inject scrum/', 'scrum/ProductBacklog.md', 'forbidden path packed into bundle (scrum/)'],
    ['inject scripts/', 'scripts/check_dsh.mjs', 'forbidden path packed into bundle (scripts/)'],
    ['inject .github/', '.github/workflows/ci.yml', 'forbidden path packed into bundle (.github/)'],
    ['inject .claude/', '.claude/settings.json', 'forbidden path packed into bundle (.claude/)'],
    ['inject .claude-plugin/', '.claude-plugin/marketplace.json', 'forbidden path packed into bundle (.claude-plugin/)'],
    ['inject docs/', 'docs/quick-start.md', 'forbidden path packed into bundle (docs/)'],
    ['inject Python bytecode', 'plugins/ideo-scrum/board/__pycache__/scrum-board-server.pyc', 'forbidden Python bytecode in bundle'],
    ['inject dsh/test/ file', 'dsh/test/bundle.test.mjs', 'unauthorized path under dsh/'],
    ['inject repeated dot-slash dsh/test/', '././dsh/test/extra.mjs', 'unauthorized path under dsh/'],
    ['inject legacy flat dsh/index.js', 'dsh/index.js', 'unauthorized path under dsh/'],
    ['inject unauthorized dsh/extra.js', 'dsh/extra.js', 'unauthorized path under dsh/'],
    ['inject test file inside dsh/src/', 'dsh/src/extra.test.mjs', 'unauthorized path under dsh/'],
    ['inject bare dsh', 'dsh', 'unauthorized path under dsh/'],
    ['inject unexpected plugin directory', 'plugins/other-plugin/SKILL.md', 'unexpected path under plugins/'],
    ['inject stray file under plugins/', 'plugins/stray.md', 'unexpected path under plugins/'],
  ]
  for (const [label, badPath, expectSub] of forbiddenInjectCases) {
    assertCase(
      label,
      validatePackFiles([...cleanFiles, badPath], { expectedSkillRefs }).errors,
      expectSub,
    )
  }

  // 4. Parser and structural guard assertions
  assertCase('invalid JSON stdout', parsePackJson('not json').errors, 'not valid JSON')
  assertCase('empty JSON array', parsePackJson('[]').errors, '1-element array')
  assertCase(
    'entryCount mismatch',
    parsePackJson(JSON.stringify([{ id: 'pkg@0.9.4', entryCount: 2, files: [{ path: 'package.json' }] }])).errors,
    'entryCount mismatch',
  )
  assertCase(
    'duplicate packed path',
    validatePackFiles([...cleanFiles, 'package.json'], { expectedSkillRefs }).errors,
    'duplicate packed path: package.json',
  )
  assertCase(
    'parent traversal path',
    validatePackFiles([...cleanFiles, '../escape.txt'], { expectedSkillRefs }).errors,
    'invalid packed path',
  )

  const summary = {
    selftest: failures.length === 0 ? 'ok' : 'failed',
    cases,
    failures,
  }
  console.log(JSON.stringify(summary, null, 2))
  return failures.length === 0 ? 0 : 1
}

function main(argv) {
  if (argv.length === 0) return checkLive()
  if (argv.length === 1 && argv[0] === '--selftest') return selftest()
  console.error(`Unknown arguments: ${argv.join(' ')} (expected none or --selftest)`)
  return 1
}

process.exit(main(process.argv.slice(2)))
