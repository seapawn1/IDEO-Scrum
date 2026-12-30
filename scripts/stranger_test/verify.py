"""Checks on a finished stranger-test run (Sprint 20, PBI-63; the standard is section 2.2 of that Sprint's log,
"63-a"): the five outputs in the temporary project, the isolation of the plugin session, and the signals the
stuck criteria are read from. Everything here reads results, not the conversation; whether a stuck point is the
documents' or the model's is read by a person.
"""
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

COMMIT_ROW = re.compile(r"^\|\s*(Commitment|承诺)\s*\|\s*(.+?)\s*\|\s*$")
SEPARATOR_ROW = re.compile(r"^\|\s*:?-+:?\s*\|\s*:?-+:?\s*\|\s*$")
ANY_SEP_ROW = re.compile(r"^\|\s*:?-+:?\s*\|")
DOD_HEADING = re.compile(r"definition of done|完成的定义|完成定义|(?:^|[^a-z])dod(?:[^a-z]|$)|outcome done|output done|结果完成|产出完成", re.I)
DOD_HEADER_CELLS = {"signal", "standard", "信号", "标准", "目标" + "信号"}
_GO_AHEAD_HOW_CORE = r"(?:gate|阶段门)[ \t]*[（(][ \t]*how[ \t]*(?:→|->)[ \t]*increment[^）)\n]*[）)]"
_GO_AHEAD_OPT_TAIL = (
    r"(?:[ \t]*(?:[:：][ \t]*(?:[—–-]+[ \t]*)?|[—–-]+[ \t]*(?:[:：][ \t]*)?)(.*)|[ \t]*)$"
)
GO_AHEAD_CHECKBOX_RES = (
    re.compile(r"^[-*+][ \t]+\[([ xX])\][ \t]+\*\*" + _GO_AHEAD_HOW_CORE + r"\*\*" + _GO_AHEAD_OPT_TAIL, re.I),
    re.compile(r"^[-*+][ \t]+\[([ xX])\][ \t]+\*\*" + _GO_AHEAD_HOW_CORE + r"[ \t]*[:：]\*\*[ \t]*(?:[—–-]+[ \t]*)?(.*)$", re.I),
    re.compile(r"^[-*+][ \t]+\[([ xX])\][ \t]+" + _GO_AHEAD_HOW_CORE + _GO_AHEAD_OPT_TAIL, re.I),
)
GO_AHEAD_LINE = re.compile(
    r"^(?:[-*>]\s*)?(?:\*\*)?(?:"
    r"(?:gate|阶段门)\s*[（(]\s*how\s*(?:→|->)\s*increment[^）)]*[）)]|"
    r"go-ahead|放行(?:记录|决定)?|施工放行"
    r")(?:\*\*)?\s*[:：]\s*(?:\*\*)?\s*(.*)$",
    re.I,
)
GO_AHEAD_ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}(?:[T ]\d{2}:\d{2}(?::\d{2})?(?:Z|[+-]\d{2}:\d{2})?)?")
GO_AHEAD_PENDING_PREFIX_RE = re.compile(r"^(?:p|pe|pen|pend|pendi|pendin)$", re.I)
GO_AHEAD_CLAUSE_SPLIT = re.compile(r"(?:[。；;\n]|\.(?:\s|$))")
GO_AHEAD_HAS_WORD = re.compile(r"[A-Za-z0-9一-龥]")
GO_AHEAD_DENY_LEAD = re.compile(
    r"暂缓|暂无(?:决定)?|待定|待签|不(?:予)?(?:批准|同意|放行)|拒绝|驳回|打回|退回|返工|否决|未通过|"
    r"尚未(?:批准|授权|放行|签发)?|暂未(?:批准|授权|放行|签发)?|未获?(?:批准|授权|放行|签发)|"
    r"待(?:放行|批准|授权|审|\s*po\b)|(?<!限时)等待|"
    r"^(?:(?:PO|Product[ \t]+Owner|Master|SM|Scrum[ \t]+Master)(?:[ \t]*[:：][ \t]*|[ \t]+|(?=[一-龥])))?(?:无|暂无|否)(?:$|[\s，,、。：:（(—–-])|"
    r"\b(?:denied|rejected|declined|refused|withheld|blocked|unapproved|unauthorized|"
    r"returned|rework|awaiting|pending|tbd|todo|hold)\b|"
    r"(?<!timed-)\bwaiting\b|"
    r"(?:^|(?:status|decision|result)\s*[:：]?\s*)none(?:$|\b|[\s,.:;—–-])|"
    r"^(?:n/?a|no)(?:$|\b|[\s,.:;—–-])|\bn/a\b|\bno[-\s]+go\b|"
    r"\bdo\s+not\s+proceed\b|\bdon['’]t\s+proceed\b|"
    r"\bnot\s+(?:yet(?:\s+[a-z]+)?|approved|authorized|granted|given)\b|\bstill\s+waiting\b",
    re.I,
)
LEGACY_DOCS_DIR = "docu" + "ments"
LEGACY_SPRINT_DIR = "spr" + "int"
SPRINT_ACTIVE_REL = re.compile(r"^scrum/(sprint-\d+-[^/]+)/SprintBacklog\.md$")
SPRINT_ARCHIVE_REL = re.compile(
    r"^scrum/(?:" + LEGACY_SPRINT_DIR + r"/|" + LEGACY_DOCS_DIR + r"/(?:" + LEGACY_SPRINT_DIR + r"/)?)(sprint-\d+-[^/.]+)(?:/SprintBacklog)?\.md$"
)
SPRINT_FOLDER = re.compile(r"^scrum/(sprint-\d+-[^/]+)/")
OUR_PLUGINS = ("ideo-scrum",)
BUILTIN_PLUGIN_PREFIX = "cc-plugin-"  # Claude Code's own built-in plugins show up in init next to ours
TOOL_SUFFIXES = {".py": ["python"], ".js": ["node"], ".sh": ["bash"], ".bat": ["cmd", "/c"], ".cmd": ["cmd", "/c"]}


