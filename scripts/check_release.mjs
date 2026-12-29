#!/usr/bin/env node
/**
 * Check release version and changelog alignment without changing files.
 *
 * Usage:
 *   node scripts/check_release.mjs
 *   node scripts/check_release.mjs --tag vX.Y.Z
 *   node scripts/check_release.mjs --selftest
 */
import { readFileSync } from 'node:fs'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'

const ROOT = fileURLToPath(new URL('../', import.meta.url))
const SEMVER = /^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$/

function extractReadmeVersions(text) {
  const firstLines = text.replace(/\r\n?/g, '\n').split('\n').slice(0, 12).join('\n')
  return [...firstLines.matchAll(/\*\*v(\d+\.\d+\.\d+)\*\*/g)].map(m => m[1])
}

function extractChangelogVersions(text) {
  const normalized = text.replace(/\r\n?/g, '\n')
  return [...normalized.matchAll(/^## \[(\d+\.\d+\.\d+)\](?:\([^)\n]+\)|\[[^\]\n]*\])?(?:\s|$)/gm)].map(m => m[1])
}

function validateRelease(data, tag = '') {
  const errors = []
  const readmeFields = [
    ['README.md', data.readmeEnVersions ?? (data.readmeEnVersion === undefined ? [] : [data.readmeEnVersion])],
    ['README.zh-CN.md', data.readmeZhVersions ?? (data.readmeZhVersion === undefined ? [] : [data.readmeZhVersion])],
  ]
  const resolvedReadme = {}
  for (const [source, found] of readmeFields) {
    if (!Array.isArray(found) || found.length !== 1) {
      errors.push(`${source}: expected exactly one **vX.Y.Z** version marker in header, found ${Array.isArray(found) ? found.length : 0}`)
      resolvedReadme[source] = undefined
    } else {
      resolvedReadme[source] = found[0]
    }
  }
  const versions = [
    ['plugin.json', data.pluginVersion],
    ['package.json', data.packageVersion],
    ['README.md', resolvedReadme['README.md']],
    ['README.zh-CN.md', resolvedReadme['README.zh-CN.md']],
  ]

  for (const [source, version] of versions) {
    if (typeof version !== 'string' || !SEMVER.test(version)) {
      errors.push(`${source}: missing valid x.y.z version`)
    }
  }
  const knownVersions = [...new Set(versions.map(([, version]) => version).filter(v => typeof v === 'string'))]
  if (knownVersions.length > 1) {
    errors.push(`version mismatch: ${versions.map(([name, version]) => `${name}=${version ?? 'missing'}`).join(', ')}`)
  }

  if (data.pluginName !== 'ideo-scrum') errors.push(`plugin.json: expected name ideo-scrum, got ${data.pluginName ?? 'missing'}`)
  if (data.packageName !== '@seapawn/ideo-scrum') {
    errors.push(`package.json: expected name @seapawn/ideo-scrum, got ${data.packageName ?? 'missing'}`)
  }
  if (data.marketplacePluginCount !== 1 || data.marketplacePluginName !== 'ideo-scrum' ||
      data.marketplacePluginSource !== './plugins/ideo-scrum') {
    errors.push('marketplace.json: expected exactly one ideo-scrum plugin sourced from ./plugins/ideo-scrum')
  }

  const currentVersion = data.pluginVersion
  if (!data.changelogVersions.length) {
    errors.push('CHANGELOG.md: no release heading found')
  } else if (!SEMVER.test(data.changelogVersions[0])) {
    errors.push(`CHANGELOG.md: newest release ${data.changelogVersions[0]} is not a valid x.y.z version`)
  } else if (data.changelogVersions[0] !== currentVersion) {
    errors.push(`CHANGELOG.md: newest release ${data.changelogVersions[0]} does not match plugin version ${currentVersion}`)
  }

  if (tag) {
    const expectedTag = `v${currentVersion}`
    if (tag !== expectedTag) errors.push(`tag ${tag} does not match plugin version ${currentVersion} (expected ${expectedTag})`)
  }
  return { ok: errors.length === 0, version: currentVersion ?? null, tag: tag || null, errors }
}

function releaseData(root = ROOT) {
  const readJson = file => JSON.parse(readFileSync(join(root, file), 'utf8'))
  const plugin = readJson('plugins/ideo-scrum/.claude-plugin/plugin.json')
  const pkg = readJson('package.json')
  const marketplace = readJson('.claude-plugin/marketplace.json')
  const readmeEnVersions = extractReadmeVersions(readFileSync(join(root, 'README.md'), 'utf8'))
  const readmeZhVersions = extractReadmeVersions(readFileSync(join(root, 'README.zh-CN.md'), 'utf8'))
  const changelogVersions = extractChangelogVersions(readFileSync(join(root, 'CHANGELOG.md'), 'utf8'))
  const plugins = Array.isArray(marketplace.plugins) ? marketplace.plugins : []
  return {
    pluginName: plugin.name,
    pluginVersion: plugin.version,
    packageName: pkg.name,
    packageVersion: pkg.version,
    marketplacePluginCount: plugins.length,
    marketplacePluginName: plugins[0]?.name,
    marketplacePluginSource: plugins[0]?.source,
    readmeEnVersions,
    readmeZhVersions,
    changelogVersions,
  }
}

function selftest() {
  const clean = {
    pluginName: 'ideo-scrum',
    pluginVersion: '1.2.3',
    packageName: '@seapawn/ideo-scrum',
    packageVersion: '1.2.3',
    marketplacePluginCount: 1,
    marketplacePluginName: 'ideo-scrum',
    marketplacePluginSource: './plugins/ideo-scrum',
    readmeEnVersions: ['1.2.3'],
    readmeZhVersions: ['1.2.3'],
    changelogVersions: ['1.2.3', '1.2.2'],
  }
  const cases = [
    ['aligned release passes', clean, '', false],
    ['package version mismatch fails', { ...clean, packageVersion: '1.2.2' }, '', true],
    ['missing README version fails', { ...clean, readmeZhVersions: [] }, '', true],
    ['multiple conflicting README versions fail', {
      ...clean,
      readmeEnVersions: extractReadmeVersions('# IDEO-Scrum\n\nSummary **v1.2.3** (prev **v1.2.2**)\n'),
    }, '', true],
    ['duplicate marketplace plugin fails', { ...clean, marketplacePluginCount: 2 }, '', true],
    ['newest changelog mismatch fails', { ...clean, changelogVersions: ['1.2.2', '1.2.3'] }, '', true],
    ['inline markdown-linked changelog heading passes', {
      ...clean,
      changelogVersions: extractChangelogVersions('# Changelog\n\n## [1.2.3](https://example.com/releases/tag/v1.2.3) — 2026-12-29\n'),
    }, 'v1.2.3', false],
    ['reference markdown-linked changelog heading passes', {
      ...clean,
      changelogVersions: extractChangelogVersions('# Changelog\n\n## [1.2.3][v1.2.3] — 2026-12-29\n'),
    }, 'v1.2.3', false],
    ['collapsed reference-linked changelog heading passes', {
      ...clean,
      changelogVersions: extractChangelogVersions('# Changelog\n\n## [1.2.3][] — 2026-12-29\n'),
    }, 'v1.2.3', false],
    ['mismatched tag fails', clean, 'v1.2.2', true],
    ['matching tag passes', clean, 'v1.2.3', false],
    ['leading zero version fails', {
      ...clean,
      pluginVersion: '01.2.3',
      packageVersion: '01.2.3',
      readmeEnVersions: ['01.2.3'],
      readmeZhVersions: ['01.2.3'],
      changelogVersions: ['01.2.3'],
    }, 'v01.2.3', true],
  ]
  const failures = []
  for (const [label, data, tag, shouldFail] of cases) {
    const result = validateRelease(data, tag)
    if (result.ok === shouldFail) failures.push(`${label}: got ${JSON.stringify(result)}`)
  }
  const summary = { selftest: failures.length ? 'failed' : 'ok', cases: cases.length, failures }
  console.log(JSON.stringify(summary, null, 2))
  return failures.length ? 1 : 0
}

function main(argv) {
  if (argv.length === 1 && argv[0] === '--selftest') return selftest()
  let tag = ''
  if (argv.length === 2 && argv[0] === '--tag' && argv[1]) tag = argv[1]
  else if (argv.length !== 0) {
    console.error('Usage: node scripts/check_release.mjs [--tag vX.Y.Z | --selftest]')
    return 2
  }
  try {
    const result = validateRelease(releaseData(), tag)
    console.log(JSON.stringify(result, null, 2))
    return result.ok ? 0 : 1
  } catch (error) {
    console.log(JSON.stringify({ ok: false, version: null, tag: tag || null, errors: [error.message] }, null, 2))
    return 1
  }
}

process.exitCode = main(process.argv.slice(2))
