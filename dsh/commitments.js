import { closeSync, lstatSync, openSync, readSync, readdirSync } from 'node:fs'
import { dirname, join } from 'node:path'

const HEADER_LIMIT = 128 * 1024
const DOD_HEADING_RE = /Definition of Done|完成的定义|完成定义|(^|[^A-Za-z])DoD([^A-Za-z]|$)|Outcome Done|Output Done|结果完成|产出完成/i
const SEPARATOR_ROW_RE = /^\|(?:[ \t]*:?-+:?[ \t]*\|)+[ \t]*$/
const ONE_ROW_RE = /^\|[ \t]*(Commitment|承诺)[ \t]*\|[ \t]*(.*?)[ \t]*\|[ \t]*$/

function stat(path) {
  return lstatSync(path, { throwIfNoEntry: false })
}

function projectLogs(cwd) {
  // Stay in the nearest checkout/worktree. Do not follow links to unrelated logs.
  for (let dir = cwd, depth = 0; depth < 64; depth++) {
    const logs = join(dir, 'scrum')
    if (stat(logs)?.isDirectory() && stat(join(logs, 'ProductBacklog.md'))?.isFile()) return logs
    const parent = dirname(dir)
    if (parent === dir || stat(join(dir, '.git'))) break
    dir = parent
  }
}

function headingKind(heading, isSprint) {
  if (/Sprint Goal|冲刺目标/i.test(heading)) return { section: 'sprintGoal', sub: '' }
  if (!isSprint && DOD_HEADING_RE.test(heading)) {
    const sub = /Outcome Done|结果完成/i.test(heading) ? 'outcome'
      : /Output Done|产出完成/i.test(heading) ? 'output'
      : 'auto'
    return { section: 'dod', sub }
  }
  if (/Product Goal|产品目标/i.test(heading)) return { section: 'productGoal', sub: '' }
  if (!/Product Backlog/i.test(heading) && /Product|产品/i.test(heading)) return { section: 'product', sub: '' }
  return { section: '', sub: '' }
}

function trimAscii(text) {
  return text.replace(/^[ \t]+|[ \t]+$/g, '')
}

function firstTwoCells(line) {
  if (!/^\|.*\|[ \t]*$/.test(line)) return null
  const m1 = /^((?:[^|\\]|\\.)*)\|(.*)$/.exec(line.slice(1))
  if (!m1) return null
  const m2 = /^((?:[^|\\]|\\.)*)\|/.exec(m1[2])
  if (!m2) return null
  return [trimAscii(m1[1]), trimAscii(m2[1])]
}

function logCommitments(path, isSprint = false) {
  // Only the top of a log is relevant. Ignore a possibly partial last line.
  const fd = openSync(path, 'r')
  const bytes = Buffer.alloc(HEADER_LIMIT)
  let length
  try {
    length = readSync(fd, bytes, 0, bytes.length, 0)
  } finally {
    closeSync(fd)
  }
  const lines = bytes.toString('utf8', 0, length).replace(/^\uFEFF/, '').split(/\r?\n/)
  if (length === HEADER_LIMIT) lines.pop()
  const fields = new Map()
  const dod = { outcome: [], output: [], dod: [], key: '' }
  const doneSub = new Set()
  let section = ''
  let sub = ''
  let effSub = ''
  let tbl = ''
  let hdrKey = ''

  for (const line of lines) {
    if (/^#{1,6}[ \t]/.test(line)) {
      if (section === 'dod' && tbl === 'in_rows') doneSub.add(effSub)
      const next = headingKind(line, isSprint)
      section = next.section
      sub = next.sub
      tbl = section === 'dod' ? (sub !== 'auto' && doneSub.has(sub) ? 'done' : 'await_hdr') : ''
      continue
    }
    if (section === 'dod') {
      if (/^[ \t]*\*\*[^*]+\*\*[ \t]*$/.test(line)) {
        if (/Outcome Done|结果完成/i.test(line)) {
          if (tbl === 'in_rows') doneSub.add(effSub)
          sub = 'outcome'
          tbl = doneSub.has('outcome') ? 'done' : 'await_hdr'
          continue
        }
        if (/Output Done|产出完成/i.test(line)) {
          if (tbl === 'in_rows') doneSub.add(effSub)
          sub = 'output'
          tbl = doneSub.has('output') ? 'done' : 'await_hdr'
          continue
        }
      }
      if (!line.startsWith('|')) {
        if (tbl === 'in_rows') {
          doneSub.add(effSub)
          tbl = 'done'
        } else if (tbl === 'await_sep' || tbl === 'skip_tbl') {
          tbl = sub !== 'auto' && doneSub.has(sub) ? 'done' : 'await_hdr'
        }
        continue
      }
      if (tbl === 'done' || tbl === 'skip_tbl') continue
      if (tbl === 'await_hdr') {
        const cells = firstTwoCells(line)
        if (cells && (cells[0] === '承诺' || cells[0] === 'Commitment')) {
          hdrKey = cells[0]
          if (sub === 'auto') {
            effSub = /signal|信号/i.test(cells[1]) ? 'outcome'
              : /standard|标准/i.test(cells[1]) ? 'output'
              : 'dod'
          } else {
            effSub = sub
          }
          tbl = doneSub.has(effSub) ? 'done' : 'await_sep'
        } else {
          tbl = 'skip_tbl'
        }
        continue
      }
      if (tbl === 'await_sep') {
        tbl = SEPARATOR_ROW_RE.test(line) ? 'in_rows' : 'skip_tbl'
        continue
      }
      if (tbl === 'in_rows') {
        const cells = firstTwoCells(line)
        if (cells && cells[0] && !/^<.*>$/.test(cells[0])) {
          if (!dod.key) dod.key = hdrKey
          dod[effSub].push(cells[0])
        }
      }
      continue
    }
    if (!section || fields.has(section)) continue
    const match = ONE_ROW_RE.exec(line)
    if (match) fields.set(section, { key: match[1], text: match[2] })
  }
  return { fields, dod }
}