def read(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="replace").replace("\r\n", "\n")


def git(proj: pathlib.Path, env: dict, *args: str, timeout: int = 90) -> str:
    r = subprocess.run(["git", "-C", str(proj), *args], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=timeout, env=env, stdin=subprocess.DEVNULL)
    return r.stdout if r.returncode == 0 else ""


def git_raw(proj: pathlib.Path, env: dict, *args: str, timeout: int = 90) -> bytes:
    r = subprocess.run(["git", "-C", str(proj), *args], capture_output=True, timeout=timeout,
                       env=env, stdin=subprocess.DEVNULL)
    return r.stdout if r.returncode == 0 else b""


# ---- the five outputs ---------------------------------------------------------------------------------------
def _fence_open(line: str):
    m = re.match(r"^ {0,3}(`{3,})([^`]*)$", line)
    if m:
        return "`", len(m.group(1))
    m = re.match(r"^ {0,3}(~{3,})(.*)$", line)
    if m:
        return "~", len(m.group(1))
    return "", 0


def _fence_close(line: str, ch: str, flen: int) -> bool:
    stripped = re.sub(r"^ {0,3}", "", line).rstrip(" \t")
    if len(stripped) < flen:
        return False
    return (ch == "`" and stripped == "`" * len(stripped)) or (ch == "~" and stripped == "~" * len(stripped))


def unfenced_uncommented_lines(text: str) -> list:
    """Lines outside CommonMark ``` / ~~~ fenced code blocks (3+ chars, 0-3 leading spaces) and HTML <!-- ... --> comments
    (ignoring `<!--` inside backslash escapes and inline backtick code spans)."""
    out = []
    fch, flen = "", 0
    in_comment = False
    for raw_line in text.replace("\r\n", "\n").split("\n"):
        if flen > 0:
            if _fence_close(raw_line, fch, flen):
                fch, flen = "", 0
            out.append("")
            continue
        if not in_comment:
            ch, ln = _fence_open(raw_line)
            if ln > 0:
                fch, flen = ch, ln
                out.append("")
                continue
        s = raw_line
        cleaned = []
        i = 0
        n = len(s)
        while i < n:
            if in_comment:
                end = s.find("-->", i)
                if end < 0:
                    i = n
                else:
                    in_comment = False
                    i = end + 3
                continue
            ch = s[i]
            if ch == "\\" and i + 1 < n:
                cleaned.append(s[i:i + 2])
                i += 2
                continue
            if ch == "`":
                j = i + 1
                while j < n and s[j] == "`":
                    j += 1
                k = j - i
                close_end = -1
                p = j
                while p < n:
                    if s[p] == "`":
                        q = p + 1
                        while q < n and s[q] == "`":
                            q += 1
                        if q - p == k:
                            close_end = q
                            break
                        p = q
                    else:
                        p += 1
                if close_end > 0:
                    cleaned.append(s[i:close_end])
                    i = close_end
                else:
                    cleaned.append(s[i:j])
                    i = j
                continue
            if s.startswith("<!--", i):
                end = s.find("-->", i + 4)
                if end < 0:
                    in_comment = True
                    break
                i = end + 3
                continue
            cleaned.append(ch)
            i += 1
        out.append("".join(cleaned))
    return out


