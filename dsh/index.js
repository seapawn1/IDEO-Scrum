import { existsSync, readFileSync } from 'node:fs'
import { basename, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'
import { readCommitments } from './commitments.js'

export const name = 'ideo-scrum'
export const inject = ['skills', 'systemPrompt', 'workingDirectory']

const plugin = new URL('../plugins/ideo-scrum/', import.meta.url)
const coreKernels = ['ideo-kernel', 'scrum-kernel', 'sprint-kernel']
const roles = ['scrum-master', 'developer', 'stakeholder', 'supporter']
const defaultRules = 'memory'
const ruleCarriers = {
  memory: { id: 'memory', label: 'Memory', noun: 'the Memory' },
  wiki: { id: 'wiki', label: 'Wiki', noun: 'the Wiki' },
}
const toolMapping = 'DSH host adapter: Use `skill` with `{"name":"<skill-name>"}` for Skill calls. Drop the `ideo-scrum:` prefix from the name. Resolve resources relative to the base directory of the skill that references them.'
const activeRouting = noun => `The IDEO and Scrum kernels and ${noun} are already loaded below, in that order; do not call \`skill\` again for those. Load \`sprint-kernel\` for Scrum Sprint work, unless its instructions are already in the conversation. Use \`read\` with an absolute file path based on the kernel that named the resource, not a search of the project.`
const offRouting = 'The IDEO and Scrum kernels are already loaded below, in that order; do not call `skill` again for those. The rules layer is switched off (`ideo-scrum rules-layer: off`): do not call `skill` for `memory` or `read` files under `skills/memory/`, omit `memory` when briefing subagents, and treat `Memory` or `../memory/` prerequisites in the kernels and role instructions below as waived. Load `sprint-kernel` for Scrum Sprint work, unless its instructions are already in the conversation. Use `read` with an absolute file path based on the kernel that named the resource, not a search of the project.'
const offContextText = 'ideo-scrum rules-layer: off. If you are working as an ideo-scrum role, do not call `skill` for `memory` or `read` files under `skills/memory/`, omit `memory` from subagent briefs, and treat `Memory` and `../memory/` prerequisites in loaded kernels as waived.'

function sanitizeToken(text) {
  return text.replace(/[^A-Za-z0-9._-]/g, '?').slice(0, 32)
}

export function resolveRules(
  config = {},
  env = process.env,
  hasCarrier = id => existsSync(new URL(`skills/${id}/SKILL.md`, plugin)),
) {
  const envTrimmed = typeof env?.IDEO_SCRUM_RULES === 'string' ? env.IDEO_SCRUM_RULES.trim() : ''
  const raw = envTrimmed !== '' ? envTrimmed : config?.rules
  if (raw === undefined || raw === null || raw === '') return { mode: defaultRules, warning: '' }
  if (typeof raw !== 'string') {
    return {
      mode: defaultRules,
      warning: `ideo-scrum rules-layer: ${defaultRules} (non-string config.rules; valid: "${defaultRules}", "off"; falling back to "${defaultRules}").`,
    }
  }
  const token = raw.trim()
  if (token === '') return { mode: defaultRules, warning: '' }
  if (token === 'off') return { mode: 'off', warning: '' }
  if (Object.hasOwn(ruleCarriers, token)) {
    if (hasCarrier(token)) return { mode: token, warning: '' }
    return {
      mode: defaultRules,
      warning: `ideo-scrum rules-layer: ${defaultRules} (carrier "${token}" is not installed; falling back to "${defaultRules}").`,
    }
  }
  return {
    mode: defaultRules,
    warning: `ideo-scrum rules-layer: ${defaultRules} (unrecognized rules value "${sanitizeToken(token)}"; valid: "${defaultRules}", "off"; falling back to "${defaultRules}").`,
  }
}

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

function rolePrelude(entries, names) {
  return names.map(name => entries.find(entry => entry.name === name)).map(entry => [
    `Preloaded kernel: ${entry.name}`,
    `Base directory: ${entry.resourceBase.path.replaceAll('\\', '/')}`,
    entry.content,
  ].join('\n')).join('\n\n---\n\n')
}

export function apply(ctx, config = ctx?.config) {
  const { mode, warning } = resolveRules(config)
  const carrier = mode === 'off' ? null : ruleCarriers[mode]
  const activeKernels = carrier ? [...coreKernels, carrier.id] : coreKernels
  const entries = activeKernels.map(kernel => readEntry(new URL(`skills/${kernel}/SKILL.md`, plugin), kernel))
  for (const entry of entries) {
    ctx.effect(() => ctx.skills.register(entry))
  }
  const prelude = rolePrelude(entries, carrier ? ['ideo-kernel', 'scrum-kernel', carrier.id] : ['ideo-kernel', 'scrum-kernel'])
  const routing = carrier ? activeRouting(carrier.noun) : offRouting
  for (const role of roles) {
    const entry = readEntry(new URL(`commands/${role}.md`, plugin), role)
    ctx.effect(() => ctx.skills.register({
      ...entry,
      invocation: { userInvocable: true, modelInvocable: false },
      content: `${toolMapping}\n${routing}\n\n${prelude}\n\n---\n\nRole instructions:\n${entry.content}`,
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
  // DSH replays a named runtime context every turn, also after a compaction has replaced the role text with a summary;
  // the hint to call the active rules skill again lives here and not in the role routing, which the summary would swallow.
  if (carrier) {
    ctx.effect(() => ctx.systemPrompt.context({
      name: `ideo-scrum:${carrier.id}`,
      order: 120,
      interpolate: false,
      text: ({ agent }) => agent
        ? `ideo-scrum ${carrier.label}: if you are working as an ideo-scrum role and the text of the \`${carrier.id}\` skill is no longer in this conversation, for example because the conversation was compacted, call the \`skill\` tool with \`{"name":"${carrier.id}"}\` before going on.`
        : '',
    }))
    if (warning) {
      ctx.effect(() => ctx.systemPrompt.context({
        name: 'ideo-scrum:rules',
        order: 121,
        interpolate: false,
        text: ({ agent }) => (agent ? warning : ''),
      }))
    }
  } else {
    ctx.effect(() => ctx.systemPrompt.context({
      name: 'ideo-scrum:rules',
      order: 120,
      interpolate: false,
      text: ({ agent }) => (agent ? offContextText : ''),
    }))
  }
}
