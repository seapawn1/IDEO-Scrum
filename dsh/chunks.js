export const DSH_CATALOG_MAX_LENGTH = 500
export const DSH_PRUNER_THRESHOLD_CP = 8192
export const DEFAULT_CHUNK_BUDGET_CP = 7200
export const MIN_CHUNK_BUDGET_CP = 1000
const BANNER_RESERVE_CP = 260

export const DSH_COMPACT_DESCRIPTIONS = Object.freeze({
  'ideo-kernel': 'Use when brainstorming or diverging, framing problems, goals or journey maps, understanding users, making rough disposable prototypes, testing user reactions (even without IDEO), or for IDEO, five modes/five-stage method, named design-thinking methods, IdeoBacklog.md, or what people want or counts as good. Invoke before answering. Covers Empathize, Define, Ideate, Prototype, Test (interviews, POV, HMW); prototypes are never formal Increments. Does not itself summon Scrum.',
  'scrum-kernel': 'Use only when summoned: a role command, naming ideo-scrum or scrum-kernel, or creating/editing ProductBacklog.md (product log/产品日志), SprintBacklog.md (sprint log/冲刺日志), or IdeoBacklog.md (IDEO log/IDEO 日志). Invoke before answering. General Scrum, Product Backlog, Goal, DoD or role questions without a summons: answer normally without loading. Pair with ideo-kernel and references/; covers Product, Product Goal, DoD, roles and artifacts, not running a Sprint (sprint-kernel).',
  'sprint-kernel': 'Use only when summoned to open, run, resume or close a Sprint: a role command for Sprint work, naming ideo-scrum or sprint-kernel, or creating/editing ProductBacklog.md (product log/产品日志) or SprintBacklog.md (sprint log/冲刺日志) for a Sprint. Invoke before answering. General Sprint, Goal, Planning, Review or Retro questions alone: answer normally without loading. Use scrum-kernel and read events/ sources first; covers Why, What, How, Increment, Test and close (no end date).',
  'second-opinion': 'Use ONLY when the user explicitly asks for an independent second opinion, second view, or fresh outside check (e.g., "get a second opinion", "帮我找第二意见", "用 second-opinion 看看", or /second-opinion). Packages only the neutral open decision, constraints, and clean primary materials (stripping prior opinions, drafts, and leanings) and dispatches a fresh read-only advisor subagent at top reasoning effort. NEVER invoke proactively for routine chat or code review.',
})

export const cpLen = text => Array.from(text).length
export const normalizeCatalogDescription = value => value.replaceAll(/\s+/g, ' ').trim()

function escapeAttr(value) {
  return value.replaceAll('&', '&amp;').replaceAll('"', '&quot;').replaceAll('<', '&lt;')
}

function escapeText(value) {
  return value.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;')
}

export function renderDshSkillContent(skill) {
  const basePath = skill.resourceBase?.path ?? ''
  return [
    `<skill_content name="${escapeAttr(skill.name)}">`,
    '<skill_resources>',
    `Base directory for this skill: ${escapeText(basePath)}`,
    'Resolve relative paths mentioned by this skill against the base directory before using them. Load referenced resources only as needed.',
    '</skill_resources>',
    '',
    '<skill_instructions>',
    skill.content,
    '</skill_instructions>',
    '</skill_content>',
  ].join('\n')
}

export function effectiveChunkBudget(skillName, resourceBasePath, preferredBudget = DEFAULT_CHUNK_BUDGET_CP) {
  const wrapperCp = 289 + cpLen(escapeAttr(`${skillName}-99`)) + cpLen(escapeText(String(resourceBasePath ?? '')))
  const bannerReserve = Math.max(BANNER_RESERVE_CP, 135 + 4 * cpLen(String(skillName ?? '')))
  const budget = Math.min(preferredBudget, DSH_PRUNER_THRESHOLD_CP - 1 - wrapperCp - bannerReserve)
  if (!Number.isInteger(budget) || budget < MIN_CHUNK_BUDGET_CP) {
    throw new RangeError(
      `ideo-scrum DSH chunk budget too small (${budget} cp < ${MIN_CHUNK_BUDGET_CP}) for skill "${skillName}" at "${resourceBasePath}"`,
    )
  }
  return budget
}

