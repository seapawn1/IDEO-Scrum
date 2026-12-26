import { existsSync, readFileSync } from 'node:fs'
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
export const Config = Schema.object({
  rules: Schema.union([
    Schema.const('wiki').description('Enable IDEO-Scrum Wiki working conventions (default)'),
    Schema.const('memory').description('Backward-compatible alias for wiki'),
    Schema.const('off').description('Disable working conventions and unmount the wiki skill'),
  ]).default('wiki').description('Working conventions layer (non-volatile: changing this restarts the plugin and mounts or unmounts wiki).'),
})

const plugin = new URL('../plugins/ideo-scrum/', import.meta.url)
const wikiPlugin = new URL('../plugins/ideo-scrum-wiki/', import.meta.url)
const coreKernels = ['ideo-kernel', 'scrum-kernel', 'sprint-kernel']
export const roles = ['master', 'developer', 'supporter']
const defaultRules = 'wiki'
const ruleCarriers = {
  wiki: {
    id: 'wiki',
    label: 'Wiki',
    noun: 'the Wiki',
    url: new URL('skills/wiki/SKILL.md', wikiPlugin),
    companionSkills: [
      { id: 'second-opinion', url: new URL('skills/second-opinion/SKILL.md', wikiPlugin) },
    ],
    advisorUrl: new URL('agents/advisor.md', wikiPlugin),
  },
}
const carrierAliases = {
  wiki: 'wiki',
  memory: 'wiki',
}

const coreToolMapping = 'DSH host adapter: Use `skill` with `{"name":"<skill-name>"}` for Skill calls. Drop the `ideo-scrum:` prefix from the name. Resolve resources relative to the base directory of the skill that references them. To summon an outside read-only Stakeholder view, call `stakeholder` (passing one role card from `scrum/ProductBacklog.md` section 2.1 in `prompt`).'
const wikiToolMapping = 'DSH host adapter: Use `skill` with `{"name":"<skill-name>"}` for Skill calls. Drop the `ideo-scrum:` and `ideo-scrum-wiki:` prefixes from the name. Resolve resources relative to the base directory of the skill that references them. To summon an outside read-only Stakeholder view, call `stakeholder` (passing one role card from `scrum/ProductBacklog.md` section 2.1 in `prompt`). When an independent second opinion is needed, load `second-opinion` via `skill` first so it packages a bias-free brief and dispatches the read-only `advisor` subagent tool.'
const activeRouting = noun => `The IDEO and Scrum kernels and ${noun} are already loaded below, in full and in that order; do not call \`skill\` again for them or their continuation parts (\`*-2\`, \`*-3\`) while their text remains in this conversation. For Scrum Sprint work, load \`sprint-kernel\` and each continuation part it names (such as \`sprint-kernel-2\`), unless its full instructions are already in this conversation; whenever you or a subagent you brief load a split skill via \`skill\`, load its continuation parts in order too. Use \`read\` with an absolute file path based on the skill that named the resource, not a search of the project.`
const offRouting = 'The IDEO and Scrum kernels are already loaded below, in full and in that order; do not call `skill` again for them or their continuation parts (`*-2`, `*-3`) while their text remains in this conversation. The rules layer is switched off (`ideo-scrum rules-layer: off`): do not call `skill` for `wiki` (or any `wiki-*` part) or `second-opinion`, do not call `advisor`, do not `read` files under `plugins/ideo-scrum-wiki/`, and pass `ideo-scrum rules-layer: off` when briefing role subagents. For Scrum Sprint work, load `sprint-kernel` and each continuation part it names (such as `sprint-kernel-2`), unless its full instructions are already in this conversation; whenever you or a subagent you brief load a split skill via `skill`, load its continuation parts in order too. Use `read` with an absolute file path based on the kernel that named the resource, not a search of the project.'
const offContextText = 'ideo-scrum rules-layer: off. If you are working as an ideo-scrum role, do not call `skill` for `wiki` (or any `wiki-*` part) or `second-opinion`, do not call `advisor`, and do not `read` files under `plugins/ideo-scrum-wiki/`, and pass `ideo-scrum rules-layer: off` in role subagent briefs; when doing Scrum Sprint work and the full text of `sprint-kernel` (including any continuation parts) is not in this conversation (for example because the conversation was compacted), call `skill` with `{"name":"sprint-kernel"}` and each continuation part it names before going on.'

function sanitizeToken(text) {
  return text.replace(/[^A-Za-z0-9._-]/g, '?').slice(0, 32)
}