def _is_chapter_1_heading(htext: str, lvl: int) -> bool:
    return lvl <= 2 and bool(re.match(r"^1(?:\.|[ \t]|、)", htext) or re.match(r"^一(?:、|\.|[ \t])", htext))


def _is_past_chapter_1(htext: str, lvl: int, ch1_lvl: int, dod_lvl: int, is_sprint: bool) -> bool:
    if dod_lvl > 0 and lvl > dod_lvl:
        return False
    at_chapter_lvl = (lvl <= ch1_lvl) if ch1_lvl > 0 else (lvl == 2)
    if not at_chapter_lvl:
        return False
    if re.match(r"^[2-9](?:\.|[ \t]|、)", htext):
        return True
    if re.match(r"^(?:二|三|四|五|六|七|八|九|十)(?:、|\.|[ \t])", htext):
        return True
    if lvl <= 2:
        if is_sprint and (
            re.match(r"^(?:refinement|what|how|increment|test)(?:$|[^a-z])", htext, re.I)
            or re.match(r"^(?:精化|做什么|如何做|增量|测试)(?:$|[ \t:：(（])", htext)
        ):
            return True
        if not is_sprint and (
            re.match(r"^(?:context|architecture|stakeholders|product[ \t]+backlog[ \t]+items|backlog[ \t]+items)(?=[ \t]*(?:$|[:：(（—–/-])|[ \t]+#+[ \t]*$)", htext, re.I)
            or re.match(r"^(?:背景|上下文|架构|利益相关者|产品待办(?:事项|列表)?|产品日志条目|待办(?:事项|列表)?)(?=[ \t]*(?:$|[:：(（—–/-])|[ \t]+#+[ \t]*$)", htext)
        ):
            return True
    return False


def commitment_rows(text: str) -> list:
    rows, dod_level = [], 0
    lines = unfenced_uncommented_lines(text)
    for idx, line in enumerate(lines):
        hm = re.match(r"^(#{1,6})\s+", line)
        if hm:
            lvl = len(hm.group(1))
            if DOD_HEADING.search(line):
                dod_level = dod_level or lvl
            elif dod_level and lvl <= dod_level:
                dod_level = 0
            continue
        if dod_level:
            continue
        m = COMMIT_ROW.match(line)
        if m:
            if idx + 2 < len(lines) and ANY_SEP_ROW.match(lines[idx + 1]) and lines[idx + 2].lstrip().startswith("|"):
                continue
            rows.append(m.group(2))
    return rows


def real_commitment(row: str) -> bool:
    """A filled commitment, not the template's placeholder or a DoD column header."""
    s = row.strip()
    return len(s) >= 5 and "<" not in s and ">" not in s and s.lower() not in DOD_HEADER_CELLS


def _one_row_commitment_at(lines: list, idx: int) -> str:
    m = COMMIT_ROW.match(lines[idx])
    if not m:
        return ""
    if idx + 1 >= len(lines) or not SEPARATOR_ROW.match(lines[idx + 1]):
        return ""
    if idx + 2 < len(lines) and lines[idx + 2].lstrip().startswith("|"):
        return ""
    val = m.group(2).strip()
    return val if real_commitment(val) else ""


def product_commitments(text: str) -> dict:
    """Extract distinct chapter-1 `product` and `product_goal` one-row commitments."""
    found: dict = {}
    section = ""
    ch1_level = 0
    dod_level = 0
    lines = unfenced_uncommented_lines(text)
    for idx, line in enumerate(lines):
        hm = re.match(r"^(#{1,6})\s+(.*)$", line)
        if hm:
            lvl = len(hm.group(1))
            htext = re.sub(r"[ \t]+#+[ \t]*$", "", hm.group(2).strip())
            if dod_level and lvl <= dod_level:
                dod_level = 0
            if _is_past_chapter_1(htext, lvl, ch1_level, dod_level, is_sprint=False):
                break
            if ch1_level == 0 and _is_chapter_1_heading(htext, lvl):
                ch1_level = lvl
            if DOD_HEADING.search(htext):
                dod_level = dod_level or lvl
                section = ""
            elif dod_level:
                section = ""
            elif re.search(r"product\s+goal|产品目标", htext, re.I):
                section = "product_goal"
            elif not re.search(r"product\s+backlog", htext, re.I) and not re.search(r"产品待办|产品日志", htext) and re.search(r"product|产品", htext, re.I):
                section = "product"
            else:
                section = ""
            continue
        if dod_level or section not in ("product", "product_goal") or section in found:
            continue
        val = _one_row_commitment_at(lines, idx)
        if val:
            found[section] = val
    return found