const openFence = line => /^ {0,3}(`{3,})([^`]*)$|^ {0,3}(~{3,})(.*)$/.exec(line)
const isClose = (line, ch, n) => new RegExp(`^ {0,3}${ch}{${n},}[ \\t]*$`).test(line)
const isHr = line => /^ {0,3}(?:-[ \t]*){3,}$/.test(line)
const hasPipe = line => line.replace(/`+[^`]*`+/g, '').replace(/\\\|/g, '').includes('|')
const isSep = line => line.includes('|')
  && line.trim().replace(/^\||\|$/g, '').split('|').every(cell => /^[ \t]*:?-+:?[ \t]*$/.test(cell))

export function splitSkillBody(raw, budget = DEFAULT_CHUNK_BUDGET_CP) {
  if (!Number.isInteger(budget) || budget < MIN_CHUNK_BUDGET_CP) {
    throw new RangeError(`splitSkillBody budget must be an integer >= ${MIN_CHUNK_BUDGET_CP} (got ${budget})`)
  }
  const norm = String(raw ?? '').replace(/\r\n?/g, '\n').trim()
  if (!norm) return ['']
  const lines = norm.split('\n')
  const blocks = []
  const isTbl = i => i + 1 < lines.length
    && !/^ {0,3}[#>]/.test(lines[i])
    && hasPipe(lines[i])
    && isSep(lines[i + 1])
    && cpLen(lines[i]) + cpLen(lines[i + 1]) < budget - 360

  for (let i = 0; i < lines.length;) {
    if (!lines[i].trim()) {
      i++
      continue
    }
    const start = i
    const prevNonPara = i === 0 || !lines[i - 1].trim() || blocks.at(-1)?.kind === 'table' || blocks.at(-1)?.kind === 'fence'
    const fm = openFence(lines[i])
    const hm = !fm && /^ {0,3}## (?!#)(.+?)(?:[ \t]+#+)?[ \t]*$/.exec(lines[i])
    if (fm) {
      const tok = fm[1] || fm[3]
      const ch = tok[0]
      const n = tok.length
      i++
      while (i < lines.length && !isClose(lines[i], ch, n)) i++
      const inner = lines.slice(start + 1, i)
      const close = ch.repeat(n)
      const closed = i < lines.length
      if (closed) i++
      const unclosedClose = closed ? '' : close
      blocks.push(cpLen(lines[start]) + n < budget - 200
        ? { kind: 'fence', start, end: i, open: `${lines[start]}\n`, close: inner.length ? `\n${close}` : close, rows: inner.length ? inner : [''], unclosedClose }
        : { kind: 'plain', start, end: i, open: '', close: '', rows: [lines[start], ...inner, close], unclosedClose })
    } else if (hm) {
      blocks.push({ kind: 'h2', start, end: ++i, h2: Array.from(hm[1].trim()).slice(0, 120).join(''), open: '', close: '', rows: [lines[start]] })
    } else if (prevNonPara && isHr(lines[i])) {
      blocks.push({ kind: 'hr', start, end: ++i, open: '', close: '', rows: [lines[start]] })
    } else if (isTbl(i)) {
      const open = `${lines[i]}\n${lines[i + 1]}\n`
      const rows = []
      i += 2
      while (i < lines.length && lines[i].trim() && hasPipe(lines[i]) && !openFence(lines[i]) && !/^ {0,3}#{1,6} /.test(lines[i]) && !isHr(lines[i])) {
        rows.push(lines[i++])
      }
      blocks.push(rows.length
        ? { kind: 'table', start, end: i, open, close: '', rows }
        : { kind: 'plain', start, end: i, open: '', close: '', rows: lines.slice(start, i) })
    } else {
      i++
      while (i < lines.length && lines[i].trim() && !openFence(lines[i]) && !/^ {0,3}## (?!#)/.test(lines[i]) && !isTbl(i)) i++
      const rows = lines.slice(start, i)
      const isAttr = rows.every(l => l.trimStart().startsWith('>'))
        && rows.some(l => /^>[ \t]*(?:Source|License):/i.test(l.trimStart()))
      blocks.push({ kind: isAttr ? 'attr' : 'plain', start, end: i, open: '', close: '', rows })
    }
  }

  const secs = [{ h2: 'Section', list: [] }]
  for (let i = 0; i < blocks.length; i++) {
    const startsH2 = blocks[i].kind === 'h2'
      || (blocks[i].kind === 'attr' && blocks[i + 1]?.kind === 'h2')
      || (blocks[i].kind === 'hr' && (blocks[i + 1]?.kind === 'h2' || (blocks[i + 1]?.kind === 'attr' && blocks[i + 2]?.kind === 'h2')))
    if (startsH2 && secs.at(-1).list.some(b => b.kind !== 'hr' && b.kind !== 'attr')) {
      secs.push({ h2: 'Section', list: [] })
    }
    if (blocks[i].kind === 'h2') secs.at(-1).h2 = blocks[i].h2
    secs.at(-1).list.push(blocks[i])
  }

  const units = []
  for (const sec of secs) {
    const last = sec.list.at(-1)
    const rawSec = lines.slice(sec.list[0].start, last.end).join('\n').trim() + (last?.unclosedClose ? `\n${last.unclosedClose}` : '')
    if (cpLen(rawSec) <= budget) {
      units.push(rawSec)
      continue
    }
    const cont = `## ${sec.h2} (continued)\n\n`
    const local = []
    let cur = ''
    let hasBody = false
    const flush = () => {
      if (cur) {
        local.push(cur)
        cur = ''
        hasBody = false
      }
    }
    for (const b of sec.list) {
      const meta = b.kind === 'hr' || b.kind === 'attr' || b.kind === 'h2'
        || (b.kind === 'plain' && b.rows.length === 1 && /^ {0,3}#{3,6} /.test(b.rows[0]))
      const whole = `${b.open}${b.rows.join('\n')}${b.close}`
      const fitCur = cur ? `${cur}\n\n${whole}` : `${local.length ? cont : ''}${whole}`
      if (cpLen(fitCur) <= budget) {
        cur = fitCur
        hasBody = hasBody || !meta
        continue
      }
      if (b.kind !== 'table' && hasBody && cpLen(`${cont}${whole}`) <= budget) {
        flush()
        cur = `${cont}${whole}`
        hasBody = !meta
        continue
      }
      for (let r = 0; r < b.rows.length;) {
        const pfx = cur ? `${cur}\n\n${b.open}` : `${local.length ? cont : ''}${b.open}`
        if (cpLen(pfx) + cpLen(b.rows[r]) + cpLen(b.close) <= budget) {
          let t = pfx + b.rows[r++]
          while (r < b.rows.length && cpLen(t) + 1 + cpLen(b.rows[r]) + cpLen(b.close) <= budget) {
            t += `\n${b.rows[r++]}`
          }
          cur = t + b.close
          hasBody = true
          if (r < b.rows.length) flush()
        } else if (
          hasBody
          || (cur && (cpLen(`${cont}${b.open}${b.rows[r]}${b.close}`) <= budget || cpLen(pfx) + cpLen(b.close) + 1 > budget))
        ) {
          flush()
        } else {
          for (let pts = Array.from(b.rows[r++]), k = 0; k < pts.length || !pts.length;) {
            const p = cur ? `${cur}\n\n${b.open}` : `${local.length ? cont : ''}${b.open}`
            const take = Math.max(1, budget - cpLen(p) - cpLen(b.close))
            const seg = pts.slice(k, k + take).join('')
            k += take
            cur = ''
            hasBody = false
            if (k < pts.length) local.push(p + seg + b.close)
            else {
              let t = p + seg
              while (r < b.rows.length && cpLen(t) + 1 + cpLen(b.rows[r]) + cpLen(b.close) <= budget) {
                t += `\n${b.rows[r++]}`
              }
              cur = t + b.close
              hasBody = true
              if (r < b.rows.length) flush()
              break
            }
          }
        }
      }
    }
    flush()
    units.push(...local)
  }

  return units.reduce((acc, unit) => {
    if (acc.length && cpLen(acc.at(-1)) + 2 + cpLen(unit) <= budget) {
      acc[acc.length - 1] += `\n\n${unit}`
    } else {
      acc.push(unit)
    }
    return acc
  }, [])
}

