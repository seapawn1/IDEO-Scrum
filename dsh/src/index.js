import { readFileSync } from 'node:fs'
import { basename, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'
import { expandModelSkill } from './chunks.js'
import { readCommitments } from './commitments.js'

export function createFallbackSchema() {
  const make = (meta, validator) => {
    const fn = value => {
      const resolved = value === undefined || value === null ? fn.meta.default : value
      return validator(resolved, fn.meta)
    }
    fn.meta = { ...meta }
    fn.default = val => make({ ...fn.meta, default: val }, validator)
    fn.description = text => make({ ...fn.meta, description: text }, validator)
    fn.toJSON = () => ({ ...fn.meta })
    fn['~standard'] = {
      version: 1,
      vendor: 'ideo-scrum',
      validate(input) {
        try {
          return { value: fn(input) }
        } catch (error) {
          return { issues: [{ message: error?.message ?? String(error) }] }
        }
      },
    }
    return fn
  }
  return {
    const: literal => make({ type: 'const', value: literal }, val => {
      if (val !== literal) throw new TypeError(`expected ${JSON.stringify(literal)}, got ${JSON.stringify(val)}`)
      return val
    }),
    union: list => make({ type: 'union', list }, val => {
      for (const item of list) {
        try {
          return item(val)
        } catch {}
      }
      throw new TypeError(`value ${JSON.stringify(val)} did not match any union branch`)
    }),
    object: dict => make({ type: 'object', dict }, (val = {}) => {
      if (typeof val !== 'object' || val === null || Array.isArray(val)) {
        throw new TypeError(`expected object, got ${typeof val}`)
      }
      const out = { ...val }
      for (const [k, schema] of Object.entries(dict)) {
        out[k] = schema(val[k])
      }
      return out
    }),
  }
}

const Schema = await import('@deepseek-ai/schemastery').then(m => m.default ?? m, () => createFallbackSchema())

export const name = 'ideo-scrum'
export const inject = ['skills', 'systemPrompt', 'workingDirectory']
export const Config = Schema.object({})

const plugin = new URL('../../plugins/ideo-scrum/', import.meta.url)
const coreKernels = ['ideo-kernel', 'scrum-kernel', 'sprint-kernel']
export const roles = ['master', 'developer', 'supporter']

const toolMapping = 'DSH host adapter: Use `skill` with `{"name":"<skill-name>"}` for Skill calls. Drop the `ideo-scrum:` prefix from the name. Resolve resources relative to the base directory of the skill that references them. To summon an outside Stakeholder, call `stakeholder` (passing a role card from `scrum/ProductBacklog.md` `### Stakeholders` or one specific identity fitted to the current question in `prompt`).'
const roleRouting = 'The IDEO and Scrum kernels are already loaded below, in full and in that order; do not call `skill` again for them or their continuation parts (`*-2`, `*-3`) while their text remains in this conversation. For Scrum Sprint work, load `sprint-kernel` and each continuation part it names (such as `sprint-kernel-2`), unless its full instructions are already in this conversation; whenever you or a subagent you brief load a split skill via `skill`, load its continuation parts in order too. Use `read` with an absolute file path based on the skill that named the resource, not a search of the project.'
const coreContextText = 'ideo-scrum: if you are working as an ideo-scrum role: (1) when the full text of `ideo-kernel` or `scrum-kernel` (including any continuation parts) is no longer in this conversation, for example because the conversation was compacted, call `skill` with `{"name":"ideo-kernel"}` or `{"name":"scrum-kernel"}` and each continuation part it names before going on; (2) when doing Scrum Sprint work and the full text of `sprint-kernel` (including any continuation parts) is not in this conversation (for example because the conversation was compacted), call `skill` with `{"name":"sprint-kernel"}` and each continuation part it names before going on.'

function readEntry(url, skillName) {
  const path = fileURLToPath(url)
  const text = readFileSync(path, 'utf8')
  const match = /^(?:\uFEFF)?---\r?\n(.*?)\r?\n---[ \t]*\r?\n/s.exec(text)
  // The shared headers use one double-quoted, JSON-compatible description line.
  const description = match?.[1].match(/^description:[ \t]*("[^\r\n]*")[ \t]*\r?$/m)
  if (!description) throw new Error(`Expected a quoted description in ${path}`)
  const declaredName = match[1].match(/^name:[ \t]*([a-z-]+)[ \t]*\r?$/m)?.[1]
  if (basename(path) === 'SKILL.md' && declaredName !== skillName) {
    throw new Error(`Expected skill ${skillName} in ${path}`)
  }
  return {
    name: skillName,
    description: JSON.parse(description[1]),
    path,
    resourceBase: { kind: 'directory', path: dirname(path) },
    source: 'runtime',
    content: text.slice(match[0].length),
  }
}

function rolePrelude(entries) {
  return coreKernels.slice(0, 2).map(name => entries.find(entry => entry.name === name)).map(entry => [
    `Preloaded kernel: ${entry.name}`,
    `Base directory: ${entry.resourceBase.path.replaceAll('\\', '/')}`,
    entry.content,
  ].join('\n')).join('\n\n---\n\n')
}

export function apply(ctx) {
  const rawEntries = coreKernels.map(kernel => readEntry(new URL(`skills/${kernel}/SKILL.md`, plugin), kernel))
  const modelEntries = rawEntries.flatMap(entry => expandModelSkill(entry))
  for (const entry of modelEntries) {
    ctx.effect(() => ctx.skills.register(entry))
  }
  const prelude = rolePrelude(rawEntries)
  for (const role of roles) {
    const entry = readEntry(new URL(`commands/${role}.md`, plugin), role)
    ctx.effect(() => ctx.skills.register({
      ...entry,
      invocation: { userInvocable: true, modelInvocable: false },
      content: `${toolMapping}\n${roleRouting}\n\n${prelude}\n\n---\n\nRole instructions:\n${entry.content}`,
    }))
  }
  // DSH owns admission, deduplication and replay of named runtime snapshots.
  ctx.effect(() => ctx.systemPrompt.context({
    name: 'ideo-scrum:commitments',
    order: 130,
    interpolate: false,
    text: ({ agent }) => {
      if (!agent || process.env.IDEO_SCRUM_COMMITMENTS === 'off') return ''
      return readCommitments(ctx.workingDirectory.get(agent.session))
    },
  }))
  // DSH replays a named runtime context every turn, also after compaction has replaced role text with a summary;
  // keep it conditional on active ideo-scrum role work so fresh agents are never told kernels are already loaded below.
  ctx.effect(() => ctx.systemPrompt.context({
    name: 'ideo-scrum:core',
    order: 120,
    interpolate: false,
    text: ({ agent }) => (agent ? coreContextText : ''),
  }))
}
