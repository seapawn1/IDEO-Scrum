import assert from 'node:assert/strict'
import { mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { apply } from '../src/index.js'
import {
  DSH_CATALOG_MAX_LENGTH,
  DSH_PRUNER_THRESHOLD_CP,
  normalizeCatalogDescription,
} from '../src/chunks.js'

export const root = fileURLToPath(new URL('../../', import.meta.url))
export const plugin = join(root, 'plugins', 'ideo-scrum')
export const roles = ['master', 'developer', 'supporter']
export const kernels = ['ideo-kernel', 'scrum-kernel', 'sprint-kernel']
export const legacySmRole = 'scrum-' + 'master'
export const legacySprintArchiveDir = 'scrum/' + 'sprint'
export const retiredWiki = 'wi' + 'ki'
export const retiredRulesLayer = 'rules' + '-layer'
export const retiredCompanion = 'ideo-scrum-' + retiredWiki
export const retiredSecondOpinion = 'second-' + 'opinion'
export const retiredAdvisor = 'advi' + 'sor'

export function skillFile(baseName) {
  return join(plugin, 'skills', baseName, 'SKILL.md')
}

export function skillDirOf(baseName) {
  return dirname(skillFile(baseName))
}

export function walkMd(dir) {
  return readdirSync(dir, { withFileTypes: true }).flatMap(ent => {
    const full = join(dir, ent.name)
    return ent.isDirectory() ? walkMd(full) : ent.isFile() && ent.name.endsWith('.md') ? [full] : []
  })
}

export function mount(config) {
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

export function fixture(t) {
  const dir = mkdtempSync(join(tmpdir(), 'ideo-scrum-dsh-'))
  t.after(() => rmSync(dir, { recursive: true, force: true }))
  return { dir, put: (path, text) => {
    const dest = join(dir, path)
    mkdirSync(dirname(dest), { recursive: true })
    writeFileSync(dest, text)
  } }
}

export function canonical(path) {
  const [, description, content] = /^---\r?\n(?:name: [^\r\n]+\r?\n)?description: (.+)\r?\n(?:argument-hint: [^\r\n]+\r?\n)?---\r?\n([\s\S]*)$/.exec(readFileSync(path, 'utf8'))
  return { description: JSON.parse(description), content }
}

export function catalogDescription(value, maxLength = DSH_CATALOG_MAX_LENGTH) {
  const normalized = normalizeCatalogDescription(value)
  return normalized.length <= maxLength ? normalized : `${normalized.slice(0, maxLength - 3)}...`
}

export function simulatePruner(text, threshold = DSH_PRUNER_THRESHOLD_CP, head = 4096, tail = 1024) {
  const pts = Array.from(text)
  if (pts.length <= threshold) return null
  return `${pts.slice(0, head).join('')}\n\n[... tool result middle pruned ...]\n\n${pts.slice(pts.length - tail).join('')}`
}

export function reassembleChunks(entries) {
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

export function collectParts(skills, baseName) {
  const parts = []
  if (skills.has(baseName)) parts.push(skills.get(baseName))
  for (let k = 2; skills.has(`${baseName}-${k}`); k++) {
    parts.push(skills.get(`${baseName}-${k}`))
  }
  return parts
}

