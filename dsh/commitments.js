import { closeSync, lstatSync, openSync, readSync, readdirSync } from 'node:fs'
import { dirname, join } from 'node:path'

const HEADER_LIMIT = 128 * 1024
const DOD_PARENT_RE = /Definition of Done|完成的定义|完成定义|(^|[^A-Za-z])DoD([^A-Za-z]|$)/i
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

function trimAscii(text) {
  return text.replace(/^[ \t]+|[ \t]+$/g, '')
}

function isChapter1Heading(htext, level) {
  return level <= 2 && (/^1(?:\.|[ \t]|、)/.test(htext) || /^一(?:、|\.|[ \t])/.test(htext))
}

function isPastChapter1(htext, level, ch1Level, dodLevel, isSprint) {
  if (dodLevel > 0 && level > dodLevel) return false
  const atChapterLevel = ch1Level > 0 ? level <= ch1Level : level === 2
  if (!atChapterLevel) return false
  if (/^[2-9](?:\.|[ \t]|、)/.test(htext)) return true
  if (/^(?:二|三|四|五|六|七|八|九|十)(?:、|\.|[ \t])/.test(htext)) return true
  if (level <= 2) {
    if (isSprint) {
      if (/^(?:what|how|increment|increment notes|test)(?:$|[^a-z])/i.test(htext)) return true
    } else {
      if (/^(?:architecture|stakeholders|product backlog items|backlog items)(?:$|[^a-z])/i.test(htext)) return true
      if (/^(?:架构|利益相关者)(?:$|[ \t:：(（])/.test(htext)) return true
    }
  }
  return false
}

function matchBoldDod(line) {
  const m = /^[ \t]*\*\*([^*]+)\*\*(.*)$/.exec(line)
  if (!m) return ''
  const inner = trimAscii(m[1])
  let cand = ''
  if (/^(?:outcome done|结果完成)(?:$|[ \t:：(（—-])/i.test(inner)) cand = 'outcome'
  else if (/^(?:output done|产出完成)(?:$|[ \t:：(（—-])/i.test(inner)) cand = 'output'
  else return ''
  let tail = trimAscii(m[2])
  if (tail.startsWith(':') || tail.startsWith('：')) tail = trimAscii(tail.slice(1))
  if (tail.endsWith(':') || tail.endsWith('：')) tail = trimAscii(tail.slice(0, -1))
  if (tail === '' || /^\([^()]*\)$/.test(tail) || /^（.*）$/.test(tail)) return cand
  return ''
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
  let fenceCh = ''
  let fenceLen = 0
  let pastCh1 = false
  let ch1Lvl = 0
  let dodLvl = 0
  let gotRow = false

  function leaveTable() {
    if (section === 'dod') {
      if (tbl === 'in_rows' && gotRow) doneSub.add(effSub)
      gotRow = false
      tbl = (sub !== 'auto' && doneSub.has(sub)) ? 'done' : 'await_hdr'
    }
  }

  for (const line of lines) {
    if (fenceLen > 0) {
      const stripped = line.replace(/^ {0,3}/, '').replace(/[ \t]+$/, '')
      if (stripped.length >= fenceLen && ((fenceCh === '`' && /^`+$/.test(stripped)) || (fenceCh === '~' && /^~+$/.test(stripped)))) {
        fenceCh = ''
        fenceLen = 0
      }
      continue
    }
    const openTick = /^ {0,3}(`{3,})([^`]*)$/.exec(line)
    if (openTick) {
      leaveTable()
      fenceCh = '`'
      fenceLen = openTick[1].length
      continue
    }
    const openTilde = /^ {0,3}(~{3,})/.exec(line)
    if (openTilde) {
      leaveTable()
      fenceCh = '~'
      fenceLen = openTilde[1].length
      continue
    }
    if (pastCh1) continue

    const hm = /^(#{1,6})[ \t]+(.*)$/.exec(line)
    if (hm) {
      leaveTable()
      const lvl = hm[1].length
      const htext = trimAscii(hm[2]).replace(/[ \t]+#+[ \t]*$/, '')
      if (dodLvl > 0 && lvl <= dodLvl) dodLvl = 0
      if (isPastChapter1(htext, lvl, ch1Lvl, dodLvl, isSprint)) {
        pastCh1 = true
        dodLvl = 0
        section = ''
        sub = ''
        tbl = ''
        continue
      }
      if (ch1Lvl === 0 && isChapter1Heading(htext, lvl)) ch1Lvl = lvl
      if (isSprint) {
        section = /Sprint Goal|冲刺目标/i.test(htext) ? 'sprintGoal' : ''
        sub = ''
        tbl = ''
        continue
      }
      if (DOD_PARENT_RE.test(htext)) {
        if (dodLvl === 0) dodLvl = lvl
        section = 'dod'
        sub = /Outcome Done|结果完成/i.test(htext) ? 'outcome'
          : /Output Done|产出完成/i.test(htext) ? 'output'
          : 'auto'
        tbl = sub !== 'auto' && doneSub.has(sub) ? 'done' : 'await_hdr'
        gotRow = false
      } else if (dodLvl > 0 && lvl > dodLvl) {
        if (/Outcome Done|结果完成/i.test(htext)) {
          section = 'dod'
          sub = 'outcome'
          tbl = doneSub.has('outcome') ? 'done' : 'await_hdr'
          gotRow = false
        } else if (/Output Done|产出完成/i.test(htext)) {
          section = 'dod'
          sub = 'output'
          tbl = doneSub.has('output') ? 'done' : 'await_hdr'
          gotRow = false
        } else {
          section = ''
          sub = ''
          tbl = ''
          gotRow = false
        }
      } else if (/Product Goal|产品目标/i.test(htext)) {
        section = 'productGoal'
        sub = ''
        tbl = ''
      } else if (!/Product Backlog/i.test(htext) && /Product|产品/i.test(htext)) {
        section = 'product'
        sub = ''
        tbl = ''
      } else {
        section = ''
        sub = ''
        tbl = ''
      }
      continue
    }

    if (section === 'dod') {
      const bkind = matchBoldDod(line)
      if (bkind) {
        leaveTable()
        sub = bkind
        tbl = doneSub.has(bkind) ? 'done' : 'await_hdr'
        continue
      }
      if (!line.startsWith('|')) {
        if (tbl === 'in_rows' || tbl === 'await_sep' || tbl === 'skip_tbl') leaveTable()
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
          tbl = doneSub.has(effSub) ? 'skip_tbl' : 'await_sep'
        } else {
          tbl = 'skip_tbl'
        }
        continue
      }
      if (tbl === 'await_sep') {
        if (SEPARATOR_ROW_RE.test(line)) {
          tbl = 'in_rows'
          gotRow = false
        } else {
          tbl = 'skip_tbl'
        }
        continue
      }
      if (tbl === 'in_rows') {
        const cells = firstTwoCells(line)
        if (cells && cells[0] && !/^<.*>$/.test(cells[0])) {
          if (!dod.key) dod.key = hdrKey
          dod[effSub].push(cells[0])
          gotRow = true
        }
      }
      continue
    }
    if (!section || fields.has(section)) continue
    const match = ONE_ROW_RE.exec(line)
    if (match && match[2] && !/^<.*>$/.test(match[2])) {
      fields.set(section, { key: match[1], text: match[2] })
    }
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