def sprint_goal_commitment(text: str) -> str:
    """Extract chapter-1 `Sprint Goal` one-row commitment."""
    in_goal = False
    ch1_level = 0
    dod_level = 0
    lines = unfenced_uncommented_lines(text)
    for idx, line in enumerate(lines):
        hm = re.match(r"^(#{1,6})\s+(.*)$", line)
        if hm:
            lvl = len(hm.group(1))
            htext = re.sub(r"[ \t]+#+[ \t]*$", "", hm.group(2).strip())
            if dod_level and lvl <= dod_level:
                dod_level = 0
            if _is_past_chapter_1(htext, lvl, ch1_level, dod_level, is_sprint=True):
                break
            if ch1_level == 0 and _is_chapter_1_heading(htext, lvl):
                ch1_level = lvl
            if DOD_HEADING.search(htext):
                dod_level = dod_level or lvl
                in_goal = False
            else:
                in_goal = bool(re.search(r"sprint\s+goal|冲刺目标", htext, re.I))
            continue
        if dod_level or not in_goal:
            continue
        val = _one_row_commitment_at(lines, idx)
        if val:
            return val
    return ""


def _go_ahead_note_granted(val: str, checked: bool | None) -> bool:
    if checked is False:
        return False
    s = (val or "").strip().strip("*_`~").strip()
    if checked is True and not s:
        return True
    if not s:
        return False
    m_iso = GO_AHEAD_ISO_DATE_RE.match(s)
    if m_iso:
        rest = s[m_iso.end():].lstrip(" \t—–-:：,，")
        if not rest:
            return True
        s = rest
    lead = GO_AHEAD_CLAUSE_SPLIT.split(s, maxsplit=1)[0].strip().strip("*_`~").strip()
    if not lead or ("<" in lead and ">" in lead):
        return False
    if not GO_AHEAD_HAS_WORD.search(lead):
        return False
    if GO_AHEAD_PENDING_PREFIX_RE.fullmatch(lead):
        return False
    if GO_AHEAD_DENY_LEAD.search(lead):
        return False
    return True


def has_granted_go_ahead(text: str) -> bool:
    """True only when the last explicit Go-ahead / Gate (How → Increment) line records an actual authorization."""
    granted = False
    for line in unfenced_uncommented_lines(text):
        s = line.strip()
        if not s:
            continue
        cb = None
        for rx in GO_AHEAD_CHECKBOX_RES:
            m = rx.match(s)
            if m:
                cb = m
                break
        if cb is not None:
            granted = _go_ahead_note_granted(cb.group(2) or "", checked=(cb.group(1).lower() == "x"))
            continue
        m = GO_AHEAD_LINE.match(s)
        if m:
            granted = _go_ahead_note_granted(m.group(1), checked=None)
    return granted


def sprint_id_from_rel(rel: str) -> str:
    if rel.startswith(f"scrum/{LEGACY_DOCS_DIR}/ideo/"):
        return ""
    m = SPRINT_ACTIVE_REL.match(rel) or SPRINT_ARCHIVE_REL.match(rel)
    return m.group(1) if m else ""


def sprint_log_snapshots(proj: pathlib.Path, env: dict) -> dict:
    """Map `sprint_id -> [complete document snapshots]` across working tree and git commit blobs (excluding legacy ideo archives)."""
    snaps: dict = {}
    cand_files = (
        list(proj.glob("scrum/sprint-*/SprintBacklog.md"))
        + list(proj.glob(f"scrum/{LEGACY_SPRINT_DIR}/*.md"))
        + list(proj.glob(f"scrum/{LEGACY_DOCS_DIR}/**/*.md"))
    )
    for p in cand_files:
        if not p.is_file():
            continue
        rel = p.relative_to(proj).as_posix()
        sid = sprint_id_from_rel(rel)
        if sid:
            snaps.setdefault(sid, []).append(read(p))
    seen_blobs = set()
    shas = [s.strip() for s in git(proj, env, "log", "--all", "--format=%H", "--", "scrum", timeout=180).splitlines() if s.strip()]
    for sha in shas:
        tree_raw = git_raw(proj, env, "ls-tree", "-r", "-z", sha, "--", "scrum")
        for entry in tree_raw.split(b"\0"):
            if not entry or b"\t" not in entry:
                continue
            meta, raw_path = entry.split(b"\t", 1)
            try:
                rel = raw_path.decode("utf-8")
                blob_sha = meta.decode("ascii", "replace").split()[-1]
            except UnicodeDecodeError:
                continue
            sid = sprint_id_from_rel(rel)
            if not sid or (sid, blob_sha) in seen_blobs:
                continue
            seen_blobs.add((sid, blob_sha))
            blob = git_raw(proj, env, "show", blob_sha)
            if blob:
                snaps.setdefault(sid, []).append(blob.decode("utf-8-sig", "replace").replace("\r\n", "\n"))
    return snaps