export function continuationDescription(baseName, part, total) {
  const prev = part === 2 ? baseName : `${baseName}-${part - 1}`
  return `Use only when continuing ${baseName} (part ${part}/${total}) right after ${prev}, or reloading ${baseName} after compaction; never load standalone.`
}

export function expandModelSkill(entry, descriptions = DSH_COMPACT_DESCRIPTIONS, preferredBudget = DEFAULT_CHUNK_BUDGET_CP) {
  const description = Object.hasOwn(descriptions, entry.name) ? descriptions[entry.name] : entry.description
  const normDesc = normalizeCatalogDescription(String(description ?? ''))
  if (!normDesc || normDesc.length > DSH_CATALOG_MAX_LENGTH) {
    throw new RangeError(
      `ideo-scrum DSH model-invocable skill "${entry.name}" description length ${normDesc.length} is invalid (must be 1..${DSH_CATALOG_MAX_LENGTH})`,
    )
  }
  const budget = effectiveChunkBudget(entry.name, entry.resourceBase?.path ?? '', preferredBudget)
  const chunks = splitSkillBody(entry.content, budget)
  const total = chunks.length
  const out = chunks.map((chunk, idx) => {
    const part = idx + 1
    const isPrimary = part === 1
    const name = isPrimary ? entry.name : `${entry.name}-${part}`
    const prev = part === 2 ? entry.name : `${entry.name}-${part - 1}`
    const header = isPrimary ? '' : `> [Part ${part}/${total} of ${entry.name} — continued from ${prev}]\n\n`
    const footer = part < total
      ? `\n\n---\n> [Continued in part ${part + 1}/${total}: call \`skill\` with \`{"name":"${entry.name}-${part + 1}"}\` now before acting on \`${entry.name}\`.]`
      : ''
    const item = {
      ...entry,
      name,
      description: isPrimary ? description : continuationDescription(entry.name, part, total),
      ...isPrimary ? {} : { invocation: { userInvocable: false, modelInvocable: true } },
      content: `${header}${chunk}${footer}`,
    }
    const renderedCp = cpLen(renderDshSkillContent(item))
    if (renderedCp >= DSH_PRUNER_THRESHOLD_CP) {
      throw new RangeError(
        `ideo-scrum DSH rendered skill "${name}" reached ${renderedCp} cp (>= ${DSH_PRUNER_THRESHOLD_CP})`,
      )
    }
    const partDescLen = normalizeCatalogDescription(item.description).length
    if (!partDescLen || partDescLen > DSH_CATALOG_MAX_LENGTH) {
      throw new RangeError(
        `ideo-scrum DSH skill "${name}" description length ${partDescLen} exceeds ${DSH_CATALOG_MAX_LENGTH}`,
      )
    }
    return item
  })
  return out
}