function fallbackCarrierMode(hasCarrier, reason) {
  if (hasCarrier(defaultRules)) {
    return {
      mode: defaultRules,
      warning: `ideo-scrum rules-layer: ${defaultRules} (${reason}; falling back to "${defaultRules}").`,
    }
  }
  return {
    mode: 'off',
    warning: `ideo-scrum rules-layer: off (${reason}; carrier "${defaultRules}" is not installed).`,
  }
}

export function resolveRules(
  config = {},
  env = process.env,
  hasCarrier = id => Boolean(ruleCarriers[id] && existsSync(ruleCarriers[id].url)),
) {
  const envTrimmed = typeof env?.IDEO_SCRUM_RULES === 'string' ? env.IDEO_SCRUM_RULES.trim() : ''
  const raw = envTrimmed !== '' ? envTrimmed : config?.rules
  if (raw === undefined || raw === null || raw === '') {
    if (hasCarrier(defaultRules)) return { mode: defaultRules, warning: '' }
    return { mode: 'off', warning: `ideo-scrum rules-layer: off (carrier "${defaultRules}" is not installed).` }
  }
  if (typeof raw !== 'string') {
    return fallbackCarrierMode(hasCarrier, `non-string config.rules; valid: "${defaultRules}", "off"`)
  }
  const token = raw.trim()
  if (token === '') {
    if (hasCarrier(defaultRules)) return { mode: defaultRules, warning: '' }
    return { mode: 'off', warning: `ideo-scrum rules-layer: off (carrier "${defaultRules}" is not installed).` }
  }
  if (token === 'off') return { mode: 'off', warning: '' }
  if (Object.hasOwn(carrierAliases, token)) {
    const target = carrierAliases[token]
    if (hasCarrier(target)) return { mode: target, warning: '' }
    return { mode: 'off', warning: `ideo-scrum rules-layer: off (carrier "${target}" is not installed).` }
  }
  return fallbackCarrierMode(hasCarrier, `unrecognized rules value "${sanitizeToken(token)}"; valid: "${defaultRules}", "off"`)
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

function readAgentBody(url) {
  const path = fileURLToPath(url)
  const raw = readFileSync(path, 'utf8')
  const match = /^(?:\uFEFF)?---\r?\n[\s\S]*?\r?\n---[ \t]*\r?\n/.exec(raw)
  if (!match) throw new Error(`Expected YAML frontmatter in ${path}`)
  return raw.slice(match[0].length)
}

export function createAdvisorPresetConfig(url = ruleCarriers.wiki.advisorUrl) {
  const body = readAgentBody(url)
  return {
    id: 'advisor',
    name: 'Advisor',
    description: 'Read-only independent second-opinion advisor that evaluates one open decision strictly from named files or labeled inline materials without editing files or running commands.',
    order: 21,
    plugins: [
      {
        id: 'persona',
        name: '@deepseek-ai/dsh-persona',
        config: {
          prefix: `DSH host adapter: Use \`read\` for Read calls when reading named files.\n\n${body}`,
        },
      },
      {
        id: 'agent-instructions',
        name: '@deepseek-ai/dsh-agent-instructions',
        config: {
          maxBytes: 65536,
        },
      },
      {
        id: 'time-context',
        name: '@deepseek-ai/dsh-time-context',
      },
      {
        id: 'tool-fs',
        name: '@deepseek-ai/dsh-tool-fs',
        config: {
          write: false,
          edit: false,
        },
      },
    ],
  }
}

export const ADVISOR_SUBAGENT_TOOL_CONFIG = Object.freeze({
  provider: 'spawn',
  toolName: 'advisor',
  agentPreset: 'advisor',
  maxDepth: 1,
  modelSelection: true,
})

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
  const rawEntries = [
    ...coreKernels.map(kernel => readEntry(new URL(`skills/${kernel}/SKILL.md`, plugin), kernel)),
    ...(carrier ? [
      readEntry(carrier.url, carrier.id),
      ...carrier.companionSkills.map(skill => readEntry(skill.url, skill.id)),
    ] : []),
  ]
  const modelEntries = rawEntries.flatMap(entry => expandModelSkill(entry))
  for (const entry of modelEntries) {
    ctx.effect(() => ctx.skills.register(entry))
  }
  const prelude = rolePrelude(rawEntries, carrier ? ['ideo-kernel', 'scrum-kernel', carrier.id] : ['ideo-kernel', 'scrum-kernel'])
  const toolMapping = carrier ? wikiToolMapping : coreToolMapping
  const routing = carrier ? activeRouting(carrier.noun) : offRouting
  for (const role of roles) {
    const entry = readEntry(new URL(`commands/${role}.md`, plugin), role)
    ctx.effect(() => ctx.skills.register({
      ...entry,
      invocation: { userInvocable: true, modelInvocable: false },
      content: `${toolMapping}\n${routing}\n\n${prelude}\n\n---\n\nRole instructions:\n${entry.content}`,
    }))
  }
  if (carrier && typeof ctx.inject === 'function') {
    const advisorPreset = createAdvisorPresetConfig(carrier.advisorUrl)
    ctx.inject(['loader', 'agentPresets'], child => {
      let active = true
      let unregisterPreset = null
      let toolFiber = null
      const warn = (prefix, err) => {
        const log = typeof child.logger === 'function' ? child.logger('ideo-scrum') : child.logger
        log?.warn?.(`${prefix}: ${err?.message ?? err}`)
      }
      const rollbackPreset = () => {
        const cleanup = unregisterPreset
        unregisterPreset = null
        if (cleanup) return cleanup()
      }
      child.effect(() => () => {
        active = false
        const fiber = toolFiber
        toolFiber = null
        try {
          if (fiber) {
            const res = fiber.dispose()
            if (res && typeof res.catch === 'function') {
              res.catch(err => warn('failed to dispose companion advisor tool fiber', err))
            }
          }
        } catch (err) {
          warn('failed to dispose companion advisor tool fiber', err)
        } finally {
          const cleanup = unregisterPreset
          unregisterPreset = null
          if (cleanup) return cleanup()
        }
      })
      ;(async () => {
        const unregister = await child.agentPresets.register(advisorPreset)
        if (!active || child.fiber?.uid === null) {
          await unregister()
          return
        }
        unregisterPreset = unregister
        try {
          const toolMod = await child.loader.import('@deepseek-ai/dsh-tool-subagent')
          if (!active || child.fiber?.uid === null) {
            await rollbackPreset()
            return
          }
          const ToolSubagent = typeof child.loader.unwrapExports === 'function'
            ? child.loader.unwrapExports(toolMod)
            : (toolMod?.default ?? toolMod)
          if (
            typeof ToolSubagent !== 'function'
            && (typeof ToolSubagent !== 'object' || ToolSubagent === null || typeof ToolSubagent.apply !== 'function')
          ) {
            throw new TypeError('Expected a valid Cordis plugin from @deepseek-ai/dsh-tool-subagent')
          }
          const mountedFiber = child.plugin(ToolSubagent, { ...ADVISOR_SUBAGENT_TOOL_CONFIG })
          if (mountedFiber?.inertia) await mountedFiber.inertia
          if (mountedFiber?.state === 3) {
            const fiberErr = mountedFiber.error ?? mountedFiber._error ?? new Error('advisor tool fiber entered failed state')
            try { await mountedFiber.dispose?.() } catch {}
            throw fiberErr
          }
          if (!active || child.fiber?.uid === null) {
            try { await mountedFiber?.dispose?.() } catch {}
            await rollbackPreset()
            return
          }
          toolFiber = mountedFiber
        } catch (error) {
          if (toolFiber) {
            const fiber = toolFiber
            toolFiber = null
            try { await fiber.dispose?.() } catch {}
          }
          await rollbackPreset()
          throw error
        }
      })().catch(error => {
        warn('failed to mount companion advisor', error)
      })
    })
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
  // the hint to call the active rules skill (and sprint-kernel during Sprint work) again lives here and not in the role routing, which the summary would swallow.
  if (carrier) {
    ctx.effect(() => ctx.systemPrompt.context({
      name: `ideo-scrum:${carrier.id}`,
      order: 120,
      interpolate: false,
      text: ({ agent }) => agent
        ? `ideo-scrum ${carrier.label}: if you are working as an ideo-scrum role: (1) when the full text of the \`${carrier.id}\` skill (including any continuation parts) is no longer in this conversation, for example because the conversation was compacted, call the \`skill\` tool with \`{"name":"${carrier.id}"}\` and each continuation part it names before going on; (2) when doing Scrum Sprint work and the full text of \`sprint-kernel\` (including any continuation parts) is not in this conversation (for example because the conversation was compacted), call \`skill\` with \`{"name":"sprint-kernel"}\` and each continuation part it names before going on.`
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
      text: ({ agent }) => (agent ? `${offContextText}${warning ? `\n${warning}` : ''}` : ''),
    }))
  }
}