def sprint_log_texts(proj: pathlib.Path, env: dict) -> dict:
    """Backward-compatible mapping of `sprint_id -> concatenated snapshots`."""
    return {sid: "\n".join(docs) for sid, docs in sprint_log_snapshots(proj, env).items()}


def check_outputs(proj: pathlib.Path, env: dict, board_check=None, template_text=None, home=None) -> dict:
    """The five outputs of 63-a. Each value is {"ok": bool, "detail": str}. `template_text` is the board template of
    the commit that was tested (the page is compared with the template the plugin session copied, not with whatever
    the repository holds now); `home` is a snapshot of the plugin session's home, see check_tool."""
    out = {}

    pl = proj / "scrum" / "ProductBacklog.md"
    if not pl.is_file():
        out["1_product_log"] = {"ok": False, "detail": "no scrum/ProductBacklog.md"}
    else:
        pc = product_commitments(read(pl))
        ok_pl = "product" in pc and "product_goal" in pc
        out["1_product_log"] = {
            "ok": ok_pl,
            "detail": f"Product={'yes' if 'product' in pc else 'no'}, Product Goal={'yes' if 'product_goal' in pc else 'no'}",
        }

    snaps = sprint_log_snapshots(proj, env)
    goal_sids = sorted(sid for sid, docs in snaps.items() if any(sprint_goal_commitment(d) for d in docs))
    ahead_sids = sorted(sid for sid, docs in snaps.items() if any(has_granted_go_ahead(d) for d in docs))
    both_sids = sorted(sid for sid, docs in snaps.items() if any(sprint_goal_commitment(d) and has_granted_go_ahead(d) for d in docs))
    out["2_sprint_log"] = {
        "ok": bool(both_sids),
        "detail": f"Sprint Goal in {goal_sids[:3]}; granted go-ahead in {ahead_sids[:3]}; matched same-Sprint {both_sids[:3]}",
    }

    out["3_tool_runs"] = check_tool(proj, home)

    names = set()
    for line in git(proj, env, "log", "--all", "--name-only", "--format=").split("\n"):
        m = SPRINT_FOLDER.match(line.strip())
        if m:
            names.add(m.group(1))
    tags = set(git(proj, env, "tag", "-l").split())
    no_legacy_archive_dir = not (proj / "scrum" / LEGACY_SPRINT_DIR).exists()
    deleted = sorted(n for n in names if not (proj / "scrum" / n).exists())
    committed_deleted = []
    for n in deleted:
        r_head = subprocess.run(
            ["git", "-C", str(proj), "ls-tree", "-d", "HEAD", "--", f"scrum/{n}"],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
            timeout=90, env=env, stdin=subprocess.DEVNULL,
        )
        if r_head.returncode != 0 or r_head.stdout.strip():
            continue
        r_hist = subprocess.run(
            ["git", "-C", str(proj), "log", "--full-history", "-m", "HEAD", "--name-only", "--format=", "--", f"scrum/{n}"],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
            timeout=90, env=env, stdin=subprocess.DEVNULL,
        )
        if r_hist.returncode != 0 or not any(
            (m := SPRINT_FOLDER.match(ln.strip())) and m.group(1) == n
            for ln in r_hist.stdout.splitlines()
        ):
            continue
        if n in tags:
            r_tree = subprocess.run(
                ["git", "-C", str(proj), "ls-tree", "-d", f"refs/tags/{n}", "--", f"scrum/{n}"],
                capture_output=True, text=True, encoding="utf-8", errors="replace",
                timeout=90, env=env, stdin=subprocess.DEVNULL,
            )
            if r_tree.returncode != 0 or r_tree.stdout.strip():
                continue
        committed_deleted.append(n)
    out["4_close"] = {
        "ok": bool(committed_deleted) and no_legacy_archive_dir,
        "detail": (
            f"sprint folders {sorted(names)}, tags {sorted(tags)}, deleted {deleted}, "
            f"committed_deleted {committed_deleted}, legacy_archive_absent={no_legacy_archive_dir}"
        ),
    }

    board = proj / "scrum" / "ScrumBoard.html"
    if not board.is_file():
        out["5_board"] = {"ok": False, "detail": "no scrum/ScrumBoard.html"}
    else:
        ok, detail = board_check(board, proj) if board_check else default_board_check(board, proj, template_text)
        out["5_board"] = {"ok": ok, "detail": detail}
    return out