function filled(fields, kind) {
  const text = fields.get(kind)?.text
  return text && !/^<.*>$/.test(text) ? text : ''
}

function optional(read) {
  try {
    return read()
  } catch {
    // An unreadable secondary log does not invalidate the product commitments.
    return undefined
  }
}

export function readCommitments(cwd) {
  try {
    const logs = projectLogs(cwd)
    if (!logs) return ''
    const { fields, dod } = logCommitments(join(logs, 'ProductBacklog.md'), false)
    const product = filled(fields, 'product')
    const goal = filled(fields, 'productGoal')
    const hasDod = dod.outcome.length > 0 || dod.output.length > 0 || dod.dod.length > 0
    if (!product && !goal && !hasDod) return ''
    const key = (product ? fields.get('product')?.key : '')
      || (goal ? fields.get('productGoal')?.key : '')
      || dod.key
    const zh = key === '承诺'
    const colon = zh ? '：' : ': '
    const sep = zh ? '；' : '; '
    const lines = [zh ? '本项目日志里的承诺（原文）：' : "Commitments from this project's logs (verbatim):"]
    if (product) lines.push(`Product${colon}${product}`)
    if (goal) lines.push(`Product Goal${colon}${goal}`)
    if (dod.outcome.length) lines.push(`Outcome Done${colon}${dod.outcome.join(sep)}`)
    if (dod.output.length) lines.push(`Output Done${colon}${dod.output.join(sep)}`)
    if (dod.dod.length) lines.push(`DoD${colon}${dod.dod.join(sep)}`)
    if (hasDod) {
      lines.push(zh
        ? '（DoD 信号与标准细则见 scrum/ProductBacklog.md §1.3）'
        : '(See scrum/ProductBacklog.md §1.3 for full DoD signals and standards.)')
    }

    const dirs = optional(() => readdirSync(logs, { withFileTypes: true }))?.filter(entry => entry.isDirectory()) ?? []
    const open = dirs.filter(({ name }) => name.startsWith('sprint-') && optional(() => stat(join(logs, name, 'SprintBacklog.md')))?.isFile())
    if (open.length > 1) {
      lines.push(zh ? `有 ${open.length} 个冲刺开着，见看板` : `${open.length} Sprints are open; see the board`)
    }
    if (open.length === 1) {
      const name = open[0].name
      const text = optional(() => filled(logCommitments(join(logs, name, 'SprintBacklog.md'), true).fields, 'sprintGoal'))
      if (text) lines.push(zh ? `Sprint Goal（${name}）${colon}${text}` : `Sprint Goal (${name})${colon}${text}`)
    }
    return lines.join('\n')
  } catch {
    // Commitment reminders are optional; unreadable/missing logs must not stop a model turn.
    return ''
  }
}
