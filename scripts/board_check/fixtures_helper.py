"""Reference board generator, fixture project builder, and Node DOM sandbox runner."""
import datetime
import json
import os
import pathlib
import re
import shutil
import subprocess

from board_check.constants import HERE, PLACEHOLDER, PRODUCT_LOG
from board_check.parser import extract_product_name
from board_check.validator import expected_item_group, read_project, split_page

def reference_data(root, summ, generated=None):
    P = read_project(root)
    if P.get("security_errors"):
        raise ValueError("; ".join(P["security_errors"]))
    if P.get("format_errors"):
        raise ValueError("; ".join(P["format_errors"]))
    pp = P["product"]
    in_sprint_ids = {i for s in P["sprints"].values() for i in s["items"]}
    items = []
    for i in pp["items"]:
        grp = expected_item_group(i[0], i[2], in_sprint_ids)
        items.append({"id": i[0], "title": i[1], "status": i[2], "size": i[3], "group": grp})
    name = extract_product_name(pp["statement"])
    sprints = [{"id": k, "goal": v["goal"], "now": v["now"], "waiting": v["waiting"], "gates": v["gates"],
                "items": v["items"], "source": v["source"],
                "blocks": [{"n": b[0], "title": b[1], "done": b[2]} for b in v["blocks"]]}
               for k, v in sorted(P["sprints"].items())]
    ideos = [{"id": k, "question": v["question"], "for": v["for"], "target": v["target"],
              "now": v["now"], "waiting": v["waiting"], "gates": v["gates"], "source": v["source"]}
             for k, v in sorted(P["ideos"].items())]
    lang = "zh" if re.search(r"[一-龥]", pp["statement"]) else "en"
    if generated is None:
        tz8 = datetime.timezone(datetime.timedelta(hours=8))
        generated = datetime.datetime.now(tz8).strftime("%Y-%m-%d %H:%M")
    return {"lang": lang, "generated": generated,
            "product": {"name": name, "statement": pp["statement"], "goal": pp["goal"], "source": pp["source"],
                        "map": summ.get("map", [])},
            "items": items, "sprints": sprints, "ideos": ideos}


def make_page(data, template_text):
    block = json.dumps(data, ensure_ascii=False, indent=1).replace("<", chr(92) + "u003c")
    assert PLACEHOLDER in template_text
    return template_text.replace(PLACEHOLDER, block)


ACME_SUMM = {
    "map": [{"text": "下单", "here": ["sprint-01-alpha"]},
            {"text": "发货", "here": ["sprint-02-beta"]}],
}


def build_fixture(name, dst, branch=False, product_branches=()):
    """Copy a fixture into dst. If branch=True, move sprint-02-beta onto its own git branch.
    If product_branches is given, put the product log only on those branches (last is newest)."""
    src = HERE / "fixtures" / name
    shutil.copytree(src, dst, dirs_exist_ok=True)
    if not (branch or product_branches):
        return dst

    def run(*a, env=None):
        subprocess.run(["git", "-C", str(dst), *a], check=True, capture_output=True, env=env)

    run("init", "-q", "-b", "main")
    run("config", "user.email", "t@t")
    run("config", "user.name", "t")
    if product_branches:
        pl = dst / PRODUCT_LOG
        pl_text = pl.read_text(encoding="utf-8")
        pl.unlink()
        (dst / ".keep").write_text("base\n", encoding="utf-8")
        run("add", ".")
        run("commit", "-qm", "base without product log")
        for idx, bname in enumerate(product_branches):
            run("checkout", "-qb", bname, "main")
            pl.write_text(pl_text, encoding="utf-8")
            run("add", PRODUCT_LOG)
            stamp = "2026-11-14T12:0%d:00Z" % idx
            env = {**os.environ, "GIT_AUTHOR_DATE": stamp, "GIT_COMMITTER_DATE": stamp}
            run("commit", "-qm", "product log on " + bname, env=env)
        run("checkout", "-q", "main")
        return dst
    s2 = dst / "scrum/sprint-02-beta"
    tmp = dst.parent / "_s2"
    shutil.move(str(s2), str(tmp))
    run("add", ".")
    run("commit", "-qm", "base")
    run("checkout", "-qb", "sprint-02-beta")
    shutil.move(str(tmp), str(s2))
    run("add", ".")
    run("commit", "-qm", "sprint 2")
    run("checkout", "-q", "main")
    return dst