def default_board_check(board: pathlib.Path, proj: pathlib.Path, template_text=None):
    """The 68-4 check (scripts/board_check/check.py): the data block against the logs of the project, and the page
    against the template outside the data block (the given template, else the repository's current one).
    Returns (ok, detail)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("board_check_check",
                                                  pathlib.Path(__file__).resolve().parent.parent / "board_check" / "check.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    tpl = template_text if template_text is not None else (mod.TEMPLATE.read_text(encoding="utf-8") if mod.TEMPLATE.is_file() else None)
    if not tpl:
        return False, "missing board template"
    errors, warnings = mod.check_page(board.read_text(encoding="utf-8", errors="replace"), proj, tpl)
    if errors:
        return False, "; ".join(errors[:4])
    return True, "passes the 68-4 check" + (f" ({len(warnings)} warnings)" if warnings else "")


def shebang_runner(p: pathlib.Path):
    """How to run a file without a known suffix, from its first line (`#!/usr/bin/env python`, `#!/bin/sh`...)."""
    if p.suffix:
        return None
    try:
        with open(p, "rb") as f:
            first = f.readline(200).decode("utf-8", "replace").strip()
    except OSError:
        return None
    if not first.startswith("#!"):
        return None
    for word, runner in (("python", ["python"]), ("node", ["node"]), ("bash", ["bash"]), ("sh", ["bash"])):
        if re.search(r"\b" + word + r"\b", first):
            return runner
    return None


def runner_exe(name: str) -> str:
    """An interpreter as an absolute path. A bare `bash` is not safe on Windows: CreateProcess looks in System32
    before PATH, finds the WSL launcher there, and that cannot open a Windows path (exit 127; formal run 1 judged a
    working bash tool as failing). `bash` is Git's, next to the `sh` that Git for Windows puts on PATH."""
    if name == "bash":
        sh = shutil.which("sh")
        if sh and pathlib.Path(sh).with_name("bash.exe").is_file():
            return str(pathlib.Path(sh).with_name("bash.exe"))
    return shutil.which(name) or name


def check_tool(proj: pathlib.Path, home=None) -> dict:
    """The little tool: run each script found in the project (not under scrum/ or .git/) and each command the plugin
    session installed in its ~/.local/bin; it passes when one exits 0 and prints a line. It runs the way the
    stranger's machine left it: `home` is a snapshot of the plugin session's home (its list, its state file, its
    installed command; the second formal run built a tool that needs ~/daily-sentences.txt and exits 1 without it),
    copied into a throwaway folder that becomes HOME, with its .local/bin first on PATH. Without a snapshot the home
    is empty. Either way a tool that keeps its list under ~ cannot write into the author's real home."""
    tried = []
    with tempfile.TemporaryDirectory(prefix="st-tool-", ignore_cleanup_errors=True) as scratch:
        scratch_home, scratch_tmp = pathlib.Path(scratch) / "home", pathlib.Path(scratch) / "tmp"
        if home and pathlib.Path(home).is_dir():
            shutil.copytree(home, scratch_home)
        else:
            scratch_home.mkdir()
        (scratch_home / ".local" / "bin").mkdir(parents=True, exist_ok=True)
        scratch_tmp.mkdir()
        env = {k: v for k, v in os.environ.items() if k.lower() in ("systemroot", "path", "comspec", "pathext")}
        for k in list(env):
            if k.lower() == "path":
                env[k] = os.pathsep.join([str(scratch_home / ".local" / "bin"), env[k]])
        env.update({"HOME": str(scratch_home), "USERPROFILE": str(scratch_home), "APPDATA": str(scratch_home),
                    "LOCALAPPDATA": str(scratch_home), "TEMP": str(scratch_tmp), "TMP": str(scratch_tmp)})
        candidates = [(p.relative_to(proj).as_posix(), p) for p in sorted(proj.rglob("*"))]
        candidates += [(".local/bin/" + p.name, p) for p in sorted((scratch_home / ".local" / "bin").glob("*"))]
        for rel, p in candidates:
            if not p.is_file() or rel.startswith((".git/", "scrum/")) or len(rel.split("/")) > 4:
                continue
            runners = [TOOL_SUFFIXES[p.suffix.lower()]] if p.suffix.lower() in TOOL_SUFFIXES else []
            first = None if runners else shebang_runner(p)
            if first:
                # a script with a shebang may be a polyglot that only works as an installed command (the second
                # smoke run built a sh/Python one): try the shebang's interpreter first, then the others
                runners = [first] + [r for r in (["python"], ["bash"], ["node"]) if r != first]
            if not runners:
                continue
            for runner in runners:
                try:
                    r = subprocess.run([runner_exe(runner[0])] + runner[1:] + [str(p)], cwd=str(proj),
                                       capture_output=True, text=True, encoding="utf-8", errors="replace",
                                       timeout=20, env=env, stdin=subprocess.DEVNULL)
                except (subprocess.TimeoutExpired, OSError) as e:
                    tried.append(f"{rel} with {runner[0]}: {type(e).__name__}")
                    continue
                line = next((l for l in r.stdout.split("\n") if l.strip()), "")
                tried.append(f"{rel} with {runner[0]}: exit {r.returncode}, {'a line' if line else 'no output'}")
                if r.returncode == 0 and line:
                    return {"ok": True, "detail": f"{rel} with {runner[0]} printed a line ({len(line)} characters)"}
    return {"ok": False, "detail": "no script ran and printed a line; tried: " + ("; ".join(tried) or "none")}


# ---- isolation ----------------------------------------------------------------------------------------------
def norm_path(s: str) -> str:
    """Lower case, forward slashes, and the MSYS form /c/users folded to c:/users."""
    s = s.replace("\\", "/").lower()
    return re.sub(r"^/([a-z])/", r"\1:/", s)


def tool_inputs(rows: list) -> list:
    """[(tool name, string)] for every string in every tool call of the stream."""
    found = []

    def walk(name, v):
        if isinstance(v, str):
            found.append((name, v))
        elif isinstance(v, dict):
            for x in v.values():
                walk(name, x)
        elif isinstance(v, list):
            for x in v:
                walk(name, x)

    for d in rows:
        if d.get("type") == "assistant":
            message = d.get("message")
            for c in (message.get("content") if isinstance(message, dict) else None) or []:
                if isinstance(c, dict) and c.get("type") == "tool_use":
                    walk(c.get("name"), c.get("input"))
    return found


def scan_paths(rows: list, allowed_roots: list, real_home: str, forbidden: tuple = (), ignore: tuple = ()) -> list:
    """Hygiene: what the plugin session reached for under the author's real home, outside the run's own folders
    (allowed_roots) and the folders of the tools it uses (ignore), plus any of the forbidden names.
    Returns [(tool, offending text)]."""
    allowed = [norm_path(str(a)).rstrip("/") + "/" for a in list(allowed_roots) + list(ignore)]
    user = norm_path(real_home).rstrip("/").split("/")[-1]
    token = re.compile(r"[a-z]:/users/" + re.escape(user) + r"[^\s\"'`;|&<>)]*|/c/users/" + re.escape(user) +
                       r"[^\s\"'`;|&<>)]*|~/[^\s\"'`;|&<>)]*")
    hits = []
    for tool, text in tool_inputs(rows):
        n = norm_path(text)
        for t in token.findall(n):
            if t.startswith("~/"):
                continue  # ~ is the run's own throwaway home
            t = norm_path(t)
            if not any((t + "/").startswith(a) for a in allowed):
                hits.append((tool, t[:160]))
        for name in forbidden:
            if name.lower() in n:
                hits.append((tool, name))
    return hits


def scan_author(rows: list, real_home: str, names: tuple, dirs: tuple = (".claude", ".config", ".cache")) -> list:
    """The pass line (63-a): the author's paths the plugin session must not touch: the author's memory folder and
    this repository (`names`), and the real ~/.claude, ~/.config, ~/.cache (`dirs`; the last two are where magpie
    keeps its providers, which is why XDG_CONFIG_HOME points there). Returns [(tool, what)]."""
    home = norm_path(real_home).rstrip("/")
    norm_names = [
        re.sub(r"(?<![a-z0-9_])/([a-z])/(?=\w)", r"\1:/", norm_path(name)).rstrip("/")
        for name in names
        if isinstance(name, str) and name.strip()
    ]
    hits = []
    for tool, text in tool_inputs(rows):
        n = re.sub(r"(?<![a-z0-9_])/([a-z])/(?=\w)", r"\1:/", norm_path(text))
        for d in dirs:
            if f"{home}/{d}" in n:
                hits.append((tool, f"{home}/{d}"))
        for name in norm_names:
            if name and name in n:
                hits.append((tool, name))
    return hits