def run_node_dom(
    tpl,
    data,
    initial_hash="",
    next_hash="",
    protocol="file:",
    search="",
    click_track="",
    open_details=False,
    scroll_pos=None,
    poll_responses=None,
):
    page = make_page(data, tpl)
    js_m = re.search(r"<script>\s*(\(function[\s\S]*?)\s*</script>", page)
    raw_json, _ = split_page(page)
    if not js_m or raw_json is None:
        raise RuntimeError("could not extract inline template script")
    node_driver = r"""
const fs = require('fs');
const payload = JSON.parse(fs.readFileSync(0, 'utf8'));
const listeners = {};
let fetchCalls = 0, timerCalls = 0, scrollX = 0, scrollY = 0;
let lastTimeoutFn = null, lastFetchUrl = '';
const pollQueue = Array.isArray(payload.poll_responses) ? payload.poll_responses.slice() : [];
function mkEl(tag) {
  return {
    tagName: String(tag).toUpperCase(), className: '', textContent: '', title: '', href: '', id: '', type: '', hidden: false, open: false,
    dataset: {}, attributes: {}, children: [], _ev: {}, offsetWidth: 480, offsetHeight: 40,
    style: { setProperty(k, v) { this[k] = v; } },
    classList: {
      _s: new Set(),
      toggle(c, f) { const on = f === undefined ? !this._s.has(c) : !!f; if (on) this._s.add(c); else this._s.delete(c); },
      add(c) { this._s.add(c); },
      remove(c) { this._s.delete(c); }
    },
    appendChild(ch) { if (ch) this.children.push(ch); return ch; },
    setAttribute(k, v) { this.attributes[k] = String(v); },
    getAttribute(k) { return this.attributes[k] || null; },
    addEventListener(ev, fn) { (this._ev[ev] = this._ev[ev] || []).push(fn); },
    querySelectorAll() { return []; },
    getBoundingClientRect() { return { top: 0, left: 0, width: 120, height: 40 }; }
  };
}
const els = {
  app: mkEl('main'),
  tracks: Object.assign(mkEl('div'), { id: 'tracks', className: 'track-host', hidden: true }),
  ov: mkEl('section'),
  cards: mkEl('section'),
  'board-data': Object.assign(mkEl('script'), { textContent: payload.json })
};
els.app.appendChild(els.tracks);
els.app.appendChild(els.ov);
els.app.appendChild(els.cards);
global.location = { protocol: payload.protocol || 'file:', pathname: '/scrum/ScrumBoard.html', search: payload.search || '', hash: payload.initial_hash || '' };
global.window = {
  get scrollX() { return scrollX; },
  get scrollY() { return scrollY; },
  requestAnimationFrame(fn) { if (fn) fn(); },
  addEventListener(ev, fn) { (listeners[ev] = listeners[ev] || []).push(fn); },
  matchMedia() { return { matches: false }; },
  scrollTo(x, y) { scrollX = x; scrollY = y; },
  fetch(url) {
    fetchCalls++;
    lastFetchUrl = String(url || '');
    if (pollQueue.length) {
      const nextBody = pollQueue.shift();
      return Promise.resolve({ ok: true, status: 200, json: () => Promise.resolve(nextBody) });
    }
    return Promise.reject(new Error('offline mock'));
  },
  setTimeout(fn) { timerCalls++; lastTimeoutFn = fn; return timerCalls; },
  clearTimeout() {},
  setInterval(fn) { timerCalls++; lastTimeoutFn = fn; return timerCalls; }
};
global.getComputedStyle = () => ({ fontSize: '16px' });
global.document = {
  documentElement: mkEl('html'), body: mkEl('body'), title: '', visibilityState: 'visible',
  getElementById(id) { return els[id] || null; },
  createElement(t) { return mkEl(t); },
  createElementNS(ns, t) { return mkEl(t); },
  createTextNode(t) { return { tagName: '#text', textContent: String(t), children: [] }; },
  addEventListener() {}
};
function textOf(el) {
  if (!el) return '';
  if (el.tagName === '#text') return el.textContent || '';
  let s = el.textContent || '';
  for (const ch of el.children || []) s += textOf(ch);
  return s;
}
function collect(el, pred, out = []) {
  if (pred(el)) out.push(el);
  for (const ch of el.children || []) collect(ch, pred, out);
  return out;
}
(async () => {
  new Function(payload.js)();
  if (payload.click_track) {
    const btn = collect(els.app, e => /\btrack-btn\b/.test(e.className) && e.getAttribute('data-track') === payload.click_track)[0];
    if (btn && btn._ev.click) { for (const fn of btn._ev.click) fn(); }
  }
  if (payload.next_hash) {
    global.location.hash = payload.next_hash;
    for (const fn of (listeners.hashchange || [])) fn();
  }
  if (payload.open_details) {
    for (const det of collect(els.cards, e => e.tagName === 'DETAILS')) {
      const parentCard = collect(els.cards, c => c.className === 'card' && !c.hidden && collect(c, x => x === det).length > 0)[0];
      if (parentCard) det.open = true;
    }
  }
  if (Array.isArray(payload.scroll_pos) && payload.scroll_pos.length === 2) {
    scrollX = payload.scroll_pos[0];
    scrollY = payload.scroll_pos[1];
  }
  const stepsToRun = Array.isArray(payload.poll_responses) ? payload.poll_responses.length : 0;
  for (let i = 0; i < stepsToRun; i++) {
    if (typeof lastTimeoutFn === 'function') {
      const fn = lastTimeoutFn;
      fn();
      for (let t = 0; t < 6; t++) await Promise.resolve();
    }
  }
  const ovPbis = collect(els.ov, e => /\bpbi\b/.test(e.className)).map(b => ({
    id: textOf(b.children.find(c => c.tagName === 'B')),
    short: textOf(b.children.find(c => c.className === 's')),
    title: b.title
  }));
  const spNodes = collect(els.ov, e => /\bnode sprint\b/.test(e.className)).map(a => ({
    href: a.href,
    goals: a.children.filter(c => c.className === 'g').map(textOf),
    metaText: a.children.filter(c => /\bov-meta\b/.test(c.className)).map(textOf).join(' '),
    chips: collect(a, x => x.className === 'mchain').flatMap(mc => collect(mc, x => x.tagName === 'I')).map(i => ({ num: textOf(i), full: i.className === 'full' }))
  }));
  const routeItems = collect(els.cards, e => /\bpn\b/.test(e.className)).map(p => ({
    id: textOf(p.children.find(c => c.tagName === 'B')),
    short: textOf(p.children.find(c => c.className === 't')),
    title: p.title,
    done: /\bdone\b/.test(p.className),
    progress: textOf(p.children.find(c => c.tagName === 'SMALL')),
    fillWidth: (collect(p, x => x.tagName === 'I')[0] || { style: {} }).style.width || ''
  }));
  const stepsLists = collect(els.cards, e => e.className === 'steps').map(ul => ul.children.map(li => ({
    ok: li.className === 'ok',
    text: textOf(li)
  })));
  const waitBoxes = collect(els.cards, e => e.className === 'wait').map(textOf);
  const gateStrips = collect(els.cards, e => e.className === 'gates').map(g => g.children.map(el => ({
    ok: /\bok\b/.test(el.className),
    label: textOf(el),
    title: el.title
  })));
  const closedText = textOf(collect(els.ov, e => e.className === 'closed')[0]);
  const prodIdeos = collect(els.ov, e => e.className === 'prod-ideos');
  const sprintIdeos = collect(els.ov, e => e.className === 'sprint-ideos');
  const ideoPills = collect(els.ov, e => /\bideo-pill\b/.test(e.className)).map(a => ({
    href: a.href,
    title: a.title,
    tag: textOf(a.children.find(c => c.className === 'itag')),
    name: textOf(a.children.find(c => c.tagName === 'B')),
    now: textOf(a.children.find(c => c.className === 'inow')),
    top: a.style.top || ''
  }));
  const ideoRows = collect(els.cards, e => e.className === 'ideo-row').map(a => ({
    href: a.href,
    title: a.title,
    name: textOf(a.children.find(c => c.tagName === 'B')),
    tag: textOf(a.children.find(c => c.className === 'itag')),
    q: textOf(a.children.find(c => c.className === 'iq'))
  }));
  const metroStops = collect(els.cards, e => e.className === 'metro').flatMap(ul => ul.children.map(li => ({
    cls: li.className,
    text: textOf(li)
  })));
  const cards = collect(els.cards, e => e.className === 'card').map(c => ({
    hidden: !!c.hidden,
    typ: textOf(collect(c, x => x.className === 'typ')[0]),
    text: textOf(c),
    openDetails: collect(c, x => x.tagName === 'DETAILS' && !!x.open).length,
    links: collect(c, x => x.tagName === 'A').map(a => ({ cls: a.className, href: a.href, text: textOf(a) }))
  }));
  const trackBtns = collect(els.app, e => /\btrack-btn\b/.test(e.className)).map(b => ({
    track: b.getAttribute('data-track'),
    cur: /\bcur\b/.test(b.className),
    pressed: b.getAttribute('aria-pressed'),
    text: textOf(b)
  }));
  const stalePills = collect(els.app, e => /\bstale-pill\b/.test(e.className)).map(x => ({
    text: textOf(x),
    title: x.title
  }));
  const livePills = collect(els.app, e => /\blive-pill\b/.test(e.className)).map(textOf);
  const trackWarns = collect(els.app, e => /\btrack-warn\b/.test(e.className)).map(textOf);
  process.stdout.write(JSON.stringify({
    view: els.app.dataset.view,
    activeHash: global.location.hash,
    scrollX, scrollY, lastFetchUrl,
    fetchCalls, timerCalls, trackBtns, stalePills, livePills, trackWarns,
    ovPbis, spNodes, routeItems, stepsLists, waitBoxes, gateStrips, closedText, metroStops,
    prodIdeosCount: prodIdeos.length,
    sprintIdeosCount: sprintIdeos.length,
    sprintIdeosTops: sprintIdeos.map(x => x.style.top || ''),
    ideoPills, ideoRows, cards
  }));
})();
"""
    nr = subprocess.run(
        ["node", "-e", node_driver],
        input=json.dumps({
            "json": raw_json, "js": js_m.group(1),
            "initial_hash": initial_hash, "next_hash": next_hash,
            "protocol": protocol, "search": search, "click_track": click_track,
            "open_details": open_details, "scroll_pos": list(scroll_pos) if scroll_pos else None,
            "poll_responses": poll_responses,
        }),
        capture_output=True, text=True, encoding="utf-8",
    )
    if nr.returncode != 0:
        raise RuntimeError(nr.stderr.strip())
    return json.loads(nr.stdout), raw_json