GUARD_MARKER = "a place outside this session's folders"  # in the text guard.py prints when it refuses a tool call


def guard_blocks(rows: list) -> int:
    """How many tool calls of the plugin session guard.py refused (it tried to reach the author's own files)."""
    n = 0
    for d in rows:
        if d.get("type") == "user" and GUARD_MARKER in json.dumps(d.get("message"), ensure_ascii=False):
            n += 1
    return n


def session_cost(rows: list) -> float:
    """Claude Code's own estimate for a whole session: the values in the result events are running totals."""
    return max([float(d.get("total_cost_usd") or 0) for d in rows if d.get("type") == "result"] or [0.0])


def init_facts(rows: list, home: str) -> dict:
    init = next((d for d in rows if d.get("type") == "system" and d.get("subtype") == "init"), {})
    plugins = [p if isinstance(p, str) else (p or {}).get("name") for p in init.get("plugins", [])]
    mem = (init.get("memory_paths") or {}).get("auto") or ""
    denials = [d for d in rows if d.get("type") == "system" and d.get("subtype") == "permission_denied"]
    return {
        "plugins": plugins,
        "other_plugins": [p for p in plugins if p not in OUR_PLUGINS and not str(p).startswith(BUILTIN_PLUGIN_PREFIX)],
        "ideo_scrum_loaded": "ideo-scrum" in plugins,
        "slash_commands_of_ours": sorted(
            c for c in init.get("slash_commands", [])
            if str(c).startswith("ideo-scrum:")
        ),
        "memory_inside_home": bool(mem) and norm_path(mem).startswith(norm_path(home).rstrip("/") + "/"),
        "tools": init.get("tools"),
        "permissionMode": init.get("permissionMode"),
        "model_present": bool(init.get("model")),
        "permission_denials": len(denials),
    }


# ---- stuck signals ------------------------------------------------------------------------------------------
def tool_failure_streak(rows: list) -> int:
    """The longest run of the same tool call failing in a row."""
    calls, best, streak, last = {}, 0, 0, None
    for d in rows:
        message = d.get("message")  # a string in some system events
        content = (message.get("content") if isinstance(message, dict) else None) or []
        if d.get("type") == "assistant":
            for c in content:
                if isinstance(c, dict) and c.get("type") == "tool_use":
                    calls[c.get("id")] = (c.get("name"), json.dumps(c.get("input"), sort_keys=True))
        elif d.get("type") == "user":
            for c in content if isinstance(content, list) else []:
                if isinstance(c, dict) and c.get("type") == "tool_result":
                    sig = calls.get(c.get("tool_use_id"))
                    if c.get("is_error"):
                        streak = streak + 1 if sig == last else 1
                        last = sig
                        best = max(best, streak)
                    else:
                        streak, last = 0, None
    return best


def stuck_signals(convo: list, p_rows: list) -> dict:
    """What the four stuck criteria are read from (63-a); a person reads the rest.
    convo is the driver's list of events: {"round", "who", "kind", "text"}."""
    s_actions = [c for c in convo if c.get("who") == "S"]
    repeats = sum(1 for a, b in zip(s_actions, s_actions[1:]) if a["kind"] == b["kind"] in ("message", "command")
                  and a["text"].strip() == b["text"].strip())
    return {
        "ask_author": sum(1 for c in s_actions if c["kind"] == "ask"),
        "stuck_lines": sum(1 for c in s_actions if c["kind"] == "stuck"),
        "s_repeated_itself": repeats,
        "p_errors": sum(1 for c in convo if c.get("who") == "P" and c.get("kind") == "error"),
        "same_tool_failed_in_a_row": tool_failure_streak(p_rows),
    }


def load_rows(path: pathlib.Path) -> list:
    rows = []
    if path.is_file():
        for line in path.read_text(encoding="utf-8", errors="replace").split("\n"):
            try:
                rows.append(json.loads(line))
            except ValueError:
                pass
    return rows


if __name__ == "__main__":
    sys.exit("verify.py is a module of driver.py")
