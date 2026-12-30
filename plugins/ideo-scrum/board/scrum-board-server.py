#!/usr/bin/env python3
"""Local read-only auto-updating ScrumBoard HTTP service and static snapshot builder.

Runs with the Python 3 standard library alone (`python -I -X utf8`):
  - Discovers single-root or multi-product `<track>/scrum/` tracks (honoring optional
    repo-root `.ideo-scrum-tracks` manifests or bounded 5-level / 3000-dir BFS while
    skipping fixture/test/build/hidden segments, symlinks/junctions, and nested `.git`).
  - Extracts active `ProductBacklog.md`, `sprint-*/SprintBacklog.md` (3-column `How`
    slices, known-ID attribution, 5 Sprint Gates), and `ideo-*/IdeoBacklog.md` (5 mode
    Gates) from the working tree first and track-scoped local `refs/heads/` second.
  - Protects live refreshes via per-`(track, log)` `WatcherSnapshotState` so non-atomic
    `0 B` truncations, unclosed `## 3. How` writes, or mid-save syntax glitches retain
    the last valid snapshot with `stale: true` instead of blanking or returning `500`.
  - Binds to `127.0.0.1` by default (`--port` or `PORT`, default `8765`), serves only
    `GET` and `HEAD` (`405` otherwise) with `Cache-Control: no-store` and
    `X-Content-Type-Options: nosniff`, and restricts routes to `/`, `/scrum/ScrumBoard.html`,
    `/api/board` (`?since=<fp>`), and validated active track logs via `/log`.
"""
from __future__ import annotations

import argparse
import contextlib
import copy
import datetime
import hashlib
import http.server
import io
import json
import os
import pathlib
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
DEFAULT_TEMPLATE = HERE / "scrum-board-template.html"
PLACEHOLDER = '{"todo": "Replace this line with the board JSON data object."}'

LOG_FILES = {"sprint": "SprintBacklog.md", "ideo": "IdeoBacklog.md"}
GROUPS = ("sprint", "next", "later")
LATER_STATUS_RE = re.compile(r"以后|\blater\b", re.I)

EXCLUDED_SEGMENTS = frozenset({
    "scrum", "node_modules", "vendor", "dist", "build", "out", "target",
    "fixtures", "__fixtures__", "testdata", "test", "tests", "__tests__",
    "spec", "specs", "e2e", "examples", "samples", "snapshots", "__snapshots__",
    "tmp", "temp", "coverage", "bower_components", "venv", "__pycache__",
})

REPARSE_LINK_TAGS = (0xA000000C, 0xA0000003)
UNSAFE_FOLDER_RE = re.compile(r"[/\\\x00-\x1f\x7f]")

WORK_ITEM_COL_RE = re.compile(r"^(?:work[ \t]+item|工作项)$", re.I)
DONE_WHEN_COL_RE = re.compile(r"^(?:done[ \t]+when|完成条件)$", re.I)
DONE_COL_RE = re.compile(r"^(?:done|完成)$", re.I)
SLICE_COL_RE = re.compile(r"^(?:slice|切片)$", re.I)
PLAN_COL_RE = re.compile(r"^(?:actionable[ \t]+plan|plan|行动计划|可执行计划)$", re.I)
SEP_CELL_RE = re.compile(r"^:?-+:?$")
CELL_PIPE_RE = re.compile(r"(?<!\\)(?:\\\\)*\|")
TRAILING_OUTER_PIPE_RE = re.compile(r"(?<!\\)(?:\\\\)*\|$")
INLINE_CODE_SPAN_RE = re.compile(r"(`+)(?!`)(.*?)(?<!`)\1(?!`)")
LIST_MARKER_RE = re.compile(r"^(?:[-*+]|\d+[.)])[ \t]")
GATE_LEAD_RE = re.compile(r"^(?:[-*+][ \t]+\[[ xX]\][ \t]+)?\*{0,2}(?:Gate|阶段门)\s*[（(]", re.I)
HOW_SECTION_RE = re.compile(
    r"^##[ \t]+(?:"
    r"(?:[34]\.[ \t]*)?How(?=[ \t]*(?:$|[^A-Za-z0-9 \t-])|[ \t]+-(?![A-Za-z0-9]))"
    r"|(?:[34]\.[ \t]*)?(?:如何做|方案)(?=$|[ \t:：(（—–/-])"
    r"|3\.(?![ \t]*(?:What|Refinement|HMW)(?:$|[^A-Za-z])|[ \t]*How(?:[ \t]+[A-Za-z]|-))"
    r")",
    re.M | re.I,
)
_INCREMENT_HEADING_CORE = (
    r"##[ \t]+(?:"
    r"(?:[45]\.[ \t]*)?Increment(?=[ \t]*(?:$|[^A-Za-z0-9 \t-])|[ \t]+-(?![A-Za-z0-9]))"
    r"|(?:[45]\.[ \t]*)?增量(?=$|[ \t:：(（—–/-])"
    r"|4\.(?![ \t]*(?:How(?=[ \t]*(?:$|[^A-Za-z0-9 \t-])|[ \t]+-(?![A-Za-z0-9]))|(?:如何做|方案)(?=$|[ \t:：(（—–/-])))"
    r")"
)
INCREMENT_SECTION_RE = re.compile(r"^" + _INCREMENT_HEADING_CORE, re.M | re.I)
REFINEMENT_SECTION_RE = re.compile(
    r"^##[ \t]+(?:(?:2(?:\.[ \t]*|[ \t]+))?(?:Refinement(?=[ \t]*(?:$|[^A-Za-z0-9 \t]))|精化(?=$|[ \t:：(（])))",
    re.I,
)
WHAT_OR_CH2_SECTION_RE = re.compile(
    r"^##[ \t]+(?:(?:[23]\.[ \t]*)?What(?=[ \t]*(?:$|[^A-Za-z0-9 \t]))|2(?:\b|\.))",
    re.I,
)
_HOW_INC_CORE = r"(?:Gate|阶段门)[ \t]*[（(][ \t]*How[ \t]*(?:→|->)[ \t]*Increment[ \t]*[）)]"
HOW_CLOSE_ANCHOR_RE = re.compile(
    r"^(?:"
    + _INCREMENT_HEADING_CORE
    + r"|"
    r"[-*+][ \t]+\[[ xX]\][ \t]+(?:\*\*" + _HOW_INC_CORE + r"\*\*|" + _HOW_INC_CORE + r")(?:[ \t]*[:：—–-][ \t]*\S.*|[ \t]*)$|"
    r"[-*+][ \t]+\[[ xX]\][ \t]+\*\*" + _HOW_INC_CORE + r"[ \t]*[:：]\*\*[ \t]*\S.*$|"
    r"(?:[-*>][ \t]*)?(?:\*\*" + _HOW_INC_CORE + r"(?:\*\*[ \t]*[:：]|[ \t]*[:：]\*\*)|" + _HOW_INC_CORE + r"[ \t]*[:：])[ \t]*\S.*$"
    r")",
    re.M | re.I,
)
_GATE_DANGLING_SEP_RE = re.compile(r"[:：—–-]\*{0,2}[ \t]*$")
_GATE_TRUNCATED_LEAD_RE = re.compile(
    r"^(?:[-*+][ \t]+\[[ xX]?\]?[ \t]*|[-*>][ \t]*)?\*{0,2}(?:Gate|阶段门)(?:$|[ \t]*[（(])",
    re.I,
)
NUMERIC_PAREN_PBI_RE = re.compile(r"(?<![A-Za-z0-9_])\(\s*(\d+(?:[ \t]*[,/，、;；][ \t]*\d+)*)\s*\)")
COL2_LEGACY_TICK_RE = re.compile(
    r"^(?:(?:\([^)\n]+\)|\[[^\]\n]+\])[ \t,;/，、；]*)*\*{0,2}(?:✓|✔|✅|☑|\[[xX ]\])\*{0,2}"
)
PLACEHOLDER_VAL_RE = re.compile(r"^<[^>\n]+>$")
PURE_DASH_RE = re.compile(r"^[-—–]+$")
PRODUCT_NAME_SPLIT_RE = re.compile(r"——| — |：|: ")

PBI_PLACEHOLDER_HEADING_RE = re.compile(
    r"^<[^>\n]+>(?:[ \t]*[:：][ \t]*<[^>\n]+>|[ \t]+(?:——|[—–-])[ \t]+<[^>\n]+>|[ \t]+<[^>\n]+>)?$"
)
LEGACY_SUBSEC_HEADING_RE = re.compile(
    r"^(?:current\s+(?:items|pbis?)|done\s+and\s+closed|archived?\s+items|当前的\s*pbi|当前条目|现有条目|已完成与已关闭)\b",
    re.I,
)
UNPROMOTED_PBI_RE = re.compile(
    r"^(?:`?[A-Za-z]+-\d+`?|`?#\d+`?|`?\d+`?)(?:[ \t]*[:：][ \t]*|[ \t]+(?:——|[—–-])[ \t]+)"
)
CHAPTER3_HEADING_RE = re.compile(
    r"^(#{1,2})[ \t]*(?:"
    r"3(?:\.|[ \t]|、|$)|三(?:、|\.|[ \t]|$)|"
    r"Product[ \t]+Backlog[ \t]+Items(?=[ \t]*(?:$|[:：(（—–/-])|[ \t]+#+[ \t]*$)|"
    r"(?<=##)[ \t]+(?:Backlog[ \t]+Items(?=[ \t]*(?:$|[:：(（—–/-])|[ \t]+#+[ \t]*$)|"
    r"产品日志条目(?=[ \t]*(?:$|[:：(（—–/-])|[ \t]+#+[ \t]*$)|"
    r"产品待办(?:事项|列表)?(?=[ \t]*(?:$|[:：(（—–/-])|[ \t]+#+[ \t]*$)|"
    r"待办(?:事项|列表)?(?=[ \t]*(?:$|[:：(（—–/-])|[ \t]+#+[ \t]*$))"
    r")",
    re.I,
)
ARCHITECTURE_HEADING_RE = re.compile(
    r"^#{2,3}[ \t]+(?:2\.2\b|(?:Architecture|架构)(?=[ \t]*(?:$|[:：(（—–/-])|[ \t]+#+[ \t]*$))",
    re.I,
)
PB_PRODUCT_HEADING_RE = re.compile(
    r"^#{2,3}[ \t]+(?:1\.1(?:\.|、|[ \t:：(（—–/-]|$)|(?:Product|产品)(?=[ \t]*(?:$|[:：(（—–/-])|[ \t]+#+[ \t]*$))",
    re.I,
)
PB_GOAL_HEADING_RE = re.compile(
    r"^#{2,3}[ \t]+(?:1\.2(?:\.|、|[ \t:：(（—–/-]|$)|(?:Product[ \t]+Goal|产品目标)(?=[ \t]*(?:$|[:：(（—–/-])|[ \t]+#+[ \t]*$))",
    re.I,
)
_PB_PAST_CH1_RE = re.compile(
    r"^#{1,2}[ \t]+(?:[2-9](?:\.|[ \t]|、)|[二三四五六七八九十](?:、|\.|[ \t]))|"
    r"^##[ \t]+(?:"
    r"(?:Context|Architecture|Stakeholders|Product[ \t]+Backlog[ \t]+Items|Backlog[ \t]+Items)(?=[ \t]*(?:$|[:：(（—–/-])|[ \t]+#+[ \t]*$)|"
    r"(?:背景|上下文|架构|利益相关者|产品待办(?:事项|列表)?|产品日志条目|待办(?:事项|列表)?)(?=[ \t]*(?:$|[:：(（—–/-])|[ \t]+#+[ \t]*$)"
    r")",
    re.I,
)
PBI_HEADING_RE = re.compile(
    r"^(?:"
    r"`?([A-Za-z][A-Za-z0-9_-]*)`?(?:[ \t]*[:：][ \t]*|[ \t]+(?:——|[—–-])[ \t]+|[ \t]+)"
    r"|"
    r"`?(#?\d+)`?(?:[ \t]*[:：][ \t]*|[ \t]+(?:——|[—–-])[ \t]+)"
    r")(.+?)\s*$"
)
_PBI_KEYS_PAT = (
    r"(Status|状态|当前状态|Size|规模|大小|Place|位置|架构定位|"
    r"User[ \t]+story|用户故事|Refinement|精化)"
)
PBI_FIELD_RES = (
    re.compile(r"^[-*][ \t]+\*\*" + _PBI_KEYS_PAT + r"\*\*[ \t]*[:：][ \t]*(.*)$", re.I),
    re.compile(r"^[-*][ \t]+\*\*" + _PBI_KEYS_PAT + r"[ \t]*[:：]\*\*[ \t]*(.*)$", re.I),
    re.compile(r"^[-*][ \t]+" + _PBI_KEYS_PAT + r"[ \t]*[:：][ \t]*(.*)$", re.I),
)
PBI_FIELD_CANON = {
    "status": "status", "状态": "status", "当前状态": "status",
    "size": "size", "规模": "size", "大小": "size",
    "place": "place", "位置": "place", "架构定位": "place",
    "user story": "user_story", "用户故事": "user_story",
    "refinement": "refinement", "精化": "refinement",
}

SPRINT_GATE_SPECS = (
    ("refinement-what", "refinement", "what"),
    ("what-how", "what", "how"),
    ("how-increment", "how", "increment"),
    ("increment-test", "increment", "test"),
    ("test-close", "test", "close"),
)
SPRINT_GATE_MAP = {
    **{(a, b): gid for gid, a, b in SPRINT_GATE_SPECS},
    ("why", "what"): "why-what",
}
_SPRINT_GATE_CORE = (
    r"(?:Gate|阶段门)[ \t]*[（(][ \t]*"
    r"(Refinement|Why|What|How|Increment|Test)[ \t]*(?:→|->)[ \t]*(What|How|Increment|Test|Close)"
    r"[ \t]*[）)]"
)
_GATE_CHECKBOX_LEAD = r"^[-*+][ \t]+\[([ xX])\][ \t]+"
_GATE_OPT_SEP_TAIL = (
    r"(?:[ \t]*(?:[:：][ \t]*(?:[—–-]+[ \t]*)?|[—–-]+[ \t]*(?:[:：][ \t]*)?)(.*)|[ \t]*)$"
)
SPRINT_CHECKBOX_GATE_RES = (
    re.compile(_GATE_CHECKBOX_LEAD + r"\*\*" + _SPRINT_GATE_CORE + r"\*\*" + _GATE_OPT_SEP_TAIL, re.I),
    re.compile(_GATE_CHECKBOX_LEAD + r"\*\*" + _SPRINT_GATE_CORE + r"[ \t]*[:：]\*\*[ \t]*(?:[—–-]+[ \t]*)?(.*)$", re.I),
    re.compile(_GATE_CHECKBOX_LEAD + _SPRINT_GATE_CORE + _GATE_OPT_SEP_TAIL, re.I),
)
SPRINT_GATE_LINE_RES = (
    re.compile(r"^(?:[-*>][ \t]*)?\*\*" + _SPRINT_GATE_CORE + r"\*\*[ \t]*[:：][ \t]*(.*)$", re.I),
    re.compile(r"^(?:[-*>][ \t]*)?\*\*" + _SPRINT_GATE_CORE + r"[ \t]*[:：]\*\*[ \t]*(.*)$", re.I),
    re.compile(r"^(?:[-*>][ \t]*)?" + _SPRINT_GATE_CORE + r"[ \t]*[:：][ \t]*(.*)$", re.I),
)

IDEO_MODES = ("Empathize", "Define", "Ideate", "Prototype", "Test")
IDEO_MODE_MAP = {m.lower(): m for m in IDEO_MODES}
_IDEO_MODE_HEADING_RE = re.compile(
    r"^##\s+(?:[1-5](?:\.|、)?\s+)?(?:(?:Empathize|Define|Ideate|Prototype|Test)\b|共情|同理|定义|构思|发散|原型|测试)",
    re.I,
)
_PENDING_PREFIX_RE = re.compile(r"^(?:p|pe|pen|pend|pendi|pendin)$", re.I)
_IDEO_GATE_CORE = (
    r"(?:Gate|阶段门)[ \t]*[（(][ \t]*"
    r"(Empathize|Define|Ideate|Prototype|Test)[ \t]*(?:→|->)[ \t]*([^）)\n]+?)"
    r"[ \t]*[）)]"
)
IDEO_CHECKBOX_GATE_RES = (
    re.compile(_GATE_CHECKBOX_LEAD + r"\*\*" + _IDEO_GATE_CORE + r"\*\*" + _GATE_OPT_SEP_TAIL, re.I),
    re.compile(_GATE_CHECKBOX_LEAD + r"\*\*" + _IDEO_GATE_CORE + r"[ \t]*[:：]\*\*[ \t]*(?:[—–-]+[ \t]*)?(.*)$", re.I),
    re.compile(_GATE_CHECKBOX_LEAD + _IDEO_GATE_CORE + _GATE_OPT_SEP_TAIL, re.I),
)
IDEO_GATE_LINE_RES = (
    re.compile(r"^(?:[-*>][ \t]*)?\*\*" + _IDEO_GATE_CORE + r"\*\*[ \t]*[:：][ \t]*(.*)$", re.I),
    re.compile(r"^(?:[-*>][ \t]*)?\*\*" + _IDEO_GATE_CORE + r"[ \t]*[:：]\*\*[ \t]*(.*)$", re.I),
    re.compile(r"^(?:[-*>][ \t]*)?" + _IDEO_GATE_CORE + r"[ \t]*[:：][ \t]*(.*)$", re.I),
)
GATE_ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}(?:[T ]\d{2}:\d{2}(?::\d{2})?(?:Z|[+-]\d{2}:\d{2})?)?")
GATE_HAS_WORD_RE = re.compile(r"[A-Za-z0-9一-龥]")
GATE_REFUSE_LEAD_RE = re.compile(
    r"^(?:(?:PO|Product[ \t]+Owner|Master|SM|Scrum[ \t]+Master)(?:[ \t]*[:：][ \t]*|[ \t]+|(?=[一-龥])))?(?:"
    r"pending|tbd|todo|none|n/?a|no(?:\b|[\s,.:;—–-])|no[-\s]+go|"
    r"denied|rejected|declined|refused|withheld|blocked|unapproved|unauthorized|returned|rework\b|"
    r"not\s+(?:yet(?:\s+[a-z]+)?|approved|authorized|granted|given)|"
    r"(?:still\s+)?awaiting|(?<!timed-)waiting|hold\b|"
    r"待定|待签|待放行|待批准|待授权|待审|待\s*po\b|"
    r"尚未(?:放行|批准|授权|签发)?|暂未(?:放行|批准|授权|签发)?|未获?(?:放行|批准|授权|签发)|未通过|"
    r"暂缓|暂无(?:决定)?|拒绝|驳回|打回|退回|返工|否决|不(?:予)?(?:放行|批准|同意)|"
    r"(?<!限时)等待|(?:无|否)(?:$|[\s，,、。：:（(—–-])"
    r")",
    re.I,
)

HEADER_META_KEY_RE = re.compile(
    r"^(?:(?:Question|For|Now|Opened|Started|Closed|Archived|Updated|Status|Branch|"
    r"Product Owner|PO|Scrum Master|SM|Developers?|Owner|Author|Facilitator|Participants|"
    r"Waiting for PO|Full Definition of Done)\s*:(?!//)|"
    r"Closes when\b|Opened\s+\d)"
)
FULLWIDTH_HEADER_KEY_RE = re.compile(r"^(Question|For|Now|Waiting for PO)\s*：")

PBI_COL_RE = re.compile(r"^pbi$", re.I)
UNREGISTERED_NEW_RE = re.compile(r"^new(?:-\d+)?$", re.I)
SELECTED_PBIS_LINE_RE = re.compile(
    r"^(?:[-*>]\s*)?(?:\*\*)?(?:selected\s+pbis?|选中条目|本期选中条目|入选条目)(?:\*\*)?\s*[:：]\s*(?:\*\*)?\s*(.+)$",
    re.I,
)

_LEAD_STRIP_CHARS = "\"'`\u201c\u2018\u300c\u300e\uff08\u3010"
_TAIL_STRIP_CHARS = "\"'`\u201d\u2019\u300d\u300f\uff09\u3011\uff0c\u3002\uff1b\uff1a\u3001\uff1f\uff01,;:?!)]"


# ---------------------------------------------------------------- filesystem & git safety

def _clean_git_env() -> dict[str, str]:
    return {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}


def git_text_checked(root: pathlib.Path, *args: str) -> tuple[bool, str]:
    try:
        r = subprocess.run(
            ["git", "-C", str(root), *args],
            capture_output=True, text=True, encoding="utf-8", env=_clean_git_env(),
        )
    except OSError:
        return False, ""
    return (True, r.stdout) if r.returncode == 0 else (False, "")


def git_raw_checked(root: pathlib.Path, *args: str) -> tuple[bool, bytes]:
    try:
        r = subprocess.run(
            ["git", "-C", str(root), *args],
            capture_output=True, env=_clean_git_env(),
        )
    except OSError:
        return False, b""
    return (True, r.stdout) if r.returncode == 0 else (False, b"")


def git_text(root: pathlib.Path, *args: str) -> str | None:
    ok, out = git_text_checked(root, *args)
    return out if ok else None


def git_raw(root: pathlib.Path, *args: str) -> bytes | None:
    ok, out = git_raw_checked(root, *args)
    return out if ok else None


def norm_nl(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def _is_link_or_junction(path: pathlib.Path | str, st: os.stat_result) -> bool:
    if stat.S_ISLNK(st.st_mode):
        return True
    if getattr(st, "st_reparse_tag", 0) in REPARSE_LINK_TAGS:
        return True
    isj = getattr(os.path, "isjunction", None)
    return bool(isj and isj(path))


def is_excluded_segment(seg: str) -> bool:
    return (not seg) or seg.startswith(".") or (seg in EXCLUDED_SEGMENTS)


def is_safe_folder_id(ident: str, prefix: str) -> bool:
    if not isinstance(ident, str) or not ident.startswith(prefix):
        return False
    if ident in (".", "..") or ".." in ident or UNSAFE_FOLDER_RE.search(ident):
        return False
    return len(ident) > len(prefix)


def is_safe_ideo_id(ident: str) -> bool:
    if not isinstance(ident, str):
        return False
    parts = ident.split("/")
    if len(parts) == 1:
        return is_safe_folder_id(parts[0], "ideo-")
    return len(parts) == 2 and is_safe_folder_id(parts[0], "sprint-") and is_safe_folder_id(parts[1], "ideo-")


def normalize_track_arg(raw: str) -> str | None:
    """Normalize a raw track path token identically to commitments.sh normalize_track_arg()."""
    if not isinstance(raw, str) or not raw:
        return None
    s = " ".join(raw.splitlines()).strip(" \t\r\n")
    changed = True
    while changed and s:
        changed = False
        if s[0] in _LEAD_STRIP_CHARS:
            s = s[1:]
            changed = True
        if s and s[-1] in _TAIL_STRIP_CHARS:
            s = s[:-1]
            changed = True
        trimmed = s.strip(" \t\r\n")
        if trimmed != s:
            s = trimmed
            changed = True
    if not s:
        return None
    if s.startswith("\\\\") or s.startswith("//") or s.startswith("/"):
        return None
    if re.match(r"^[A-Za-z]:", s):
        return None
    if any(ord(c) < 32 or ord(c) == 127 for c in s):
        return None
    s = s.replace("\\", "/")
    if "//" in s:
        return None
    if s in (".", "./", "scrum", "./scrum"):
        return "."
    while s.startswith("./"):
        s = s[2:]
    while len(s) > 1 and s.endswith("/"):
        s = s[:-1]
    if s == "scrum":
        return "."
    if len(s) > 6 and s.endswith("/scrum"):
        s = s[:-6]
        while len(s) > 1 and s.endswith("/"):
            s = s[:-1]
    if s in ("", "."):
        return "."
    segs = s.split("/")
    if any(seg in ("", ".", "..") for seg in segs):
        return None
    return s


def inspect_workspace_path(
    root: pathlib.Path,
    rel_path: str | tuple[str, ...],
    expect_dir: bool = False,
) -> tuple[pathlib.Path | None, str | None]:
    """Validate every component under `root` is a real non-symlink/non-junction dir/file inside `root`."""
    try:
        rst = os.lstat(root)
        if _is_link_or_junction(root, rst) or not stat.S_ISDIR(rst.st_mode):
            return None, "project root is not a real directory"
        root_real = root.resolve(strict=True)
    except OSError:
        return None, None
    parts = tuple(rel_path.split("/")) if isinstance(rel_path, str) else tuple(rel_path)
    if not parts or any(p in ("", ".", "..") or "/" in p or "\\" in p for p in parts):
        return None, "invalid workspace relative path: %r" % (rel_path,)
    cur = root
    for idx, part in enumerate(parts):
        cur = cur / part
        rel_str = "/".join(parts[:idx + 1])
        try:
            st = os.lstat(cur)
        except (FileNotFoundError, NotADirectoryError):
            return None, None
        except OSError as e:
            return None, "unreadable workspace path %s: %s" % (rel_str, e)
        if _is_link_or_junction(cur, st):
            return None, "unsafe symlink or junction in working copy: %s" % rel_str
        if idx < len(parts) - 1:
            if not stat.S_ISDIR(st.st_mode):
                return None, None
        elif expect_dir:
            if not stat.S_ISDIR(st.st_mode):
                return None, None
        else:
            if not stat.S_ISREG(st.st_mode):
                return None, "non-regular file at log path: %s" % rel_str
    try:
        resolved = cur.resolve(strict=True)
    except OSError as e:
        return None, "unresolvable workspace path %s: %s" % ("/".join(parts), e)
    if not resolved.is_relative_to(root_real):
        return None, "workspace path escapes project root: %s" % ("/".join(parts))
    return resolved, None


def _dir_readable_and_traversable(path: pathlib.Path) -> bool:
    if not os.access(path, os.R_OK | os.X_OK):
        return False
    try:
        with os.scandir(path) as it:
            next(it, None)
        return True
    except OSError:
        return False


def _has_nested_git(path: pathlib.Path) -> bool:
    git_marker = path / ".git"
    try:
        os.lstat(git_marker)
        return True
    except (FileNotFoundError, NotADirectoryError):
        return False
    except OSError:
        return True


def has_valid_track_scrum(track_dir: pathlib.Path, root_real: pathlib.Path) -> bool:
    scrum_dir = track_dir / "scrum"
    try:
        st_scrum = os.lstat(scrum_dir)
    except OSError:
        return False
    if _is_link_or_junction(scrum_dir, st_scrum) or not stat.S_ISDIR(st_scrum.st_mode):
        return False
    if _has_nested_git(scrum_dir):
        return False
    pb = scrum_dir / "ProductBacklog.md"
    try:
        st_pb = os.lstat(pb)
    except OSError:
        return False
    if _is_link_or_junction(pb, st_pb) or not stat.S_ISREG(st_pb.st_mode):
        return False
    if not os.access(pb, os.R_OK):
        return False
    try:
        pb_real = pb.resolve(strict=True)
        if not pb_real.is_relative_to(root_real):
            return False
    except OSError:
        return False
    return True


def validate_track_dir_only(
    root: pathlib.Path,
    root_real: pathlib.Path,
    rel: str,
    allow_excl: bool = False,
) -> pathlib.Path | None:
    if not rel:
        return None
    if rel == ".":
        return root
    cur = root
    for seg in rel.split("/"):
        if seg in ("", ".", ".."):
            return None
        if not allow_excl and is_excluded_segment(seg):
            return None
        cur = cur / seg
        try:
            st = os.lstat(cur)
        except OSError:
            return None
        if _is_link_or_junction(cur, st) or not stat.S_ISDIR(st.st_mode):
            return None
        if _has_nested_git(cur):
            return None
        try:
            if not cur.resolve(strict=True).is_relative_to(root_real):
                return None
        except OSError:
            return None
    return cur


def validate_track_rel(
    root: pathlib.Path,
    root_real: pathlib.Path,
    rel: str,
    allow_excl: bool = False,
) -> bool:
    vdir = validate_track_dir_only(root, root_real, rel, allow_excl=allow_excl)
    return bool(vdir is not None and has_valid_track_scrum(vdir, root_real))


def discover_tracks(root: pathlib.Path) -> dict:
    """Discover eligible `<track>/scrum/` product tracks with 100% parity to commitments.sh."""
    res = {
        "tracks": [],
        "first_track": "",
        "scan_complete": True,
        "manifest": {
            "used": False,
            "state": "absent",
            "invalidCount": 0,
            "reason": "",
        },
        "warnings": [],
    }
    try:
        rst = os.lstat(root)
        if _is_link_or_junction(root, rst) or not stat.S_ISDIR(rst.st_mode):
            res["scan_complete"] = False
            res["warnings"].append("project root is not a real non-symlink directory")
            return res
        root_real = root.resolve(strict=True)
    except OSError as e:
        res["scan_complete"] = False
        res["warnings"].append("cannot resolve project root: %s" % e)
        return res

    manifest_path = root / ".ideo-scrum-tracks"
    manifest_exists = False
    manifest_st = None
    try:
        manifest_st = os.lstat(manifest_path)
        manifest_exists = True
    except (FileNotFoundError, NotADirectoryError):
        manifest_exists = False
    except OSError:
        manifest_exists = True

    if manifest_exists:
        res["manifest"]["used"] = True
        if (
            manifest_st is None
            or _is_link_or_junction(manifest_path, manifest_st)
            or not stat.S_ISREG(manifest_st.st_mode)
            or not os.access(manifest_path, os.R_OK)
        ):
            reason = "仓根 .ideo-scrum-tracks 非可读普通文件（禁止符号链接、目录或无读权限文件）"
            res["manifest"]["state"] = "invalid"
            res["manifest"]["invalidCount"] = 1
            res["manifest"]["reason"] = reason
            res["warnings"].append(reason)
            return res
        try:
            raw_lines = manifest_path.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            reason = "仓根 .ideo-scrum-tracks 非可读普通文件（禁止符号链接、目录或无读权限文件）"
            res["manifest"]["state"] = "invalid"
            res["manifest"]["invalidCount"] = 1
            res["manifest"]["reason"] = reason
            res["warnings"].append(reason)
            return res

        seen: set[str] = set()
        invalid_count = 0
        for raw_line in raw_lines:
            cleaned = raw_line.replace("\r", "").split("#", 1)[0].strip(" \t")
            if not cleaned:
                continue
            norm = normalize_track_arg(cleaned)
            if norm is not None and validate_track_rel(root, root_real, norm, allow_excl=True):
                if norm not in seen:
                    seen.add(norm)
                    res["tracks"].append(norm)
            else:
                invalid_count += 1
        res["manifest"]["invalidCount"] = invalid_count
        if not res["tracks"]:
            res["manifest"]["state"] = "invalid"
            if invalid_count > 0:
                reason = "仓根 .ideo-scrum-tracks 清单含 %d 项无效路径且无可用产品轨道" % invalid_count
            else:
                reason = "仓根 .ideo-scrum-tracks 清单为空（未列出任何有效产品轨道）"
            res["manifest"]["reason"] = reason
            res["warnings"].append(reason)
        else:
            res["manifest"]["state"] = "valid"
            res["first_track"] = res["tracks"][0]
            if invalid_count > 0:
                res["warnings"].append(
                    ".ideo-scrum-tracks skipped %d invalid or missing track entry(ies)" % invalid_count
                )
        return res

    # Zero-config discovery: root "." first, then iterative level-order BFS (max_depth=5, max_dirs=3000)
    if validate_track_rel(root, root_real, ".", allow_excl=False):
        res["tracks"].append(".")
        res["first_track"] = "."

    if not _dir_readable_and_traversable(root):
        res["scan_complete"] = False
        return res

    visited = 0
    max_depth = 5
    max_dirs = 3000
    cap_hit = False

    def list_sorted_entries(dir_path: pathlib.Path) -> list[str] | None:
        if not _dir_readable_and_traversable(dir_path):
            return None
        try:
            return sorted(os.listdir(dir_path))
        except OSError:
            return None

    lvl1_names = list_sorted_entries(root)
    if lvl1_names is None:
        res["scan_complete"] = False
        return res

    cur_level: list[str] = []
    for seg in lvl1_names:
        if is_excluded_segment(seg):
            continue
        ent = root / seg
        try:
            st = os.lstat(ent)
        except OSError:
            continue
        if _is_link_or_junction(ent, st) or not stat.S_ISDIR(st.st_mode):
            continue
        if _has_nested_git(ent):
            continue
        if not _dir_readable_and_traversable(ent):
            res["scan_complete"] = False
            continue
        visited += 1
        if visited > max_dirs:
            res["scan_complete"] = False
            cap_hit = True
            break
        if has_valid_track_scrum(ent, root_real):
            if not res["tracks"]:
                res["first_track"] = seg
            res["tracks"].append(seg)
        cur_level.append(seg)

    depth = 1
    while cur_level and depth < max_depth and not cap_hit:
        next_level: list[str] = []
        for rel in cur_level:
            parent_dir = root / rel
            names = list_sorted_entries(parent_dir)
            if names is None:
                res["scan_complete"] = False
                continue
            for seg in names:
                if is_excluded_segment(seg):
                    continue
                ent = parent_dir / seg
                try:
                    st = os.lstat(ent)
                except OSError:
                    continue
                if _is_link_or_junction(ent, st) or not stat.S_ISDIR(st.st_mode):
                    continue
                if _has_nested_git(ent):
                    continue
                if not _dir_readable_and_traversable(ent):
                    res["scan_complete"] = False
                    continue
                visited += 1
                if visited > max_dirs:
                    res["scan_complete"] = False
                    cap_hit = True
                    break
                crel = "%s/%s" % (rel, seg)
                if has_valid_track_scrum(ent, root_real):
                    if not res["tracks"]:
                        res["first_track"] = crel
                    res["tracks"].append(crel)
                next_level.append(crel)
            if cap_hit:
                break
        cur_level = next_level
        depth += 1

    if res["scan_complete"] and cur_level and depth >= max_depth:
        for rel5 in cur_level:
            dir5 = root / rel5
            names6 = list_sorted_entries(dir5)
            if names6 is None:
                res["scan_complete"] = False
                break
            for seg6 in names6:
                if is_excluded_segment(seg6):
                    continue
                ent6 = dir5 / seg6
                try:
                    st6 = os.lstat(ent6)
                except OSError:
                    continue
                if _is_link_or_junction(ent6, st6) or not stat.S_ISDIR(st6.st_mode):
                    continue
                if _has_nested_git(ent6):
                    continue
                res["scan_complete"] = False
                break
            if not res["scan_complete"]:
                break

    if not res["scan_complete"]:
        res["warnings"].append(
            "directory scan hit depth/entry or permission bounds; configure .ideo-scrum-tracks if deeper tracks exist"
        )
    return res


# ---------------------------------------------------------------- Markdown log parsing

def _fence_open(line: str) -> tuple[str, int, str]:
    m = re.match(r"^ {0,3}(`{3,})([^`]*)$", line)
    if m:
        return "`", len(m.group(1)), m.group(2)
    m = re.match(r"^ {0,3}(~{3,})(.*)$", line)
    if m:
        return "~", len(m.group(1)), m.group(2)
    return "", 0, ""


def _fence_close(line: str, ch: str, flen: int) -> bool:
    stripped = re.sub(r"^ {0,3}", "", line).rstrip(" \t")
    if len(stripped) < flen:
        return False
    return (ch == "`" and stripped == "`" * len(stripped)) or (ch == "~" and stripped == "~" * len(stripped))


def iter_unfenced(text: str):
    fch, flen = "", 0
    for line in text.split("\n"):
        if flen > 0:
            if _fence_close(line, fch, flen):
                fch, flen = "", 0
            yield None
            continue
        ch, ln, _ = _fence_open(line)
        if ln > 0:
            fch, flen = ch, ln
            yield None
            continue
        yield line


def is_table_sep_row(cells: list[str], ncols: int) -> bool:
    return bool(cells) and len(cells) == ncols and all(re.fullmatch(r":?-+:?", c) for c in cells)


def is_valid_table(rows: list[list[str]]) -> bool:
    return len(rows) >= 2 and len(rows[0]) >= 1 and is_table_sep_row(rows[1], len(rows[0]))


def split_table_row(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if re.search(r"(?<!\\)\|$", s):
        s = s[:-1]
    return [c.replace(r"\|", "|").strip() for c in re.split(r"(?<!\\)\|", s)]


def parse_table_rows(block_lines: list[str]) -> list[list[str]]:
    return [split_table_row(ln) for ln in block_lines]


def commitments(text: str) -> dict[str, str]:
    out: dict[str, str] = {}
    head = ""
    for line in iter_unfenced(text):
        if line is None:
            continue
        if line.startswith("#"):
            head = line.lstrip("# ").strip()
        m = re.match(r"^\|\s*(?:Commitment|承诺)\s*\|\s*(.*?)\s*\|\s*$", line)
        if m:
            h = head.lower()
            if re.search(
                r"definition of done|完成的定义|完成定义|(?:^|[^a-z])dod(?:[^a-z]|$)|outcome done|output done|结果完成|产出完成",
                h,
            ):
                continue
            kind = (
                "sprint_goal" if ("sprint goal" in h or "冲刺目标" in h)
                else "product_goal" if ("product goal" in h or "产品目标" in h)
                else "product" if (
                    "product backlog" not in h
                    and "产品待办" not in h
                    and "产品日志" not in h
                    and ("product" in h or "产品" in h)
                )
                else ""
            )
            if kind and kind not in out:
                out[kind] = m.group(1)
    return out


def split_header_segments(body: str) -> list[str]:
    segs: list[str] = []
    start = 0
    i = 0
    n = len(body)
    while i < n:
        ch = body[i]
        if ch == "\\" and i + 1 < n and body[i + 1] in ("\\", "|", "`"):
            i += 2
            continue
        if ch == "`":
            j = i + 1
            while j < n and body[j] == "`":
                j += 1
            k = j - i
            close_end = -1
            p = j
            while p < n:
                if body[p] == "`":
                    q = p + 1
                    while q < n and body[q] == "`":
                        q += 1
                    if q - p == k:
                        close_end = q
                        break
                    p = q
                else:
                    p += 1
            i = close_end if close_end > 0 else j
            continue
        if ch == "|":
            rest = body[i + 1:].lstrip()
            if HEADER_META_KEY_RE.match(rest) or FULLWIDTH_HEADER_KEY_RE.match(rest):
                segs.append(body[start:i].strip())
                start = i + 1
        i += 1
    segs.append(body[start:].strip())
    return [s for s in segs if s]


def sprint_header(text: str) -> dict:
    out = {"now": "", "waiting": "", "warnings": []}
    seen: set[str] = set()
    fw_seen: set[str] = set()
    for line in iter_unfenced(text):
        if line is None:
            continue
        if re.match(r"^##\s+", line):
            break
        m = re.match(r"^>\s*(.*)$", line)
        if not m:
            continue
        for seg in split_header_segments(m.group(1)):
            km = re.match(r"^(Now|Waiting for PO)\s*:\s*(.*)$", seg)
            if km:
                key = "waiting" if km.group(1) == "Waiting for PO" else "now"
                if key not in seen:
                    out[key] = km.group(2).strip()
                    seen.add(key)
                continue
            fm = FULLWIDTH_HEADER_KEY_RE.match(seg)
            if fm and fm.group(1) in ("Now", "Waiting for PO"):
                raw_k = fm.group(1)
                if raw_k not in fw_seen:
                    out["warnings"].append("header uses full-width colon '%s：'; use ASCII '%s:'" % (raw_k, raw_k))
                    fw_seen.add(raw_k)
    return out


def ideo_header(text: str) -> dict:
    out = {"question": "", "for": "", "now": "", "waiting": "", "warnings": []}
    seen: set[str] = set()
    fw_seen: set[str] = set()
    for line in iter_unfenced(text):
        if line is None:
            continue
        if re.match(r"^##\s+", line):
            break
        m = re.match(r"^>\s*(.*)$", line)
        if not m:
            continue
        for seg in split_header_segments(m.group(1)):
            km = re.match(r"^(Question|For|Now|Waiting for PO)\s*:\s*(.*)$", seg)
            if km:
                raw_key = km.group(1)
                key = "waiting" if raw_key == "Waiting for PO" else raw_key.lower()
                if key not in seen:
                    out[key] = km.group(2).strip()
                    seen.add(key)
                continue
            fm = FULLWIDTH_HEADER_KEY_RE.match(seg)
            if fm:
                raw_k = fm.group(1)
                if raw_k not in fw_seen:
                    out["warnings"].append("header uses full-width colon '%s：'; use ASCII '%s:'" % (raw_k, raw_k))
                    fw_seen.add(raw_k)
    return out


def resolve_ideo_target(ident: str, for_raw: str, open_sprint_ids: set[str]) -> tuple[str, list[str]]:
    warns: list[str] = []
    clean = (for_raw or "").strip()
    if len(clean) >= 2 and clean.startswith("`") and clean.endswith("`") and "`" not in clean[1:-1]:
        clean = clean[1:-1].strip()
    nested_sprint = ident.split("/", 1)[0] if "/" in ident else ""
    if nested_sprint:
        if clean == "../../ProductBacklog.md":
            return "product", warns
        if clean == "../SprintBacklog.md":
            if nested_sprint in open_sprint_ids:
                return nested_sprint, warns
            warns.append(
                "ideo %s: For %r points to %s, which is not an open Sprint (target is unattached)"
                % (ident, for_raw, nested_sprint)
            )
            return "unattached", warns
        m = re.match(r"^\.\./\.\./(sprint-[^/]+)/SprintBacklog\.md$", clean)
        if m:
            sp_id = m.group(1)
            if sp_id in open_sprint_ids:
                return sp_id, warns
            warns.append(
                "ideo %s: For %r points to %s, which is not an open Sprint (target is unattached)"
                % (ident, for_raw, sp_id)
            )
            return "unattached", warns
    else:
        if clean == "../ProductBacklog.md":
            return "product", warns
        m = re.match(r"^\.\./(sprint-[^/]+)/SprintBacklog\.md$", clean)
        if m:
            sp_id = m.group(1)
            if sp_id in open_sprint_ids:
                return sp_id, warns
            warns.append(
                "ideo %s: For %r points to %s, which is not an open Sprint (target is unattached)"
                % (ident, for_raw, sp_id)
            )
            return "unattached", warns
    warns.append(
        "ideo %s: For %r does not match a ProductBacklog.md or open Sprint (target is unattached)"
        % (ident, for_raw)
    )
    return "unattached", warns


def match_pbi_field(line: str) -> tuple[str, str] | None:
    for rx in PBI_FIELD_RES:
        m = rx.match(line)
        if m:
            return m.group(1), m.group(2)
    return None


def _parse_sprint_gate(line: str) -> tuple[str, str, str, bool | None] | None:
    for rx in SPRINT_CHECKBOX_GATE_RES:
        m = rx.match(line)
        if m:
            return m.group(2), m.group(3), (m.group(4) or ""), (m.group(1).lower() == "x")
    for rx in SPRINT_GATE_LINE_RES:
        m = rx.match(line)
        if m:
            return m.group(1), m.group(2), m.group(3), None
    return None


def _parse_ideo_gate(line: str) -> tuple[str, str, str, bool | None] | None:
    for rx in IDEO_CHECKBOX_GATE_RES:
        m = rx.match(line)
        if m:
            return m.group(2), m.group(3), (m.group(4) or ""), (m.group(1).lower() == "x")
    for rx in IDEO_GATE_LINE_RES:
        m = rx.match(line)
        if m:
            return m.group(1), m.group(2), m.group(3), None
    return None


def match_sprint_gate(line: str) -> tuple[str, str, str] | None:
    m = _parse_sprint_gate(line)
    return (m[0], m[1], m[2]) if m else None


def match_ideo_gate(line: str) -> tuple[str, str, str] | None:
    m = _parse_ideo_gate(line)
    return (m[0], m[1], m[2]) if m else None


def _is_incomplete_gate_value(raw_line: str, val: str, checked: bool | None) -> bool:
    """Detect truncated trailing Gate values during non-atomic saves while allowing bare checkbox Gates."""
    s = (val or "").strip().strip("*_`~").strip()
    if checked is not None:
        if not s:
            return bool(_GATE_DANGLING_SEP_RE.search(raw_line.strip()))
    else:
        if not s:
            return True
    if _PENDING_PREFIX_RE.fullmatch(s):
        return True
    m_iso = GATE_ISO_DATE_RE.match(s)
    if m_iso:
        rest = s[m_iso.end():].lstrip(" \t—–-:：")
        if rest:
            head = re.split(r"[；;。\n]", rest, maxsplit=1)[0].strip().strip("*_`~").strip()
            if head and _PENDING_PREFIX_RE.fullmatch(head):
                return True
    return False


def _is_how_close_anchor(line: str) -> bool:
    """True only for `## Increment` / `## 4.` or a completely closed `Gate (How → Increment)` line (never half-written)."""
    s = line.strip()
    if INCREMENT_SECTION_RE.match(s):
        return True
    m = _parse_sprint_gate(s)
    if not m or m[0].lower() != "how" or m[1].lower() != "increment":
        return False
    return not _is_incomplete_gate_value(s, m[2], m[3])


def is_gate_signed(val: str, checked: bool | None = None) -> bool:
    if checked is False:
        return False
    s = (val or "").strip().strip("*_`~").strip()
    if checked is True:
        if not s:
            return True
        if PLACEHOLDER_VAL_RE.fullmatch(s):
            return False
        m_iso = GATE_ISO_DATE_RE.match(s)
        if m_iso:
            rest = s[m_iso.end():].lstrip(" \t—–-:：")
            if not rest:
                return True
            head = re.split(r"[；;。\n]", rest, maxsplit=1)[0].strip().strip("*_`~").strip()
            if head and (GATE_REFUSE_LEAD_RE.match(head) or _PENDING_PREFIX_RE.fullmatch(head)):
                return False
            return True
        head = re.split(r"[；;。\n]", s, maxsplit=1)[0].strip().strip("*_`~").strip()
        if head and (GATE_REFUSE_LEAD_RE.match(head) or _PENDING_PREFIX_RE.fullmatch(head)):
            return False
        return True
    if not s or PLACEHOLDER_VAL_RE.fullmatch(s) or PURE_DASH_RE.fullmatch(s):
        return False
    if not GATE_HAS_WORD_RE.search(s):
        return False
    m_iso = GATE_ISO_DATE_RE.match(s)
    if m_iso:
        rest = s[m_iso.end():].lstrip(" \t—–-:：")
        if not rest:
            return True
        head = re.split(r"[；;。\n]", rest, maxsplit=1)[0].strip().strip("*_`~").strip()
        if head and (GATE_REFUSE_LEAD_RE.match(head) or _PENDING_PREFIX_RE.fullmatch(head)):
            return False
        return True
    head = re.split(r"[；;。\n]", s, maxsplit=1)[0].strip().strip("*_`~").strip()
    if not head or GATE_REFUSE_LEAD_RE.match(head) or _PENDING_PREFIX_RE.fullmatch(head):
        return False
    return True


def sprint_gates(text: str) -> list[dict]:
    by_id = {gid: {"id": gid, "signed": False, "text": ""} for gid, _, _ in SPRINT_GATE_SPECS}
    seen_ref_what = False
    why_what_entry = None
    for line in iter_unfenced(text):
        if line is None:
            continue
        m = _parse_sprint_gate(line.strip())
        if not m:
            continue
        gid = SPRINT_GATE_MAP.get((m[0].lower(), m[1].lower()))
        if not gid:
            continue
        val = m[2].strip()
        entry = {"id": gid, "signed": is_gate_signed(val, checked=m[3]), "text": val}
        if gid == "why-what":
            why_what_entry = entry
        else:
            if gid == "refinement-what":
                seen_ref_what = True
            by_id[gid] = entry
    slot0 = by_id["refinement-what"] if (seen_ref_what or why_what_entry is None) else why_what_entry
    return [slot0] + [by_id[gid] for gid, _, _ in SPRINT_GATE_SPECS[1:]]


def ideo_gates(text: str) -> list[dict]:
    by_mode: dict[str, dict] = {}
    for line in iter_unfenced(text):
        if line is None:
            continue
        m = _parse_ideo_gate(line.strip())
        if not m:
            continue
        mode = IDEO_MODE_MAP.get(m[0].lower())
        if not mode:
            continue
        raw_next = m[1].strip()
        val = m[2].strip()
        if PLACEHOLDER_VAL_RE.fullmatch(raw_next):
            by_mode[mode] = {"mode": mode, "signed": False, "next": "", "text": val}
        else:
            by_mode[mode] = {"mode": mode, "signed": is_gate_signed(val, checked=m[3]), "next": raw_next, "text": val}
    return [by_mode[mode] for mode in IDEO_MODES if mode in by_mode]


def extract_product_name(statement: str) -> str:
    s = (statement or "").strip()
    if not s:
        return ""
    return PRODUCT_NAME_SPLIT_RE.split(s, maxsplit=1)[0].strip()


def expected_item_group(ident: str, status: str, in_sprint_ids: set[str]) -> str:
    if ident in in_sprint_ids:
        return "sprint"
    if LATER_STATUS_RE.search(status or ""):
        return "later"
    return "next"


def parse_product_items(text: str) -> tuple[list[tuple[str, str, str, str]], list[str]]:
    errors: list[str] = []
    unfenced = list(iter_unfenced(text))
    found_leg32 = False
    found_leg31 = False
    for line in unfenced:
        if line is None:
            continue
        if not found_leg32 and re.match(r"^#{2,4}\s*3\.2\b", line):
            errors.append(
                "product log still contains legacy section 3.2; delete section 3.2 from ProductBacklog.md "
                "(Sprint history lives in git commit history and retained sprint-* tags, and lasting specs in docs/)"
            )
            found_leg32 = True
        if not found_leg31 and re.match(r"^#{2,4}\s*3\.1\b", line):
            errors.append(
                "product log still contains legacy section 3.1; remove the orphan 3.1 subheading and promote "
                "each card heading up one level (see ideo-scrum's product-backlog-template.md)"
            )
            found_leg31 = True
    if found_leg31:
        return [], errors

    start_idx = None
    sec_lvl = 2
    for i, line in enumerate(unfenced):
        if line is None:
            continue
        hm = CHAPTER3_HEADING_RE.match(line)
        if hm:
            start_idx = i + 1
            sec_lvl = len(hm.group(1))
            break
    if start_idx is None:
        return [], errors

    sec_lines: list[str] = []
    stop_re = re.compile(r"^#{1,%d}\s+" % sec_lvl)
    for line in unfenced[start_idx:]:
        if line is not None and stop_re.match(line):
            break
        sec_lines.append("" if line is None else line)

    item_lvl = sec_lvl + 1
    expected_prefix = "#" * item_lvl

    tbl_cur: list[str] = []
    tables_top: list[tuple[list[str], bool]] = []
    seen_item_heading = False
    for line in sec_lines:
        hm = re.match(r"^(#{1,6})\s+", line)
        if hm and len(hm.group(1)) == item_lvl:
            if tbl_cur:
                tables_top.append((tbl_cur, seen_item_heading))
                tbl_cur = []
            seen_item_heading = True
            continue
        if line.startswith("|"):
            tbl_cur.append(line)
        elif tbl_cur:
            tables_top.append((tbl_cur, seen_item_heading))
            tbl_cur = []
    if tbl_cur:
        tables_top.append((tbl_cur, seen_item_heading))

    for tbl_lines, after_item in tables_top:
        rows = parse_table_rows(tbl_lines)
        if not is_valid_table(rows):
            continue
        hdr = [c.strip().lower() for c in rows[0]]
        is_legacy_pbi_tbl = (not after_item) or (
            len(hdr) >= 4
            and any(c in ("#", "编号", "number", "id") for c in hdr)
            and any(c in ("title", "标题") for c in hdr)
        )
        if is_legacy_pbi_tbl:
            errors.append(
                "product log chapter 3 uses the legacy table format; migrate each PBI row to a "
                "%s <ID>: <Title> block with Status/Size/Place/User story/Refinement bullets "
                "(see ideo-scrum's product-backlog-template.md)" % expected_prefix
            )
            return [], errors

    items: list[tuple[str, str, str, str]] = []
    cur: dict | None = None
    in_placeholder = False
    in_unpromoted = False
    in_refinement = False
    in_refinement_subnote = False
    reported_orphan = False
    seen_ids: set[str] = set()

    def flush_cur() -> None:
        nonlocal cur
        if cur is None:
            return
        fields = cur["fields"]
        status_val = fields.get("status")
        if not status_val or PLACEHOLDER_VAL_RE.fullmatch(status_val):
            errors.append("product log chapter 3 item %s: missing required field 'Status' (or '状态')" % cur["id"])
            status_val = status_val or ""
        size_val = fields.get("size", "")
        if PLACEHOLDER_VAL_RE.fullmatch(size_val):
            size_val = ""
        if cur["id"] in seen_ids:
            errors.append("product log chapter 3 has duplicate item id %r" % cur["id"])
        seen_ids.add(cur["id"])
        items.append((cur["id"], cur["title"], status_val, size_val))
        cur = None

    for idx, line in enumerate(sec_lines):
        hm = re.match(r"^(#{1,6})[ \t]+(.+?)\s*$", line)
        if hm and len(hm.group(1)) == item_lvl:
            flush_cur()
            in_placeholder = False
            in_unpromoted = False
            in_refinement = False
            in_refinement_subnote = False
            htext = re.sub(r"[ \t]+#+[ \t]*$", "", hm.group(2).strip())
            if PBI_PLACEHOLDER_HEADING_RE.fullmatch(htext):
                in_placeholder = True
                continue
            if LEGACY_SUBSEC_HEADING_RE.match(htext):
                errors.append(
                    "product log chapter 3 still contains legacy subsection heading %r; remove it and place "
                    "'%s <ID>: <Title>' cards directly under chapter 3 "
                    "(see ideo-scrum's product-backlog-template.md)" % (htext, expected_prefix)
                )
                continue
            pm = PBI_HEADING_RE.match(htext)
            if not pm:
                errors.append(
                    "product log chapter 3 has malformed item heading %r; expected '%s <ID>: <Title>'"
                    % (htext, expected_prefix)
                )
                continue
            pid = (pm.group(1) or pm.group(2)).strip()
            cur = {"id": pid, "title": pm.group(3).strip(), "fields": {}}
            continue
        if hm and len(hm.group(1)) > item_lvl:
            htext = re.sub(r"[ \t]+#+[ \t]*$", "", hm.group(2).strip())
            has_card_fields = False
            bold_field_count = 0
            has_bold_status = False
            for nxt in sec_lines[idx + 1:]:
                if re.match(r"^(#{1,6})[ \t]+", nxt):
                    break
                if match_pbi_field(nxt):
                    has_card_fields = True
                for b_idx in (0, 1):
                    bm = PBI_FIELD_RES[b_idx].match(nxt)
                    if bm:
                        bold_field_count += 1
                        bk = re.sub(r"\s+", " ", bm.group(1).strip()).lower()
                        if PBI_FIELD_CANON.get(bk, bk) == "status":
                            has_bold_status = True
                        break
            if in_refinement and cur is not None:
                is_pbi_id_h = bool(
                    re.match(r"^(?:`?PBI-\d+`?)(?:[ \t]*[:：][ \t]*|[ \t]+(?:——|[—–-])[ \t]+)", htext, re.I)
                )
                is_unpromoted = is_pbi_id_h or has_bold_status or bold_field_count >= 2
            else:
                is_unpromoted = bool(UNPROMOTED_PBI_RE.match(htext)) or has_card_fields
            if is_unpromoted:
                flush_cur()
                in_unpromoted = True
                in_refinement = False
                errors.append(
                    "product log chapter 3 has unpromoted item heading %r at level %d; promote PBI cards to "
                    "'%s <ID>: <Title>' directly under chapter 3 "
                    "(see ideo-scrum's product-backlog-template.md)"
                    % (htext, len(hm.group(1)), expected_prefix)
                )
                continue
            if in_refinement and cur is not None:
                in_refinement_subnote = True
                continue
        if in_placeholder or in_unpromoted or in_refinement_subnote:
            continue
        fm = match_pbi_field(line)
        if fm:
            if cur is None:
                if not reported_orphan:
                    errors.append(
                        "product log chapter 3 has orphan field %r outside any item heading; "
                        "add '%s <ID>: <Title>' above its fields" % (fm[0].strip(), expected_prefix)
                    )
                    reported_orphan = True
                continue
            raw_key = re.sub(r"\s+", " ", fm[0].strip()).lower()
            canon = PBI_FIELD_CANON.get(raw_key, raw_key)
            val = fm[1].strip()
            in_refinement = (canon == "refinement")
            if canon in cur["fields"]:
                errors.append("product log chapter 3 item %s: duplicate field %r" % (cur["id"], fm[0].strip()))
            else:
                cur["fields"][canon] = val
    flush_cur()
    return items, errors


def _consume_pbi_tokens(
    raw_text: str,
    ident: str,
    items: list[str],
    warns: list[str],
    seen: set[str],
    warned_new: set[str],
    strip_parens: bool = False,
) -> None:
    cleaned = re.sub(r"<br\s*/?>", " ", raw_text, flags=re.I)
    cleaned = re.sub(r"<[^>\n]*>", " ", cleaned)
    if strip_parens:
        cleaned = re.sub(r"\([^()\n]*\)|（[^（）\n]*）", " ", cleaned)
    split_re = r"(?:[,，、/／;；+&]|(?:\band\b)|与|和|及)+|\s+" if strip_parens else r"[,，、/／;；]+|\s+"
    for part in re.split(split_re, cleaned, flags=re.I):
        tok = part.strip().strip("*").strip("`").strip("*").strip("。.!！?？").strip("*")
        if not tok or PURE_DASH_RE.fullmatch(tok):
            continue
        if UNREGISTERED_NEW_RE.fullmatch(tok):
            up = tok.upper()
            if up not in warned_new:
                warned_new.add(up)
                prefix = ("sprint %s: " % ident) if ident else ""
                warns.append(
                    "%schapter 2 PBI selection holds unregistered placeholder %r; "
                    "register a PBI in ProductBacklog.md chapter 3" % (prefix, tok)
                )
            continue
        if tok not in seen:
            seen.add(tok)
            items.append(tok)


def _extract_selected_from_section(section_lines: list[str], ident: str) -> tuple[list[str], list[str], bool]:
    tables: list[list[str]] = []
    cur: list[str] = []
    for line in section_lines:
        if line.startswith("|"):
            cur.append(line)
        elif cur:
            tables.append(cur)
            cur = []
    if cur:
        tables.append(cur)

    for tbl in tables:
        rows = parse_table_rows(tbl)
        if not is_valid_table(rows) or len(rows[0]) < 2:
            continue
        header = rows[0]
        pbi_idx = next((idx for idx, c in enumerate(header) if PBI_COL_RE.fullmatch(c.strip())), None)
        if pbi_idx is None:
            continue
        items: list[str] = []
        warns: list[str] = []
        seen: set[str] = set()
        warned_new: set[str] = set()
        for r in rows[2:]:
            if len(r) <= pbi_idx:
                continue
            raw = r[pbi_idx].strip()
            if not raw:
                continue
            _consume_pbi_tokens(raw, ident, items, warns, seen, warned_new, strip_parens=False)
        return items, warns, True

    items = []
    warns = []
    seen = set()
    warned_new = set()
    matched_line = False
    for line in section_lines:
        if not line or line.startswith("|"):
            continue
        m = SELECTED_PBIS_LINE_RE.match(line.strip())
        if m:
            matched_line = True
            _consume_pbi_tokens(m.group(1).strip(), ident, items, warns, seen, warned_new, strip_parens=True)
    if matched_line:
        return items, warns, True
    return [], [], False


def _slice_section_lines(unfenced: list[str | None], start_idx: int, stop_re: re.Pattern[str]) -> list[str]:
    section_lines: list[str] = []
    for line in unfenced[start_idx:]:
        if line is not None and stop_re.match(line):
            break
        section_lines.append("" if line is None else line)
    return section_lines


def sprint_selected_items(text: str, ident: str = "") -> tuple[list[str], list[str]]:
    unfenced = list(iter_unfenced(text))
    h2_stop = re.compile(r"^#{1,2}\s+")
    legacy_h3_stop = re.compile(r"^#{1,2}\s+(?!2(?:\b|\.))|^###\s+(?![2]\.)")

    candidates: list[list[str]] = []
    seen_starts: set[int] = set()
    for i, line in enumerate(unfenced):
        if line is not None and REFINEMENT_SECTION_RE.match(line):
            seen_starts.add(i)
            candidates.append(_slice_section_lines(unfenced, i + 1, h2_stop))
    for i, line in enumerate(unfenced):
        if line is not None and i not in seen_starts and WHAT_OR_CH2_SECTION_RE.match(line):
            seen_starts.add(i)
            candidates.append(_slice_section_lines(unfenced, i + 1, h2_stop))
    if not seen_starts:
        for i, line in enumerate(unfenced):
            if line is not None and re.match(r"^###\s*2\.[12]\b", line):
                candidates.append(_slice_section_lines(unfenced, i + 1, legacy_h3_stop))
                break

    first_empty_hit: tuple[list[str], list[str]] | None = None
    for sec_lines in candidates:
        items, warns, matched = _extract_selected_from_section(sec_lines, ident)
        if items:
            return items, warns
        if matched and first_empty_hit is None:
            first_empty_hit = (items, warns)
    return first_empty_hit if first_empty_hit is not None else ([], [])


def _unescape_gfm_table_cell(cell: str) -> str:
    out: list[str] = []
    last = 0
    for m in INLINE_CODE_SPAN_RE.finditer(cell):
        if m.start() > last:
            out.append(re.sub(r"\\([|\\])", r"\1", cell[last:m.start()]))
        out.append(m.group(0).replace(r"\|", "|"))
        last = m.end()
    if last < len(cell):
        out.append(re.sub(r"\\([|\\])", r"\1", cell[last:]))
    return "".join(out).strip()


def split_gfm_table_row(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if TRAILING_OUTER_PIPE_RE.search(s):
        s = s[:-1]
    cells: list[str] = []
    last = 0
    for m in CELL_PIPE_RE.finditer(s):
        pipe_idx = m.end() - 1
        cells.append(s[last:pipe_idx])
        last = m.end()
    cells.append(s[last:])
    return [_unescape_gfm_table_cell(c) for c in cells]


def _has_single_unescaped_pipe(stripped: str) -> bool:
    outside_code = INLINE_CODE_SPAN_RE.sub("", stripped)
    scrubbed = re.sub(r"(?<!\\)(?:\\\\)*\\\|", "", outside_code)
    return bool(re.search(r"(?<!\|)\|(?!\|)", scrubbed))


def _looks_like_how_table_line(stripped: str, in_table: bool = False, in_list_item: bool = False) -> bool:
    if not stripped:
        return False
    if stripped.startswith("|"):
        return True
    if stripped[0] in (">", "#") or GATE_LEAD_RE.match(stripped):
        return False
    if in_table and re.match(r"^-[ \t]*\|", stripped):
        return _has_single_unescaped_pipe(stripped)
    if in_list_item or LIST_MARKER_RE.match(stripped):
        return False
    return _has_single_unescaped_pipe(stripped)


def extract_how_table_blocks(text: str) -> list[list[tuple[int, str]]]:
    unfenced = list(iter_unfenced(text))
    start_idx = None
    for i, line in enumerate(unfenced):
        if line is not None and HOW_SECTION_RE.match(line):
            start_idx = i + 1
            break
    if start_idx is None:
        return []

    tables: list[list[tuple[int, str]]] = []
    cur: list[tuple[int, str]] = []
    in_list_item = False
    for lineno in range(start_idx, len(unfenced)):
        line = unfenced[lineno]
        if line is None:
            if cur:
                tables.append(cur)
                cur = []
            continue
        if re.match(r"^#{1,2}\s+", line):
            break
        stripped = line.strip()
        if not stripped:
            if cur:
                tables.append(cur)
                cur = []
            in_list_item = False
            continue
        if re.match(r"^#{3,6}\s+", stripped) or stripped.startswith(">") or GATE_LEAD_RE.match(stripped):
            if cur:
                tables.append(cur)
                cur = []
            in_list_item = False
            continue
        if _looks_like_how_table_line(stripped, in_table=bool(cur), in_list_item=in_list_item):
            cur.append((lineno + 1, stripped))
            in_list_item = False
        else:
            if cur:
                tables.append(cur)
                cur = []
            if LIST_MARKER_RE.match(stripped):
                in_list_item = True
    if cur:
        tables.append(cur)
    return tables


def _how_slices_with_lines(
    text: str,
    ident: str = "",
    gate_how_signed: bool = False,
) -> tuple[list[tuple[str, str, bool, int]], list[str], list[str]]:
    prefix = ("sprint %s: " % ident) if ident else ""
    tables = extract_how_table_blocks(text)
    errors: list[str] = []
    warns: list[str] = []
    parsed_slices: list[tuple[str, str, bool, int]] | None = None

    for tbl in tables:
        rows = [(ln, split_gfm_table_row(raw)) for ln, raw in tbl]
        hdr_ln, header = rows[0]

        is_legacy_4col = (
            len(header) >= 4
            and any(WORK_ITEM_COL_RE.fullmatch(c) for c in header)
            and any(DONE_WHEN_COL_RE.fullmatch(c) for c in header)
        )
        has_slice_col = any(SLICE_COL_RE.fullmatch(c) for c in header)
        is_target_3col = (
            len(header) == 3
            and DONE_COL_RE.fullmatch(header[0]) is not None
            and SLICE_COL_RE.fullmatch(header[1]) is not None
            and PLAN_COL_RE.fullmatch(header[2]) is not None
        )

        has_valid_sep = (
            len(rows) >= 2
            and len(rows[1][1]) == len(header)
            and all(SEP_CELL_RE.fullmatch(c) for c in rows[1][1])
        )
        if not has_valid_sep:
            if is_target_3col or has_slice_col or is_legacy_4col:
                errors.append(
                    "%sline %d: malformed or missing separator row under Slice table header %r"
                    % (prefix, hdr_ln, header)
                )
            elif parsed_slices is not None:
                errors.append(
                    "%sline %d: orphaned table rows after Slice table "
                    "(check for an accidental blank line or a row missing its '|' inside the Slice table)"
                    % (prefix, hdr_ln)
                )
            continue

        if is_legacy_4col:
            errors.append(
                "%sline %d: legacy 4-column Work item / Done when table in ## 3. How is retired; "
                "migrate to 3-column '| Done | Slice | Actionable Plan |' with '✓' in column 1"
                % (prefix, hdr_ln)
            )
            continue

        if len(header) == 2 and SLICE_COL_RE.fullmatch(header[0]) and PLAN_COL_RE.fullmatch(header[1]):
            errors.append(
                "%sline %d: legacy 2-column '| " "Slice | Actionable Plan |' table in ## 3. How is retired; "
                "add a leading '| Done |' column ('| Done | Slice | Actionable Plan |') and move '✓' into column 1"
                % (prefix, hdr_ln)
            )
            continue

        if has_slice_col and not is_target_3col:
            errors.append(
                "%sline %d: invalid Slice table schema %r in ## 3. How; "
                "expected strictly 3 columns '| Done | Slice | Actionable Plan |'"
                % (prefix, hdr_ln, header)
            )
            continue

        if not is_target_3col:
            continue

        if parsed_slices is not None:
            errors.append(
                "%sline %d: duplicate '| Done | Slice | Actionable Plan |' table in ## 3. How; "
                "keep all Sprint slices in a single contiguous table"
                % (prefix, hdr_ln)
            )
            continue

        out: list[tuple[str, str, bool, int]] = []
        seq = 0
        for row_ln, cells in rows[2:]:
            if len(cells) > 3:
                errors.append(
                    "%sline %d: Slice table row has %d columns, expected 3 "
                    "(escape literal '|' as '\\|' or move shell/code pipe details to bullets below the table)"
                    % (prefix, row_ln, len(cells))
                )
                continue
            if len(cells) < 3:
                errors.append(
                    "%sline %d: Slice table row has %d column(s), expected 3 "
                    "(row is incomplete or a trailing '\\' before '|' escaped the cell separator — wrap paths in backticks or add a space)"
                    % (prefix, row_ln, len(cells))
                )
                continue
            done_raw, slice_raw, plan_raw = cells[0].strip(), cells[1].strip(), cells[2].strip()
            if not done_raw and not slice_raw and not plan_raw:
                continue
            if (
                not done_raw
                and PLACEHOLDER_VAL_RE.fullmatch(slice_raw)
                and (not plan_raw or PLACEHOLDER_VAL_RE.fullmatch(plan_raw))
            ):
                continue
            if not slice_raw or PURE_DASH_RE.fullmatch(slice_raw):
                errors.append("%sline %d: Slice title (column 2) must not be empty" % (prefix, row_ln))
                continue
            if COL2_LEGACY_TICK_RE.match(slice_raw):
                errors.append(
                    "%sline %d: completion mark found in Slice title %r; "
                    "put '✓' in column 1 (Done) and keep column 2 for the clean Slice title only"
                    % (prefix, row_ln, slice_raw[:40])
                )
                continue

            if done_raw == "✓":
                done_bool = True
            elif done_raw in ("", "-", "—"):
                done_bool = False
            else:
                errors.append(
                    "%sline %d: invalid Done cell %r; "
                    "use '✓' for completed or leave column 1 blank for pending"
                    % (prefix, row_ln, done_raw)
                )
                continue

            seq += 1
            out.append((str(seq), slice_raw, done_bool, row_ln))
        parsed_slices = out

    out_slices = parsed_slices if parsed_slices is not None else []
    if gate_how_signed and not out_slices and not errors:
        warns.append("%sGate (How -> Increment) is signed but ## 3. How contains 0 extracted slices" % prefix)
    return out_slices, errors, warns


def attribute_slices_to_pbis(
    blocks: list,
    selected_pbis: list[str],
    known_pbi_ids: set[str] | None = None,
    ident: str = "",
) -> tuple[dict[str, dict[str, int]], list[str], list[str]]:
    prefix = ("sprint %s: " % ident) if ident else ""
    per = {pid: {"t": 0, "d": 0} for pid in selected_pbis}
    errors: list[str] = []
    warnings: list[str] = []
    selected_set = set(selected_pbis)
    authoritative_known = set(known_pbi_ids) if known_pbi_ids is not None else None
    id_universe = authoritative_known if authoritative_known is not None else selected_set

    if authoritative_known is not None:
        unknown_selected = [pid for pid in selected_pbis if pid not in authoritative_known]
        if unknown_selected:
            errors.append(
                "%sselected PBI(s) %r in ## 2. What do not exist in ProductBacklog.md ## 3 known PBIs %r"
                % (prefix, unknown_selected, sorted(authoritative_known))
            )

    prefixes: set[str] = set()
    has_numeric_ids = False
    for pid in (id_universe | selected_set):
        m = re.match(r"^([A-Za-z][A-Za-z0-9]*-)\d+$", pid)
        if m:
            prefixes.add(m.group(1))
        elif re.fullmatch(r"\d+", pid):
            has_numeric_ids = True
    if not prefixes and not has_numeric_ids:
        prefixes.add("PBI-")

    range_shorthand_re = None
    comma_tag_shorthand_re = None
    if prefixes:
        pfx_union = "|".join(re.escape(p) for p in sorted(prefixes, key=len, reverse=True))
        range_shorthand_re = re.compile(
            r"(?<![A-Za-z0-9_-])(?:" + pfx_union + r")\d+(?:"
            r"[ \t]*(?:\.\.+|~|[—–-])[ \t]*(?:" + pfx_union + r")\d+(?![A-Za-z0-9_-])"
            r"|"
            r"(?:[ \t]*(?:\.\.+|~|/)[ \t]*|[—–-])\d+(?![A-Za-z0-9_%-])"
            r")",
            re.I,
        )
        comma_tag_shorthand_re = re.compile(
            r"(?<![A-Za-z0-9_-])(?:" + pfx_union + r")\d+[ \t]*[,，、;；][ \t]*\d+(?![0-9])"
            r"(?=[ \t]*(?:[,，、;；)\]]|[ \t]+\d+(?![0-9])(?=[ \t]*[,，、;；)\]])))",
            re.I,
        )
    numeric_range_re = (
        re.compile(r"(?<![A-Za-z0-9_])\(\s*\d+[ \t]*(?:\.\.+|~|[—–-])[ \t]*\d+\s*\)")
        if has_numeric_ids
        else None
    )

    cand_parts: list[str] = []
    if prefixes:
        pfx_union = "|".join(re.escape(p) for p in sorted(prefixes, key=len, reverse=True))
        cand_parts.append(r"(?:" + pfx_union + r")\d+")
    for kid in sorted(id_universe, key=len, reverse=True):
        if not re.fullmatch(r"\d+", kid):
            cand_parts.append(re.escape(kid))
    token_re = (
        re.compile(r"(?<![A-Za-z0-9_-])(" + "|".join(cand_parts) + r")(?![A-Za-z0-9_-])", re.I)
        if cand_parts
        else None
    )
    canon_map = {k.upper(): k for k in id_universe}

    for b in blocks:
        if isinstance(b, dict):
            n_str, title, done_bool, row_ln = b["n"], b["title"], b["done"], b.get("line")
        elif len(b) >= 4:
            n_str, title, done_bool, row_ln = b[0], b[1], b[2], b[3]
        else:
            n_str, title, done_bool, row_ln = b[0], b[1], b[2], None
        slice_loc = ("line %d: slice #%s" % (row_ln, n_str)) if row_ln is not None else ("slice #%s" % n_str)

        bad_shorthand = None
        if range_shorthand_re:
            sm = range_shorthand_re.search(title)
            if sm and sm.group(0).upper() not in canon_map:
                bad_shorthand = sm.group(0)
        if bad_shorthand is None and comma_tag_shorthand_re:
            for grp_m in re.finditer(r"\([^()\n]*\)|\[[^\[\]\n]*\]", title):
                cm = comma_tag_shorthand_re.search(grp_m.group(0))
                if cm and cm.group(0).upper() not in canon_map:
                    bad_shorthand = cm.group(0)
                    break
        if bad_shorthand is None and numeric_range_re:
            nm_rng = numeric_range_re.search(title)
            if nm_rng:
                bad_shorthand = nm_rng.group(0)
        if bad_shorthand is not None:
            errors.append(
                "%s%s (%r) uses PBI shorthand %r; "
                "write out each full PBI ID explicitly (e.g. '(PBI-10, PBI-11)')"
                % (prefix, slice_loc, title, bad_shorthand)
            )
            continue

        mentioned: list[str] = []
        if token_re:
            for m in token_re.finditer(title):
                raw_tok = m.group(1)
                tok = canon_map.get(raw_tok.upper(), raw_tok)
                if tok not in mentioned:
                    mentioned.append(tok)
        if has_numeric_ids:
            for grp in NUMERIC_PAREN_PBI_RE.findall(title):
                for nm in re.finditer(r"\d+", grp):
                    tok = nm.group(0)
                    if tok not in mentioned:
                        mentioned.append(tok)

        bad_unknown = [tok for tok in mentioned if authoritative_known is not None and tok not in authoritative_known]
        if bad_unknown:
            errors.append(
                "%s%s (%r) cites unknown PBI(s) %r (absent from ProductBacklog.md ## 3; not in Sprint selected PBIs %r)"
                % (prefix, slice_loc, title, bad_unknown, selected_pbis)
            )
            continue

        unknown = [tok for tok in mentioned if tok not in selected_set]
        if unknown:
            errors.append(
                "%s%s (%r) cites PBI(s) %r not in Sprint selected PBIs %r"
                % (prefix, slice_loc, title, unknown, selected_pbis)
            )
            continue

        if not mentioned:
            if len(selected_pbis) == 1:
                only = selected_pbis[0]
                if authoritative_known is None or only in authoritative_known:
                    per[only]["t"] += 1
                    if done_bool:
                        per[only]["d"] += 1
            elif len(selected_pbis) > 1:
                errors.append(
                    "%s%s (%r) omits '(PBI-xxx)' attribution on a multi-PBI Sprint %r"
                    % (prefix, slice_loc, title, selected_pbis)
                )
            else:
                errors.append(
                    "%s%s (%r) cannot be attributed because Sprint selected PBIs set is empty"
                    % (prefix, slice_loc, title)
                )
        else:
            for pid in mentioned:
                per[pid]["t"] += 1
                if done_bool:
                    per[pid]["d"] += 1

    if blocks and len(selected_pbis) > 1 and not errors:
        uncovered = [pid for pid in selected_pbis if per[pid]["t"] == 0]
        if uncovered:
            warnings.append("%sselected PBI(s) %r have 0 attributed slices in ## 3. How" % (prefix, uncovered))

    return per, errors, warnings


def map_labels(text: str, heading_re: str | re.Pattern[str] = ARCHITECTURE_HEADING_RE) -> list[str]:
    lines = text.split("\n")
    fch, flen = "", 0
    in_section = False
    in_mermaid = False
    block: list[str] = []
    for line in lines:
        if flen > 0:
            if _fence_close(line, fch, flen):
                fch, flen = "", 0
                if in_mermaid:
                    return [m for m in re.findall(r'(?<=[\[\(\{])"([^"]*)"', "\n".join(block))]
            elif in_mermaid:
                block.append(line)
            continue
        ch, ln, info = _fence_open(line)
        if ln > 0:
            fch, flen = ch, ln
            if in_section and re.match(r"^[ \t]*mermaid(?:$|[ \t])", info, re.I):
                in_mermaid = True
            continue
        if not in_section:
            if re.match(heading_re, line):
                in_section = True
        elif line.startswith("#"):
            break
    return [m for m in re.findall(r'(?<=[\[\(\{])"([^"]*)"', "\n".join(block))] if in_mermaid else []


def squash_label(s: str) -> str:
    s = re.sub(r"<br\s*/?>", " ", s)
    s = re.sub(r"[①②③④⑤⑥⑦⑧⑨⑩]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def extract_backbone_map(text: str) -> list[dict]:
    """Deterministically extract 2..10 concise map stops from Architecture (`### Architecture` / `2.2`) Mermaid labels (or `[]` if fewer than 2)."""
    raw_labels = map_labels(text, ARCHITECTURE_HEADING_RE)
    if not raw_labels:
        return []
    flat_labels = [squash_label(x) for x in raw_labels]

    def clean_stop(raw: str) -> tuple[str, bool]:
        is_numbered = bool(re.search(r"[①②③④⑤⑥⑦⑧⑨⑩]|^\s*\d+[.)、]", raw))
        sq = squash_label(raw)
        if not sq:
            return "", False
        cand = re.split(r"[（()）]", sq, maxsplit=1)[0].strip()
        m_num = re.match(r"^\d+[.)、]\s*(.+)$", cand)
        if m_num and m_num.group(1).strip():
            cand = m_num.group(1).strip()
        if len(cand) > 30:
            for sep in ("——", " — ", "：", ": ", " · ", "｜", "|"):
                if sep in cand:
                    head = cand.split(sep, 1)[0].strip()
                    if 2 <= len(head) <= 30:
                        cand = head
                        break
        if len(cand) > 30:
            cand = cand[:30].strip()
        if (
            not cand
            or len(cand) > 30
            or re.search(r"[①②③④⑤⑥⑦⑧⑨⑩（()）]", cand)
            or not any(cand in f for f in flat_labels)
        ):
            return "", False
        return cand, is_numbered

    numbered_stops: list[str] = []
    all_stops: list[str] = []
    seen: set[str] = set()
    for lbl in raw_labels:
        c, is_num = clean_stop(lbl)
        if not c or c in seen:
            continue
        seen.add(c)
        all_stops.append(c)
        if is_num:
            numbered_stops.append(c)

    chosen = numbered_stops if 2 <= len(numbered_stops) <= 10 else all_stops
    if len(chosen) < 2:
        return []
    if len(chosen) > 10:
        chosen = chosen[:8]
    return [{"text": s} for s in chosen]


# ---------------------------------------------------------------- WatcherSnapshotState

def _has_closed_1row_table_under(
    unfenced_lines: list[str],
    heading_re: str | re.Pattern[str],
    *,
    allow_nested_same: bool = False,
) -> tuple[bool, bool]:
    """Return `(found_heading, has_closed_table)` for a 1-row `Commitment` table under `heading_re`."""
    in_sec = False
    in_lvl = 0
    seen_pipe = False
    prev_row_cols = 0
    for ln in unfenced_lines:
        s = ln.strip()
        if not in_sec:
            if _PB_PAST_CH1_RE.match(s):
                break
            if re.match(heading_re, s):
                hm = re.match(r"^(#{1,6})\s+", s)
                in_sec = True
                in_lvl = len(hm.group(1)) if hm else 2
                seen_pipe = False
                prev_row_cols = 0
            continue
        if s.startswith("#"):
            hm = re.match(r"^(#{1,6})\s+", s)
            nxt_lvl = len(hm.group(1)) if hm else 1
            if allow_nested_same and in_lvl == 2 and nxt_lvl == 3 and not seen_pipe:
                if re.match(heading_re, s):
                    in_lvl = 3
                    prev_row_cols = 0
                    continue
                in_sec = False
                in_lvl = 0
                seen_pipe = False
                prev_row_cols = 0
                continue
            break
        if not s:
            prev_row_cols = 0
            continue
        if s.startswith("|") and TRAILING_OUTER_PIPE_RE.search(s):
            seen_pipe = True
            cells = split_gfm_table_row(s)
            if prev_row_cols >= 2 and len(cells) >= 2 and all(SEP_CELL_RE.match(c) for c in cells):
                return True, True
            prev_row_cols = len(cells) if len(cells) >= 2 else 0
        else:
            if s.startswith("|"):
                seen_pipe = True
            prev_row_cols = 0
    return in_sec, False


_EXPLICIT_EMPTY_CH3_RE = re.compile(
    r"^(?:[-*>]\s*)?[*_(~`]*(?:none|no\s+items|empty|无|暂无|已清空)\b",
    re.I,
)


class WatcherSnapshotState:
    """Protects live log snapshots against `0 B` truncations, unclosed `## 3. How` writes, and mid-save glitches."""

    def __init__(self, kind: str = "sprint") -> None:
        self.kind = kind
        self.last_good: dict | None = None
        self.stale: bool = False
        self.stale_reason: str = ""

    def ingest_raw(
        self,
        raw_bytes: bytes | None,
        parse_fn,
        read_error: str | None = None,
    ) -> dict:
        if read_error:
            return self._hold_or_empty("transient file read lock (%s)" % read_error, empty_errors=[])
        if raw_bytes is None or not raw_bytes.strip():
            return self._hold_or_empty("transient empty file during non-atomic save", empty_errors=[])
        try:
            text = norm_nl(raw_bytes.decode("utf-8"))
        except UnicodeDecodeError:
            return self._hold_or_empty("transient incomplete UTF-8 byte sequence during save", empty_errors=[])

        unfenced_lines = [ln for ln in iter_unfenced(text) if ln is not None]
        pb_ch3_body: list[str] = []

        if self.kind == "sprint":
            how_idx = next((i for i, ln in enumerate(unfenced_lines) if HOW_SECTION_RE.match(ln.strip())), None)
            has_how = how_idx is not None
            has_close_after_how = (
                any(_is_how_close_anchor(ln) for ln in unfenced_lines[how_idx + 1 :])
                if how_idx is not None
                else False
            )
            any_unfenced_close = any(_is_how_close_anchor(ln) for ln in unfenced_lines)
            if has_how and not has_close_after_how:
                return self._hold_or_empty(
                    "transient partial write (closing Gate (How -> Increment) / ## Increment anchor missing)",
                    empty_errors=[],
                )
            if self.last_good is not None and self.last_good.get("blocks") and not has_how and not any_unfenced_close:
                return self._hold_or_empty(
                    "transient partial write (stream truncated before ## How)",
                    empty_errors=[],
                )
            if self.last_good is not None:
                nonempty_sp = [ln.strip() for ln in unfenced_lines if ln.strip()]
                if nonempty_sp:
                    last_sp_ln = nonempty_sp[-1]
                    sm_tail = _parse_sprint_gate(last_sp_ln)
                    if sm_tail is not None:
                        if _is_incomplete_gate_value(last_sp_ln, sm_tail[2], sm_tail[3]):
                            return self._hold_or_empty(
                                "transient partial write (incomplete trailing Gate value in SprintBacklog.md)",
                                empty_errors=[],
                            )
                    elif _GATE_TRUNCATED_LEAD_RE.match(last_sp_ln):
                        return self._hold_or_empty(
                            "transient partial write (incomplete trailing Gate line in SprintBacklog.md)",
                            empty_errors=[],
                        )
        elif self.kind == "product":
            has_legacy_31_32 = any(re.match(r"^#{2,4}\s*3\.[12]\b", ln) for ln in unfenced_lines)
            if not has_legacy_31_32:
                h11_found, h11_closed = _has_closed_1row_table_under(
                    unfenced_lines, PB_PRODUCT_HEADING_RE, allow_nested_same=True
                )
                h12_found, h12_closed = _has_closed_1row_table_under(unfenced_lines, PB_GOAL_HEADING_RE)
                if (h11_found and not h11_closed) or (h12_found and not h12_closed):
                    return self._hold_or_empty(
                        "transient partial write (unclosed Product/Product Goal (1.1/1.2) commitment table in ProductBacklog.md)",
                        empty_errors=[],
                    )
                if self.last_good is not None:
                    if (self.last_good.get("statement") and not h11_closed) or (
                        self.last_good.get("goal") and not h12_closed
                    ):
                        return self._hold_or_empty(
                            "transient partial write (missing Product/Product Goal (1.1/1.2) commitment table in ProductBacklog.md)",
                            empty_errors=[],
                        )
                ch3_idx = next((i for i, ln in enumerate(unfenced_lines) if CHAPTER3_HEADING_RE.match(ln)), None)
                if ch3_idx is None:
                    return self._hold_or_empty(
                        "transient partial write (missing unfenced ## 3. Product Backlog Items heading)",
                        empty_errors=[],
                    )
                ch3_hm = CHAPTER3_HEADING_RE.match(unfenced_lines[ch3_idx])
                ch3_lvl = len(ch3_hm.group(1)) if ch3_hm else 2
                stop_ch3_re = re.compile(r"^#{1,%d}\s+" % ch3_lvl)
                for ln in unfenced_lines[ch3_idx + 1 :]:
                    if stop_ch3_re.match(ln):
                        break
                    if ln.strip():
                        pb_ch3_body.append(ln.strip())
                if self.last_good is not None and self.last_good.get("raw_items"):
                    if not pb_ch3_body:
                        return self._hold_or_empty(
                            "transient partial write (ProductBacklog.md ## 3 truncated immediately after heading)",
                            empty_errors=[],
                        )
                    last_ch3 = pb_ch3_body[-1]
                    item_hdr_prefix = "#" * (ch3_lvl + 1)
                    if re.match(r"^" + re.escape(item_hdr_prefix) + r"(?:$|\s+.*$)", last_ch3):
                        tail_hdr = last_ch3[len(item_hdr_prefix) :].strip()
                        if not PBI_PLACEHOLDER_HEADING_RE.match(tail_hdr):
                            return self._hold_or_empty(
                                "transient partial write (incomplete trailing PBI card heading in ProductBacklog.md ## 3)",
                                empty_errors=[],
                            )
        elif self.kind == "ideo" and self.last_good is not None:
            all_h2_idxs = [i for i, ln in enumerate(unfenced_lines) if re.match(r"^##\s+\S", ln)]
            if not all_h2_idxs:
                return self._hold_or_empty(
                    "transient partial write (header-only IdeoBacklog.md missing unfenced ## mode sections)",
                    empty_errors=[],
                )
            after_last_h2 = [ln.strip() for ln in unfenced_lines[all_h2_idxs[-1] + 1 :] if ln.strip()]
            if not after_last_h2:
                return self._hold_or_empty(
                    "transient partial write (IdeoBacklog.md truncated immediately after ## heading)",
                    empty_errors=[],
                )
            last_ideo_ln = after_last_h2[-1]
            gm_tail = _parse_ideo_gate(last_ideo_ln)
            if gm_tail is not None:
                if _is_incomplete_gate_value(last_ideo_ln, gm_tail[2], gm_tail[3]):
                    return self._hold_or_empty(
                        "transient partial write (incomplete trailing mode Gate value in IdeoBacklog.md)",
                        empty_errors=[],
                    )
            elif _GATE_TRUNCATED_LEAD_RE.match(last_ideo_ln):
                return self._hold_or_empty(
                    "transient partial write (incomplete trailing mode Gate line in IdeoBacklog.md)",
                    empty_errors=[],
                )
            mode_idxs = [i for i in all_h2_idxs if _IDEO_MODE_HEADING_RE.match(unfenced_lines[i])] or all_h2_idxs
            lm_start = mode_idxs[-1]
            lm_end = next((i for i in all_h2_idxs if i > lm_start), len(unfenced_lines))
            last_mode_body = [ln.strip() for ln in unfenced_lines[lm_start + 1 : lm_end] if ln.strip()]
            if not last_mode_body:
                return self._hold_or_empty(
                    "transient partial write (IdeoBacklog.md truncated immediately after ## mode heading)",
                    empty_errors=[],
                )
            if self.last_good.get("_present_gate_count", 0) > 0:
                any_gate_now = any(
                    match_ideo_gate(ln.strip()) for ln in unfenced_lines
                )
                if not any_gate_now:
                    return self._hold_or_empty(
                        "transient partial write (closing mode Gate line missing in IdeoBacklog.md)",
                        empty_errors=[],
                    )
                if self.last_good.get("_last_mode_has_gate") and not any(
                    match_ideo_gate(ln) for ln in last_mode_body
                ):
                    return self._hold_or_empty(
                        "transient partial write (closing mode Gate line missing in final ## mode section of IdeoBacklog.md)",
                        empty_errors=[],
                    )

        parsed, errs = parse_fn(text)
        if errs:
            if self.last_good is not None:
                return self._hold_or_empty(errs[0], empty_errors=[])
            out = copy.deepcopy(parsed)
            out["stale"] = False
            out["staleReason"] = ""
            out["errors"] = list(errs)
            return out

        if self.kind == "product" and self.last_good is not None and self.last_good.get("raw_items") and not parsed.get("raw_items"):
            has_explicit_empty = any(
                _EXPLICIT_EMPTY_CH3_RE.match(ln)
                or (
                    re.match(r"^#{2,4}\s+", ln)
                    and PBI_PLACEHOLDER_HEADING_RE.match(re.sub(r"^#{2,4}\s+", "", ln).strip())
                )
                for ln in pb_ch3_body
            )
            if not has_explicit_empty:
                return self._hold_or_empty(
                    "transient partial write (ProductBacklog.md ## 3 yielded 0 items without placeholder or explicit empty marker)",
                    empty_errors=[],
                )
        if self.kind == "ideo" and self.last_good is not None:
            if self.last_good.get("question") and not parsed.get("question"):
                return self._hold_or_empty(
                    "transient partial write (incomplete IdeoBacklog.md header Question)",
                    empty_errors=[],
                )

        good = copy.deepcopy(parsed)
        good["stale"] = False
        good["staleReason"] = ""
        good["errors"] = []
        self.last_good = good
        self.stale = False
        self.stale_reason = ""
        return copy.deepcopy(good)

    def _hold_or_empty(self, reason: str, empty_errors: list[str]) -> dict:
        self.stale = True
        self.stale_reason = reason
        if self.last_good is not None:
            held = copy.deepcopy(self.last_good)
            held["stale"] = True
            held["staleReason"] = reason
            return held
        return {
            "stale": True,
            "staleReason": reason,
            "errors": list(empty_errors),
            "emptyPlaceholder": True,
        }


# ---------------------------------------------------------------- Live multi-track engine

def _resolve_git_dirs(root: pathlib.Path) -> tuple[pathlib.Path | None, pathlib.Path | None]:
    """Return `(git_dir, common_dir)` if `root/.git` exists, supporting standard repos and linked worktrees."""
    dot_git = root / ".git"
    try:
        st = os.lstat(dot_git)
    except OSError:
        return None, None
    if _is_link_or_junction(dot_git, st):
        return None, None
    if stat.S_ISDIR(st.st_mode):
        return dot_git, dot_git
    if stat.S_ISREG(st.st_mode):
        try:
            first = dot_git.read_text(encoding="utf-8", errors="replace").strip()
        except OSError:
            return None, None
        m = re.match(r"^gitdir:\s*(.+)$", first, re.I)
        if not m:
            return None, None
        gdir = pathlib.Path(m.group(1).strip())
        if not gdir.is_absolute():
            gdir = (root / gdir).resolve()
        cdir = gdir
        commondir_file = gdir / "commondir"
        if commondir_file.is_file():
            try:
                rel_c = commondir_file.read_text(encoding="utf-8", errors="replace").strip()
                if rel_c:
                    cand = pathlib.Path(rel_c)
                    cdir = cand if cand.is_absolute() else (gdir / cand).resolve()
            except OSError:
                pass
        return gdir, cdir
    return None, None


def _git_refs_stat_token(root: pathlib.Path) -> tuple:
    gdir, cdir = _resolve_git_dirs(root)
    if gdir is None or cdir is None:
        return ("no-git",)
    acc: list[tuple] = []
    for p in (gdir / "HEAD", cdir / "packed-refs"):
        try:
            st = os.lstat(p)
            acc.append((str(p), st.st_mtime_ns, st.st_size))
        except OSError:
            acc.append((str(p), None))
    heads_dir = cdir / "refs" / "heads"
    if heads_dir.is_dir():
        for dirpath, dirnames, filenames in os.walk(heads_dir):
            dirnames.sort()
            for fn in sorted(filenames):
                fp = pathlib.Path(dirpath) / fn
                try:
                    st = os.lstat(fp)
                    acc.append((str(fp.relative_to(heads_dir)), st.st_mtime_ns, st.st_size))
                except OSError:
                    continue
    return tuple(acc)


def _query_git_branches(root: pathlib.Path) -> tuple[bool, list[tuple[str, str, int]]]:
    gdir, cdir = _resolve_git_dirs(root)
    if gdir is None or cdir is None:
        return True, []
    ok, raw = git_raw_checked(
        root,
        "for-each-ref",
        "--sort=refname",
        "--format=%(refname)%09%(objectname)%09%(committerdate:unix)%00",
        "refs/heads",
    )
    if not ok:
        return False, []
    if not raw:
        return True, []
    out: list[tuple[str, str, int]] = []
    for rec in raw.split(b"\0"):
        rec = rec.lstrip(b"\r\n")
        if not rec or b"\t" not in rec:
            continue
        parts = rec.split(b"\t")
        if len(parts) < 2:
            continue
        try:
            full_ref = parts[0].decode("utf-8")
            sha = parts[1].decode("ascii").strip()
            stamp_raw = parts[2].decode("ascii").strip() if len(parts) >= 3 else ""
        except UnicodeDecodeError:
            continue
        if not full_ref.startswith("refs/heads/") or not re.fullmatch(r"[0-9a-f]{40}", sha):
            continue
        branch = full_ref[len("refs/heads/"):]
        if not branch:
            continue
        if stamp_raw.isdigit():
            stamp = int(stamp_raw)
        else:
            ok_ct, ct_txt = git_text_checked(root, "log", "-1", "--format=%ct", sha)
            if not ok_ct:
                return False, []
            stamp = int((ct_txt or "0").strip() or 0)
        out.append((branch, sha, stamp))
    return True, out


def _file_stat_digest(path: pathlib.Path) -> tuple:
    try:
        st = os.lstat(path)
    except OSError:
        return (None,)
    if _is_link_or_junction(path, st) or not stat.S_ISREG(st.st_mode):
        return ("nonreg", st.st_mode, st.st_mtime_ns, st.st_size)
    try:
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
    except OSError as e:
        return ("err", st.st_mode, st.st_mtime_ns, st.st_size, type(e).__name__)
    return (st.st_mode, st.st_mtime_ns, st.st_size, digest)


def escape_html_script_json(data: dict, indent: int | None = None) -> str:
    raw = json.dumps(data, ensure_ascii=False, indent=indent)
    return (
        raw.replace("<", "\\u003c")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )


def inject_template(data: dict, template_text: str, indent: int | None = 1) -> str:
    if PLACEHOLDER not in template_text:
        raise ValueError("scrum-board-template.html is missing the board-data placeholder line")
    return norm_nl(template_text).replace(PLACEHOLDER, escape_html_script_json(data, indent=indent), 1)


class BoardMonitorEngine:
    """Thread-safe multi-track board state builder with metadata fast-path and WatcherSnapshotState."""

    def __init__(self, project_root: pathlib.Path, template_path: pathlib.Path = DEFAULT_TEMPLATE) -> None:
        self.project_root = pathlib.Path(project_root).resolve()
        self.template_path = pathlib.Path(template_path).resolve()
        self._lock = threading.Lock()
        self._watchers: dict[tuple[str, str], WatcherSnapshotState] = {}
        self._last_fs_token: tuple | None = None
        self._last_payload: dict | None = None
        self._last_any_stale: bool = False
        self._git_token: tuple | None = None
        self._git_branches_cache: list[tuple[str, str, int]] = []
        self._git_trees_cache: dict[tuple[str, str], list[str]] = {}
        self._git_blob_cache: dict[tuple[str, str], bytes] = {}
        self._prev_tracks_by_key: dict[str, dict] = {}
        self._eligible_tracks: set[str] = set()

    def _get_git_branches(self, git_tok: tuple) -> tuple[bool, list[tuple[str, str, int]]]:
        if git_tok == ("no-git",):
            self._git_token = git_tok
            self._git_branches_cache = []
            self._git_trees_cache = {}
            self._git_blob_cache = {}
            return True, []
        if git_tok != self._git_token:
            ok, branches = _query_git_branches(self.project_root)
            if not ok:
                return False, list(self._git_branches_cache)
            self._git_token = git_tok
            self._git_branches_cache = branches
            self._git_trees_cache = {}
            self._git_blob_cache = {}
        return True, self._git_branches_cache

    def _git_tree_paths(self, sha: str, prefix: str) -> tuple[bool, list[str]]:
        key = (sha, prefix)
        if key in self._git_trees_cache:
            return True, self._git_trees_cache[key]
        ok, raw = git_raw_checked(self.project_root, "ls-tree", "-r", "--name-only", "-z", sha, "--", prefix)
        if not ok:
            return False, []
        entries: list[str] = []
        for item in raw.split(b"\0"):
            if not item:
                continue
            try:
                entries.append(item.decode("utf-8"))
            except UnicodeDecodeError:
                continue
        self._git_trees_cache[key] = entries
        return True, entries

    def _git_blob(self, sha: str, rel_path: str) -> tuple[bytes | None, str | None]:
        key = (sha, rel_path)
        if key in self._git_blob_cache:
            return self._git_blob_cache[key], None
        ok, raw = git_raw_checked(self.project_root, "show", "%s:%s" % (sha, rel_path))
        if not ok:
            return None, "transient git show failure for %s:%s" % (sha[:7], rel_path)
        self._git_blob_cache[key] = raw
        return raw, None

    def _safe_file_token(self, rel_parts: tuple[str, ...], track_root_real: pathlib.Path) -> tuple:
        safe_p, sec_err = inspect_workspace_path(self.project_root, rel_parts, expect_dir=False)
        if sec_err:
            return ("unsafe", sec_err)
        if safe_p is None:
            return (None,)
        if not safe_p.is_relative_to(track_root_real):
            return ("unsafe", "workspace path escapes track root: %s" % "/".join(rel_parts))
        return _file_stat_digest(safe_p)

    def _workspace_fs_token(self, topo: dict, tracks_list: list[str], git_tok: tuple) -> tuple:
        parts: list[tuple] = [
            ("tracks", tuple(tracks_list)),
            ("m_state", topo["manifest"]["state"], topo["manifest"]["invalidCount"], topo["manifest"]["reason"]),
            ("scan", topo["scan_complete"]),
            ("git", git_tok),
        ]
        for trk in tracks_list:
            track_parts = () if trk == "." else tuple(trk.split("/"))
            scrum_parts = (*track_parts, "scrum")
            if track_parts:
                track_dir, track_err = inspect_workspace_path(self.project_root, track_parts, expect_dir=True)
                if track_err:
                    parts.append((trk, "track_unsafe", track_err))
                    continue
                if track_dir is None:
                    parts.append((trk, "dir", None))
                    continue
                track_root_real = track_dir
            else:
                try:
                    rst = os.lstat(self.project_root)
                    if _is_link_or_junction(self.project_root, rst) or not stat.S_ISDIR(rst.st_mode):
                        parts.append((trk, "track_unsafe", "project root is not a real directory"))
                        continue
                    track_root_real = self.project_root.resolve(strict=True)
                except OSError:
                    parts.append((trk, "dir", None))
                    continue
            scrum_dir, scrum_err = inspect_workspace_path(self.project_root, scrum_parts, expect_dir=True)
            if scrum_err:
                parts.append((trk, "dir_unsafe", scrum_err))
                continue
            if scrum_dir is None or not scrum_dir.is_relative_to(track_root_real):
                parts.append((trk, "dir", None))
                continue
            try:
                st_sd = os.lstat(scrum_dir)
                parts.append((trk, "dir", st_sd.st_mtime_ns))
            except OSError:
                parts.append((trk, "dir", None))
                continue
            parts.append((trk, "pb", *self._safe_file_token((*scrum_parts, "ProductBacklog.md"), track_root_real)))
            try:
                entries = sorted(os.listdir(scrum_dir))
            except OSError as e:
                parts.append((trk, "listdir_err", type(e).__name__))
                entries = []
            for ent in entries:
                kind = "sprint" if ent.startswith("sprint-") else ("ideo" if ent.startswith("ideo-") else "")
                if not kind or not is_safe_folder_id(ent, kind + "-"):
                    continue
                ent_parts = (*scrum_parts, ent)
                ent_dir, ent_err = inspect_workspace_path(self.project_root, ent_parts, expect_dir=True)
                if ent_err:
                    parts.append((trk, ent, "unsafe", ent_err))
                    continue
                if ent_dir is None or not ent_dir.is_relative_to(track_root_real):
                    parts.append((trk, ent, None))
                    continue
                try:
                    st_d = os.lstat(ent_dir)
                except OSError:
                    parts.append((trk, ent, None))
                    continue
                parts.append((trk, ent, st_d.st_mode, *self._safe_file_token((*ent_parts, LOG_FILES[kind]), track_root_real)))
                if kind == "sprint":
                    try:
                        nested_entries = sorted(os.listdir(ent_dir))
                    except OSError as e:
                        parts.append((trk, ent, "listdir_err", type(e).__name__))
                        nested_entries = []
                    for nested in nested_entries:
                        if not is_safe_folder_id(nested, "ideo-"):
                            continue
                        nested_id = "%s/%s" % (ent, nested)
                        nested_parts = (*ent_parts, nested)
                        nested_dir, nested_err = inspect_workspace_path(self.project_root, nested_parts, expect_dir=True)
                        if nested_err:
                            parts.append((trk, nested_id, "unsafe", nested_err))
                            continue
                        if nested_dir is None or not nested_dir.is_relative_to(track_root_real):
                            parts.append((trk, nested_id, None))
                            continue
                        try:
                            nested_stat = os.lstat(nested_dir)
                        except OSError:
                            parts.append((trk, nested_id, None))
                            continue
                        parts.append((
                            trk,
                            nested_id,
                            nested_stat.st_mode,
                            *self._safe_file_token((*nested_parts, LOG_FILES["ideo"]), track_root_real),
                        ))
        return tuple(parts)

    def _read_working_bytes(self, rel_parts: tuple[str, ...]) -> tuple[bytes | None, str | None, str | None]:
        """Return `(raw_bytes, security_err, transient_read_err)`."""
        safe_p, sec_err = inspect_workspace_path(self.project_root, rel_parts, expect_dir=False)
        if sec_err:
            return None, sec_err, None
        if safe_p is None:
            return None, None, None
        try:
            return safe_p.read_bytes(), None, None
        except OSError as e:
            return None, None, str(e)

    def _build_track_snapshot(
        self,
        trk: str,
        branches: list[tuple[str, str, int]],
        active_watcher_keys: set[tuple[str, str]],
    ) -> dict:
        scrum_prefix = "scrum" if trk == "." else "%s/scrum" % trk
        scrum_parts = ("scrum",) if trk == "." else (*trk.split("/"), "scrum")
        pb_git_path = "%s/ProductBacklog.md" % scrum_prefix
        pb_parts = (*scrum_parts, "ProductBacklog.md")

        sec_errors: list[str] = []
        fmt_errors: list[str] = []
        track_warnings: list[str] = []
        stale_reasons: list[str] = []

        _, scrum_err = inspect_workspace_path(self.project_root, scrum_parts, expect_dir=True)
        if scrum_err:
            sec_errors.append(scrum_err)

        # 1. ProductBacklog.md
        pb_key = (trk, pb_git_path)
        active_watcher_keys.add(pb_key)
        pb_watcher = self._watchers.setdefault(pb_key, WatcherSnapshotState(kind="product"))

        pb_bytes, pb_sec_err, pb_read_err = (None, None, None)
        pb_source = ""
        if not scrum_err:
            pb_bytes, pb_sec_err, pb_read_err = self._read_working_bytes(pb_parts)
            if pb_sec_err:
                sec_errors.append(pb_sec_err)
            elif pb_bytes is not None or pb_read_err is not None:
                pb_source = "working copy"

        pb_tree_err: str | None = None
        if not pb_source and not pb_sec_err and branches:
            best_pb = None
            pb_failed_branches: list[tuple[int, str]] = []
            for bname, sha, stamp in branches:
                ok_tree, tree_paths = self._git_tree_paths(sha, pb_git_path)
                if not ok_tree:
                    pb_tree_err = "transient git ls-tree failure for %s" % sha[:7]
                    pb_failed_branches.append((stamp, bname))
                    continue
                if pb_git_path in tree_paths:
                    if best_pb is None or stamp > best_pb[0] or (stamp == best_pb[0] and bname < best_pb[1]):
                        best_pb = (stamp, bname, sha)
            if best_pb is not None and any(
                fs > best_pb[0] or (fs == best_pb[0] and fb < best_pb[1]) for fs, fb in pb_failed_branches
            ):
                best_pb = None
            if best_pb is not None:
                pb_source = "branch %s @ %s" % (best_pb[1], best_pb[2][:7])
                pb_bytes, pb_read_err = self._git_blob(best_pb[2], pb_git_path)
            elif pb_tree_err and pb_watcher.last_good is not None:
                pb_source = pb_watcher.last_good.get("_source", "working copy")
                pb_read_err = pb_tree_err
            if pb_tree_err:
                stale_reasons.append("ProductBacklog.md: %s" % pb_tree_err)

        def parse_pb(text: str, _src: str = pb_source) -> tuple[dict, list[str]]:
            c = commitments(text)
            p_items, p_errs = parse_product_items(text)
            stmt = c.get("product", "")
            return {
                "statement": stmt,
                "name": extract_product_name(stmt),
                "goal": c.get("product_goal", ""),
                "raw_items": p_items,
                "map": extract_backbone_map(text),
                "_source": _src,
            }, p_errs

        if pb_source:
            pb_snap = pb_watcher.ingest_raw(pb_bytes, parse_pb, read_error=pb_read_err)
        else:
            pb_snap = {
                "statement": "", "name": trk, "goal": "", "raw_items": [], "map": [],
                "stale": False, "staleReason": "", "errors": [],
            }

        if pb_snap.get("stale"):
            stale_reasons.append("ProductBacklog.md: %s" % pb_snap.get("staleReason", "stale"))
        fmt_errors.extend(pb_snap.get("errors", []))
        raw_pb_items: list[tuple[str, str, str, str]] = pb_snap.get("raw_items", [])
        known_pbi_ids = {it[0] for it in raw_pb_items}
        pb_authoritative = bool(pb_source) and not pb_snap.get("emptyPlaceholder") and not pb_snap.get("errors")

        # 2. Discover active Sprint & IDEO logs for this track (workspace first, then local refs/heads/)
        found: dict[tuple[str, str], dict] = {}
        blocked: set[tuple[str, str]] = set()
        scrum_list_err: str | None = None
        nested_list_errs: dict[str, str] = {}
        scrum_dir, _ = inspect_workspace_path(self.project_root, scrum_parts, expect_dir=True)
        if scrum_dir is not None and not scrum_err:
            try:
                entries = sorted(os.listdir(scrum_dir))
            except OSError as e:
                entries = []
                scrum_list_err = str(e)
            for entry in entries:
                kind = "sprint" if entry.startswith("sprint-") else ("ideo" if entry.startswith("ideo-") else "")
                if not kind or not is_safe_folder_id(entry, kind + "-"):
                    continue
                sub_dir, sub_err = inspect_workspace_path(self.project_root, (*scrum_parts, entry), expect_dir=True)
                if sub_err:
                    blocked.add((kind, entry))
                    sec_errors.append(sub_err)
                    continue
                if sub_dir is None:
                    continue
                log_name = LOG_FILES[kind]
                lf_parts = (*scrum_parts, entry, log_name)
                lf_path, file_err = inspect_workspace_path(self.project_root, lf_parts, expect_dir=False)
                if file_err:
                    blocked.add((kind, entry))
                    sec_errors.append(file_err)
                    continue
                if lf_path is not None:
                    found[(kind, entry)] = {
                        "git_path": "%s/%s/%s" % (scrum_prefix, entry, log_name),
                        "parts": lf_parts,
                        "source": "working copy",
                        "sha": "",
                    }
                if kind == "sprint":
                    try:
                        nested_entries = sorted(os.listdir(sub_dir))
                    except OSError as e:
                        nested_entries = []
                        nested_list_errs[entry] = str(e)
                    for nested in nested_entries:
                        if not is_safe_folder_id(nested, "ideo-"):
                            continue
                        nested_dir, nested_err = inspect_workspace_path(
                            self.project_root, (*scrum_parts, entry, nested), expect_dir=True
                        )
                        if nested_err:
                            blocked.add(("ideo", "%s/%s" % (entry, nested)))
                            sec_errors.append(nested_err)
                            continue
                        if nested_dir is None:
                            continue
                        nested_parts = (*scrum_parts, entry, nested, "IdeoBacklog.md")
                        nested_path, nested_file_err = inspect_workspace_path(
                            self.project_root, nested_parts, expect_dir=False
                        )
                        if nested_file_err:
                            blocked.add(("ideo", "%s/%s" % (entry, nested)))
                            sec_errors.append(nested_file_err)
                            continue
                        if nested_path is not None:
                            nested_id = "%s/%s" % (entry, nested)
                            found[("ideo", nested_id)] = {
                                "git_path": "%s/%s/%s/%s" % (scrum_prefix, entry, nested, LOG_FILES["ideo"]),
                                "parts": nested_parts,
                                "source": "working copy",
                                "sha": "",
                            }

        prev_pat = re.compile(
            r"^%s/(?:(sprint-[^/]+)/SprintBacklog\.md|((?:sprint-[^/]+/)?ideo-[^/]+)/IdeoBacklog\.md)$"
            % re.escape(scrum_prefix)
        )
        # Preserve prior active watchers BEFORE branch fallback if working-copy os.listdir failed,
        # so an older committed branch copy never silently replaces a live working-copy log as current.
        if scrum_list_err or nested_list_errs:
            for (w_trk, w_gpath), prev_w in list(self._watchers.items()):
                if w_trk != trk or prev_w.last_good is None:
                    continue
                pm = prev_pat.match(w_gpath)
                if not pm:
                    continue
                p_kind = "sprint" if pm.group(1) else "ideo"
                p_ident = pm.group(1) or pm.group(2)
                w_err = scrum_list_err
                if not w_err and p_kind == "ideo" and "/" in p_ident:
                    w_err = nested_list_errs.get(p_ident.split("/", 1)[0])
                if not w_err:
                    continue
                if (p_kind, p_ident) not in found and (p_kind, p_ident) not in blocked:
                    found[(p_kind, p_ident)] = {
                        "git_path": w_gpath,
                        "parts": tuple(w_gpath.split("/")),
                        "source": prev_w.last_good.get("_source", "working copy"),
                        "sha": "",
                        "transient_err": "transient directory scan error (%s)" % w_err,
                    }

        branch_tree_err: str | None = None
        if branches:
            pat_map = {
                "sprint": re.compile(r"^%s/(sprint-[^/]+)/SprintBacklog\.md$" % re.escape(scrum_prefix)),
                "ideo": re.compile(
                    r"^%s/((?:sprint-[^/]+/)?ideo-[^/]+)/IdeoBacklog\.md$" % re.escape(scrum_prefix)
                ),
            }
            best_logs: dict[tuple[str, str], tuple[int, str, str, str]] = {}
            failed_branches: list[tuple[int, str]] = []
            for bname, sha, stamp in branches:
                ok_tree, tree_paths = self._git_tree_paths(sha, scrum_prefix)
                if not ok_tree:
                    branch_tree_err = "transient git ls-tree failure for %s" % sha[:7]
                    failed_branches.append((stamp, bname))
                    continue
                for rel_entry in tree_paths:
                    for kind, pat in pat_map.items():
                        m = pat.match(rel_entry)
                        ident = m.group(1) if m else ""
                        safe = is_safe_ideo_id(ident) if kind == "ideo" else is_safe_folder_id(ident, "sprint-")
                        if m and safe:
                            key = (kind, ident)
                            if key in found or key in blocked:
                                continue
                            if scrum_list_err or (
                                kind == "ideo" and "/" in ident and ident.split("/", 1)[0] in nested_list_errs
                            ):
                                continue
                            if (
                                key not in best_logs
                                or stamp > best_logs[key][0]
                                or (stamp == best_logs[key][0] and bname < best_logs[key][1])
                            ):
                                best_logs[key] = (stamp, bname, sha, rel_entry)
            for key, (cand_stamp, bname, sha, rel_entry) in best_logs.items():
                if failed_branches and any(
                    fs > cand_stamp or (fs == cand_stamp and fb < bname) for fs, fb in failed_branches
                ):
                    continue
                found[key] = {
                    "git_path": rel_entry,
                    "parts": tuple(rel_entry.split("/")),
                    "source": "branch %s @ %s" % (bname, sha[:7]),
                    "sha": sha,
                }

        if scrum_list_err:
            stale_reasons.append("scrum/: transient directory scan error (%s)" % scrum_list_err)
        for sp_dir_name, n_err in sorted(nested_list_errs.items()):
            stale_reasons.append("%s: transient nested directory scan error (%s)" % (sp_dir_name, n_err))
        if branch_tree_err:
            stale_reasons.append("git branches: %s" % branch_tree_err)

        # Preserve prior active watchers as stale if git ls-tree hit a transient error
        if branch_tree_err:
            for (w_trk, w_gpath), prev_w in list(self._watchers.items()):
                if w_trk != trk or prev_w.last_good is None:
                    continue
                pm = prev_pat.match(w_gpath)
                if not pm:
                    continue
                p_kind = "sprint" if pm.group(1) else "ideo"
                p_ident = pm.group(1) or pm.group(2)
                if (p_kind, p_ident) not in found and (p_kind, p_ident) not in blocked:
                    found[(p_kind, p_ident)] = {
                        "git_path": w_gpath,
                        "parts": tuple(w_gpath.split("/")),
                        "source": prev_w.last_good.get("_source", "working copy"),
                        "sha": "",
                        "transient_err": "transient directory/git scan error (%s)" % branch_tree_err,
                    }

        # 3. Parse Sprints with WatcherSnapshotState
        sprints_out: list[dict] = []
        for (kind, ident) in sorted(found):
            if kind != "sprint":
                continue
            info = found[(kind, ident)]
            w_key = (trk, info["git_path"])
            active_watcher_keys.add(w_key)
            sp_watcher = self._watchers.setdefault(w_key, WatcherSnapshotState(kind="sprint"))

            if info.get("transient_err"):
                sp_bytes, sp_rerr = None, info["transient_err"]
            elif info["source"] == "working copy":
                sp_bytes, sp_sec, sp_rerr = self._read_working_bytes(info["parts"])
                if sp_sec:
                    sec_errors.append(sp_sec)
                    continue
            else:
                sp_bytes, sp_rerr = self._git_blob(info["sha"], info["git_path"])

            def parse_sp(text: str, _id: str = ident) -> tuple[dict, list[str]]:
                shdr = sprint_header(text)
                sh_warns = ["sprint %s: %s" % (_id, w) for w in shdr["warnings"]]
                sel_items, sp_warns = sprint_selected_items(text, _id)
                gates = sprint_gates(text)
                gate_how_signed = any(g["id"] == "how-increment" and g["signed"] for g in gates)
                raw_blocks, how_errs, how_warns = _how_slices_with_lines(
                    text, _id, gate_how_signed=gate_how_signed
                )
                blocks_objs = [{"n": n, "title": title, "done": done_bool} for (n, title, done_bool, _ln) in raw_blocks]
                attr_errs: list[str] = []
                attr_warns: list[str] = []
                if (raw_blocks or sel_items) and not how_errs:
                    _, attr_errs, attr_warns = attribute_slices_to_pbis(
                        raw_blocks,
                        sel_items,
                        known_pbi_ids if pb_authoritative else None,
                        ident=_id,
                    )
                return {
                    "id": _id,
                    "goal": commitments(text).get("sprint_goal", ""),
                    "now": shdr["now"],
                    "waiting": shdr["waiting"],
                    "gates": gates,
                    "items": sel_items,
                    "blocks": blocks_objs,
                    "warnings": sh_warns + how_warns + attr_warns + sp_warns,
                    "_source": info["source"],
                }, (how_errs + attr_errs)

            sp_snap = sp_watcher.ingest_raw(sp_bytes, parse_sp, read_error=sp_rerr)
            if sp_snap.get("stale"):
                stale_reasons.append("%s: %s" % (ident, sp_snap.get("staleReason", "stale")))
            fmt_errors.extend(sp_snap.get("errors", []))
            track_warnings.extend(sp_snap.get("warnings", []))

            if sp_snap.get("emptyPlaceholder"):
                sprints_out.append({
                    "id": ident,
                    "goal": "",
                    "now": "",
                    "waiting": "",
                    "gates": [{"id": gid, "signed": False, "text": ""} for gid, _, _ in SPRINT_GATE_SPECS],
                    "items": [],
                    "blocks": [],
                    "source": info["source"],
                    "stale": True,
                    "staleReason": sp_snap.get("staleReason", ""),
                })
            else:
                sprints_out.append({
                    "id": ident,
                    "goal": sp_snap.get("goal", ""),
                    "now": sp_snap.get("now", ""),
                    "waiting": sp_snap.get("waiting", ""),
                    "gates": sp_snap.get("gates", []),
                    "items": sp_snap.get("items", []),
                    "blocks": sp_snap.get("blocks", []),
                    "source": sp_snap.get("_source") or info["source"],
                    "stale": bool(sp_snap.get("stale")),
                    "staleReason": sp_snap.get("staleReason", ""),
                })

        open_sprint_ids = {s["id"] for s in sprints_out}

        # 4. Parse IDEO logs with WatcherSnapshotState
        ideos_out: list[dict] = []
        for (kind, ident) in sorted(found):
            if kind != "ideo":
                continue
            info = found[(kind, ident)]
            w_key = (trk, info["git_path"])
            active_watcher_keys.add(w_key)
            id_watcher = self._watchers.setdefault(w_key, WatcherSnapshotState(kind="ideo"))

            if info.get("transient_err"):
                id_bytes, id_rerr = None, info["transient_err"]
            elif info["source"] == "working copy":
                id_bytes, id_sec, id_rerr = self._read_working_bytes(info["parts"])
                if id_sec:
                    sec_errors.append(id_sec)
                    continue
            else:
                id_bytes, id_rerr = self._git_blob(info["sha"], info["git_path"])

            def parse_id(text: str, _id: str = ident) -> tuple[dict, list[str]]:
                hdr = ideo_header(text)
                h_warns = ["ideo %s: %s" % (_id, w) for w in hdr["warnings"]]
                if not hdr["question"]:
                    h_warns.append("ideo %s: header Question is empty or missing" % _id)
                unf_ideo = [ln.strip() for ln in iter_unfenced(text) if ln is not None and ln.strip()]
                gate_modes_seen = []
                for ln in unf_ideo:
                    gm = _parse_ideo_gate(ln)
                    if gm:
                        gate_modes_seen.append(gm[0].lower())
                all_h2_cur = [i for i, ln in enumerate(unf_ideo) if re.match(r"^##\s+\S", ln)]
                mode_idxs_cur = [i for i in all_h2_cur if _IDEO_MODE_HEADING_RE.match(unf_ideo[i])] or all_h2_cur
                if mode_idxs_cur:
                    lm_start = mode_idxs_cur[-1]
                    lm_end = next((i for i in all_h2_cur if i > lm_start), len(unf_ideo))
                    last_mode_has_gate = any(match_ideo_gate(ln) for ln in unf_ideo[lm_start + 1 : lm_end])
                else:
                    last_mode_has_gate = False
                return {
                    "id": _id,
                    "question": hdr["question"],
                    "for": hdr["for"],
                    "now": hdr["now"],
                    "waiting": hdr["waiting"],
                    "gates": ideo_gates(text),
                    "warnings": h_warns,
                    "_has_final_gate": any(m in ("test", "测试") for m in gate_modes_seen),
                    "_present_gate_count": len(gate_modes_seen),
                    "_last_mode_has_gate": last_mode_has_gate,
                    "_source": info["source"],
                }, []

            id_snap = id_watcher.ingest_raw(id_bytes, parse_id, read_error=id_rerr)
            if id_snap.get("stale"):
                stale_reasons.append("%s: %s" % (ident, id_snap.get("staleReason", "stale")))
            for_raw = id_snap.get("for", "")
            target, t_warns = resolve_ideo_target(ident, for_raw, open_sprint_ids)
            track_warnings.extend(id_snap.get("warnings", []))
            track_warnings.extend(t_warns)

            ideos_out.append({
                "id": ident,
                "question": id_snap.get("question", ""),
                "for": for_raw,
                "target": target,
                "now": id_snap.get("now", ""),
                "waiting": id_snap.get("waiting", ""),
                "gates": id_snap.get("gates", []),
                "source": id_snap.get("_source") or info["source"],
                "stale": bool(id_snap.get("stale")),
                "staleReason": id_snap.get("staleReason", ""),
            })

        in_sprint_ids = {pid for s in sprints_out for pid in s.get("items", [])}
        items_out = [
            {
                "id": pid,
                "title": ptitle,
                "status": pstatus,
                "size": psize,
                "group": expected_item_group(pid, pstatus, in_sprint_ids),
            }
            for (pid, ptitle, pstatus, psize) in raw_pb_items
        ]

        stmt = pb_snap.get("statement", "")
        pname = pb_snap.get("name") or extract_product_name(stmt) or trk
        lang = "zh" if re.search(r"[一-龥]", stmt or pb_snap.get("goal", "")) else "en"
        all_errors = sec_errors + fmt_errors

        return {
            "track": trk,
            "label": pname if trk == "." else "%s (%s)" % (pname, trk),
            "lang": lang,
            "product": {
                "name": pname,
                "statement": stmt,
                "goal": pb_snap.get("goal", ""),
                "source": pb_snap.get("_source") or pb_source or "working copy",
                "map": pb_snap.get("map", []),
            },
            "items": items_out,
            "sprints": sprints_out,
            "ideos": ideos_out,
            "stale": bool(stale_reasons),
            "staleReason": "; ".join(stale_reasons),
            "errors": all_errors,
            "warnings": track_warnings,
        }

    def get_live_snapshot(self) -> dict:
        with self._lock:
            topo = discover_tracks(self.project_root)
            git_tok = _git_refs_stat_token(self.project_root)
            git_branches_ok, branches = self._get_git_branches(git_tok)
            tracks_list = list(topo["tracks"])
            branch_pb_check_ok = True
            # Support single-root branch-only ProductBacklog.md when no working-tree tracks exist and manifest is absent
            if not tracks_list and topo["manifest"]["state"] == "absent" and branches:
                _, root_scrum_err = inspect_workspace_path(self.project_root, ("scrum",), expect_dir=True)
                if not root_scrum_err and not _has_nested_git(self.project_root / "scrum"):
                    for _b, sha, _st in branches:
                        ok_t, t_paths = self._git_tree_paths(sha, "scrum/ProductBacklog.md")
                        if not ok_t:
                            branch_pb_check_ok = False
                            continue
                        if "scrum/ProductBacklog.md" in t_paths:
                            tracks_list = ["."]
                            break
                    if not tracks_list and not branch_pb_check_ok and "." in self._prev_tracks_by_key:
                        tracks_list = ["."]

            fs_tok = self._workspace_fs_token(topo, tracks_list, git_tok)
            if (
                self._last_payload is not None
                and not self._last_any_stale
                and git_branches_ok
                and branch_pb_check_ok
                and fs_tok == self._last_fs_token
            ):
                return self._last_payload

            self._eligible_tracks = set(tracks_list)
            active_keys: set[tuple[str, str]] = set()
            built_tracks = [self._build_track_snapshot(t, branches, active_keys) for t in tracks_list]

            # If a previously discovered track temporarily failed directory/git scan while its scrum/ dir still exists,
            # retain its prior snapshot & watchers as stale instead of pruning last_good.
            if (not topo["scan_complete"] or not git_branches_ok) and topo["manifest"]["state"] != "invalid":
                built_set = {bt["track"] for bt in built_tracks}
                for prev_trk, prev_bt in list(self._prev_tracks_by_key.items()):
                    if prev_trk in built_set:
                        continue
                    if topo["manifest"]["state"] == "valid":
                        continue
                    scrum_parts = ("scrum",) if prev_trk == "." else (*prev_trk.split("/"), "scrum")
                    cand_dir = self.project_root.joinpath(*scrum_parts)
                    if not os.path.lexists(cand_dir):
                        continue
                    _, sec_e = inspect_workspace_path(self.project_root, scrum_parts, expect_dir=True)
                    if sec_e:
                        continue
                    held_bt = copy.deepcopy(prev_bt)
                    held_bt["stale"] = True
                    held_bt["staleReason"] = "transient directory or git scan failure"
                    built_tracks.append(held_bt)
                    for (w_trk, w_gp), w_obj in self._watchers.items():
                        if w_trk == prev_trk:
                            w_obj.stale = True
                            w_obj.stale_reason = held_bt["staleReason"]
                            active_keys.add((w_trk, w_gp))

            # Prune watchers for closed/deleted logs
            for stale_key in [k for k in self._watchers if k not in active_keys]:
                del self._watchers[stale_key]

            self._prev_tracks_by_key = {bt["track"]: copy.deepcopy(bt) for bt in built_tracks}

            now_str = datetime.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M")
            for bt in built_tracks:
                bt["generated"] = now_str

            if built_tracks:
                primary = built_tracks[0]
            else:
                reason = (
                    topo["manifest"]["reason"]
                    or "; ".join(topo["warnings"])
                    or "No scrum/ProductBacklog.md found in this repository."
                )
                lang_fb = "zh" if re.search(r"[一-龥]", reason) else "en"
                primary = {
                    "track": ".",
                    "lang": lang_fb,
                    "product": {
                        "name": self.project_root.name or "ScrumBoard",
                        "statement": reason,
                        "goal": "",
                        "source": ".ideo-scrum-tracks" if topo["manifest"]["used"] else "working copy",
                        "map": [],
                    },
                    "items": [],
                    "sprints": [],
                    "ideos": [],
                    "stale": False,
                    "staleReason": "",
                    "errors": [reason] if topo["manifest"]["state"] == "invalid" else [],
                    "warnings": [],
                }

            err_set = set(primary["errors"])
            top_warnings = [w for w in topo["warnings"] if w and w not in err_set]

            fp_basis = {
                "manifest": topo["manifest"],
                "scanComplete": topo["scan_complete"],
                "warnings": top_warnings,
                "tracks": [
                    {k: v for k, v in bt.items() if k != "generated"}
                    for bt in built_tracks
                ],
            }
            fp = hashlib.sha256(
                json.dumps(fp_basis, ensure_ascii=False, sort_keys=True).encode("utf-8")
            ).hexdigest()[:16]

            any_stale = (
                any(bt.get("stale") for bt in built_tracks)
                or not git_branches_ok
                or not branch_pb_check_ok
            )
            payload = {
                "live": True,
                "fingerprint": fp,
                "generated": now_str,
                "defaultTrack": built_tracks[0]["track"] if built_tracks else ".",
                "manifest": topo["manifest"],
                "scanComplete": topo["scan_complete"],
                "warnings": top_warnings,
                "tracks": built_tracks,
                "lang": primary["lang"],
                "product": primary["product"],
                "items": primary["items"],
                "sprints": primary["sprints"],
                "ideos": primary["ideos"],
                "stale": primary["stale"],
                "staleReason": primary["staleReason"],
                "errors": primary["errors"],
            }
            self._last_fs_token = fs_tok
            self._last_payload = payload
            self._last_any_stale = any_stale
            return payload

    def build_static_data(self, track: str = ".") -> dict:
        """Build pure single-track offline `board-data` JSON matching board_check schema."""
        snap = self.get_live_snapshot()
        if snap["manifest"]["state"] == "invalid":
            raise ValueError(
                "cannot export static board: invalid .ideo-scrum-tracks (%s)"
                % (snap["manifest"]["reason"] or "no valid tracks")
            )
        chosen = next((t for t in snap["tracks"] if t["track"] == track), None)
        if chosen is None:
            avail = [t["track"] for t in snap["tracks"]]
            if track == "." and avail:
                raise ValueError(
                    "root track '.' is not an eligible Scrum track in this repository (discovered tracks: %r); "
                    "pass --track <subpath> and --write-static <out.html> explicitly so root scrum/ScrumBoard.html is not overwritten"
                    % (avail,)
                )
            raise ValueError("track %r not found among eligible tracks %r" % (track, avail))
        if chosen.get("errors"):
            raise ValueError("; ".join(chosen["errors"]))
        if (
            chosen.get("stale")
            or any(s.get("stale") for s in chosen.get("sprints", []))
            or any(x.get("stale") for x in chosen.get("ideos", []))
        ):
            raise ValueError(
                "cannot export static board while track %r holds a stale/partial-write snapshot (%s); finish saving logs first"
                % (track, chosen.get("staleReason") or "stale log")
            )

        def clean_sprint(s: dict) -> dict:
            return {
                "id": s["id"],
                "goal": s["goal"],
                "now": s["now"],
                "waiting": s["waiting"],
                "gates": s["gates"],
                "items": s["items"],
                "blocks": s["blocks"],
                "source": s["source"],
            }

        def clean_ideo(x: dict) -> dict:
            return {
                "id": x["id"],
                "question": x["question"],
                "for": x["for"],
                "target": x["target"],
                "now": x["now"],
                "waiting": x["waiting"],
                "gates": x["gates"],
                "source": x["source"],
            }

        return {
            "lang": chosen["lang"],
            "generated": snap["generated"],
            "product": copy.deepcopy(chosen["product"]),
            "items": copy.deepcopy(chosen["items"]),
            "sprints": [clean_sprint(s) for s in chosen["sprints"]],
            "ideos": [clean_ideo(x) for x in chosen["ideos"]],
        }

    def resolve_active_log_bytes(self, raw_track: str, raw_file: str) -> tuple[int, str, bytes]:
        """Strictly validate and read a working-copy active Scrum log (`200`, `403`, or `404`)."""
        if not isinstance(raw_track, str) or not isinstance(raw_file, str):
            return 403, "text/plain; charset=utf-8", b"Forbidden: invalid log parameters\n"
        for bad in ("\x00", "\\", ".."):
            if bad in raw_track or bad in raw_file:
                return 403, "text/plain; charset=utf-8", b"Forbidden: path traversal rejected\n"
        if raw_track.startswith("/") or raw_file.startswith("/") or re.match(r"^[A-Za-z]:", raw_track + raw_file):
            return 403, "text/plain; charset=utf-8", b"Forbidden: non-relative log path rejected\n"

        # Refresh track set if never initialized
        snap = self.get_live_snapshot()
        valid_tracks = {t["track"] for t in snap["tracks"]}
        if raw_track not in valid_tracks:
            return 403, "text/plain; charset=utf-8", b"Forbidden: unknown or ineligible Scrum track\n"

        allowed_file = False
        if raw_file == "ProductBacklog.md":
            allowed_file = True
        else:
            fparts = raw_file.split("/")
            if len(fparts) == 2:
                folder, leaf = fparts
                if leaf == "SprintBacklog.md" and is_safe_folder_id(folder, "sprint-"):
                    allowed_file = True
                elif leaf == "IdeoBacklog.md" and is_safe_ideo_id(folder):
                    allowed_file = True
            elif len(fparts) == 3 and fparts[-1] == "IdeoBacklog.md":
                folder = "/".join(fparts[:-1])
                allowed_file = is_safe_ideo_id(folder)
        if not allowed_file:
            return 403, "text/plain; charset=utf-8", b"Forbidden: route restricted to active Scrum logs\n"

        rel_parts = (
            ("scrum", *raw_file.split("/"))
            if raw_track == "."
            else (*raw_track.split("/"), "scrum", *raw_file.split("/"))
        )
        safe_p, sec_err = inspect_workspace_path(self.project_root, rel_parts, expect_dir=False)
        if sec_err is not None:
            return 403, "text/plain; charset=utf-8", b"Forbidden: unsafe symlink or boundary escape\n"
        if safe_p is None:
            return 404, "text/plain; charset=utf-8", b"Not Found: active log not in working copy\n"
        try:
            data = safe_p.read_bytes()
        except OSError:
            return 404, "text/plain; charset=utf-8", b"Not Found: unable to read active log\n"
        return 200, "text/plain; charset=utf-8", data


# ---------------------------------------------------------------- Read-only HTTP server

class BoardHTTPServer(http.server.ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, server_address: tuple[str, int], engine: BoardMonitorEngine) -> None:
        self.engine = engine
        super().__init__(server_address, BoardRequestHandler)


class BoardRequestHandler(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt: str, *args) -> None:
        if getattr(self.server, "quiet_logs", False):
            return
        super().log_message(fmt, *args)

    def _send_bytes(
        self,
        status: int,
        content_type: str,
        body: bytes,
        head_only: bool = False,
        extra_headers: dict[str, str] | None = None,
    ) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Connection", "close")
        if extra_headers:
            for k, v in extra_headers.items():
                self.send_header(k, v)
        self.end_headers()
        if not head_only:
            self.wfile.write(body)

    def handle_one_request(self) -> None:
        try:
            self.raw_requestline = self.rfile.readline(65537)
            if len(self.raw_requestline) > 65536:
                self.requestline = ""
                self.request_version = ""
                self.command = ""
                self._send_bytes(414, "text/plain; charset=utf-8", b"URI Too Long\n")
                return
            if not self.raw_requestline:
                self.close_connection = True
                return
            if not self.parse_request():
                return
            if self.command not in ("GET", "HEAD"):
                try:
                    clen = int(self.headers.get("Content-Length") or "0")
                except ValueError:
                    clen = 0
                if 0 < clen <= 65536:
                    try:
                        _ = self.rfile.read(clen)
                    except OSError:
                        pass
                self._send_bytes(
                    405,
                    "text/plain; charset=utf-8",
                    b"Method Not Allowed: read-only service accepts GET and HEAD only\n",
                    head_only=False,
                    extra_headers={"Allow": "GET, HEAD"},
                )
                try:
                    self.wfile.flush()
                except OSError:
                    pass
                self.close_connection = True
                return
            self._serve_read_only(head_only=(self.command == "HEAD"))
        except TimeoutError:
            self.close_connection = True

    def _serve_read_only(self, head_only: bool) -> None:
        engine: BoardMonitorEngine = self.server.engine  # type: ignore[attr-defined]
        raw_target = self.path
        low_target = raw_target.lower()
        if "%00" in low_target or "%5c" in low_target or "%2e%2e" in low_target or "\\" in raw_target:
            self._send_bytes(403, "text/plain; charset=utf-8", b"Forbidden: unsafe path encoding\n", head_only)
            return

        parsed = urllib.parse.urlsplit(raw_target)
        raw_path = parsed.path
        unquoted_path = urllib.parse.unquote(raw_path)
        if "\x00" in unquoted_path or "\\" in unquoted_path or ".." in unquoted_path.split("/"):
            self._send_bytes(403, "text/plain; charset=utf-8", b"Forbidden: path traversal rejected\n", head_only)
            return

        query = urllib.parse.parse_qs(parsed.query, keep_blank_values=True)

        if unquoted_path in ("/", "/scrum/ScrumBoard.html"):
            try:
                tpl_text = engine.template_path.read_text(encoding="utf-8")
                snap = engine.get_live_snapshot()
                html = inject_template(snap, tpl_text, indent=None)
            except (OSError, ValueError) as e:
                msg = ("Board template error: %s\n" % e).encode("utf-8")
                self._send_bytes(500, "text/plain; charset=utf-8", msg, head_only)
                return
            self._send_bytes(200, "text/html; charset=utf-8", html.encode("utf-8"), head_only)
            return

        if unquoted_path == "/api/board":
            snap = engine.get_live_snapshot()
            since = query.get("since", [""])[0]
            if since and since == snap["fingerprint"]:
                body = json.dumps(
                    {"unchanged": True, "fingerprint": snap["fingerprint"]},
                    ensure_ascii=False,
                ).encode("utf-8")
            else:
                body = json.dumps(snap, ensure_ascii=False).encode("utf-8")
            self._send_bytes(200, "application/json; charset=utf-8", body, head_only)
            return

        if unquoted_path == "/log":
            trk = query.get("track", ["."])[0]
            rel_file = query.get("file", [""])[0]
            st_code, ctype, data = engine.resolve_active_log_bytes(trk, rel_file)
            self._send_bytes(st_code, ctype, data, head_only)
            return

        if unquoted_path.startswith("/scrum/"):
            rel_file = unquoted_path[len("/scrum/"):]
            st_code, ctype, data = engine.resolve_active_log_bytes(".", rel_file)
            self._send_bytes(st_code, ctype, data, head_only)
            return

        if unquoted_path == "/favicon.ico":
            self._send_bytes(204, "text/plain; charset=utf-8", b"", head_only)
            return

        self._send_bytes(404, "text/plain; charset=utf-8", b"Not Found\n", head_only)


# ---------------------------------------------------------------- Self-test suite

def _sample_pb(name: str, pbi_id: str = "PBI-1", pbi_title: str = "实时看板能力") -> str:
    return (
        "# Product Backlog\n\n"
        "## 1. 产品\n\n"
        "### 1.1 Product\n\n"
        "| 承诺 | %s——面向本地开发的轻量产品。 |\n"
        "| --- | --- |\n\n"
        "### 1.2 Product Goal\n\n"
        "| 承诺 | 稳定交付：零人工刷新看清冲刺进度。 |\n"
        "| --- | --- |\n\n"
        "## 2. Context\n\n"
        "### 2.2 Architecture\n\n"
        "```mermaid\n"
        "flowchart TD\n"
        '    A["① 启动本地服务（127.0.0.1）"] --> B["② 扫描单轨或多轨日志（自动排除夹具）"]\n'
        '    B --> C["③ 按指纹实时刷新视图（非原子保存护航）"]\n'
        "```\n\n"
        "## 3. Product Backlog Items\n\n"
        "### %s: %s\n\n"
        "- **Status**: 在冲刺里\n"
        "- **Size**: M\n"
        "- **Place**: board/\n"
        "- **User story**: 作为开发者实时查看冲刺进度\n"
        "- **Refinement**: 详见冲刺日志\n"
    ) % (name, pbi_id, pbi_title)


def _sample_sprint(pbi_id: str = "PBI-1", done1: bool = False, waiting: str = "None") -> str:
    mark = "✓" if done1 else ""
    return (
        "# Sprint Backlog — Sprint 01\n\n"
        "> Started: 2026-12-24 | Now: 正在推进切片 | Waiting for PO: %s\n\n"
        "## 1. Why\n\n"
        "### 1.1 Sprint Goal\n\n"
        "| 承诺 | 实时自刷：改完日志即刻反映到看板。 |\n"
        "| --- | --- |\n\n"
        "Gate (Why → What): 2026-12-24 — Signed\n\n"
        "## 2. What\n\n"
        "Selected PBIs: %s\n\n"
        "Gate (What → How): 2026-12-24 — Signed\n\n"
        "## 3. How\n\n"
        "| Done | Slice | Actionable Plan |\n"
        "| :---: | --- | --- |\n"
        "| %s | 发现引擎 (%s) | 完成轨道扫描与日志提取。 |\n"
        "|  | 前端自刷 (%s) | 完成指纹轮询与状态保持。 |\n\n"
        "Gate (How → Increment): 2026-12-24 — Signed\n\n"
        "## 4. Increment\n\n"
        "Gate (Increment → Test): Pending\n\n"
        "## 5. Test\n\n"
        "Gate (Test → Close): Pending\n"
    ) % (waiting, pbi_id, mark, pbi_id, pbi_id)


def selftest() -> int:
    failures: list[str] = []
    cases = 0

    def check(label: str, cond: bool, detail: str = "") -> None:
        nonlocal cases
        cases += 1
        if not cond:
            failures.append("%s: %s" % (label, detail))

    # 1. Verify zero coupling tokens and clean line-ending handling in this script and sibling template
    forbidden_re = re.compile(r"\b(?:" + "mem" + "ory|" + "wi" + "ki|rules-" + "layer)\b", re.I)
    self_bytes = pathlib.Path(__file__).resolve().read_bytes()
    check("no_stray_cr_server", re.search(rb"\r(?!\n)", self_bytes) is None, "bare CR found in scrum-board-server.py")
    check(
        "zero_coupling_server",
        not forbidden_re.search(self_bytes.decode("utf-8")),
        "forbidden token found in scrum-board-server.py",
    )
    if DEFAULT_TEMPLATE.is_file():
        tpl_bytes = DEFAULT_TEMPLATE.read_bytes()
        tpl_str = tpl_bytes.decode("utf-8")
        check("no_stray_cr_template", re.search(rb"\r(?!\n)", tpl_bytes) is None, "bare CR found in scrum-board-template.html")
        check(
            "zero_coupling_template",
            not forbidden_re.search(tpl_str),
            "forbidden token found in scrum-board-template.html",
        )
        check(
            "zero_inner_html_template",
            "inner" + "HTML" not in tpl_str,
            "inner" + "HTML found in scrum-board-template.html",
        )
        injected_crlf = inject_template({"lang": "en", "product": {"name": "T"}}, tpl_str.replace("\n", "\r\n"), indent=1)
        check("inject_template_emits_pure_lf", "\r" not in injected_crlf, "CR leaked from inject_template")

    # 2. Track discovery parity: single-root, multi-track BFS, 27 excluded dirs, nested .git, .ideo-scrum-tracks
    with tempfile.TemporaryDirectory(prefix="ideo-board-srv-") as tmp_str:
        tmp = pathlib.Path(tmp_str)

        single = tmp / "single"
        (single / "scrum" / "sprint-01-demo").mkdir(parents=True)
        (single / "scrum" / "ProductBacklog.md").write_text(_sample_pb("SoloApp"), encoding="utf-8")
        (single / "scrum" / "sprint-01-demo" / "SprintBacklog.md").write_text(_sample_sprint(), encoding="utf-8")
        # Plant excluded distractors and nested .git worktree distractors
        for excl in ("fixtures/fake", "node_modules/pkg", "tests/e2e", ".claude/worktrees/wt1", "submod"):
            d = single / excl / "scrum"
            d.mkdir(parents=True)
            (d / "ProductBacklog.md").write_text(_sample_pb("Distractor"), encoding="utf-8")
        (single / "submod" / ".git").write_text("gitdir: ../.git/modules/submod\n", encoding="utf-8")

        topo_single = discover_tracks(single)
        check(
            "single_track_excludes_fixtures_and_nested_git",
            topo_single["tracks"] == ["."] and topo_single["scan_complete"] is True,
            str(topo_single),
        )

        # Multi-track BFS repo
        mono = tmp / "mono"
        for rel, pname, pid in [
            ("apps/web", "WebConsole", "PBI-10"),
            ("services/api", "ApiGateway", "PBI-20"),
        ]:
            sdir = mono / rel / "scrum" / "sprint-01-init"
            sdir.mkdir(parents=True)
            (mono / rel / "scrum" / "ProductBacklog.md").write_text(_sample_pb(pname, pid), encoding="utf-8")
            (sdir / "SprintBacklog.md").write_text(_sample_sprint(pid, done1=True, waiting="确认接口命名"), encoding="utf-8")
        (mono / "fixtures" / "demo" / "scrum").mkdir(parents=True)
        (mono / "fixtures" / "demo" / "scrum" / "ProductBacklog.md").write_text(_sample_pb("Fake"), encoding="utf-8")

        topo_mono = discover_tracks(mono)
        check(
            "multi_track_bfs_order",
            topo_mono["tracks"] == ["apps/web", "services/api"] and topo_mono["manifest"]["state"] == "absent",
            str(topo_mono),
        )

        # Invalid empty .ideo-scrum-tracks must NOT silently fall back to tracks on disk
        (mono / ".ideo-scrum-tracks").write_text("# comment only\n\n", encoding="utf-8")
        topo_empty_man = discover_tracks(mono)
        check(
            "empty_manifest_no_silent_fallback",
            topo_empty_man["manifest"]["state"] == "invalid" and topo_empty_man["tracks"] == [],
            str(topo_empty_man),
        )

        # Valid .ideo-scrum-tracks explicitly ordering services/api first and allowing excluded segment fixtures/demo
        (mono / ".ideo-scrum-tracks").write_text(
            '"services/api/scrum/"\napps\\web\nfixtures/demo\n../escape\n',
            encoding="utf-8",
        )
        topo_valid_man = discover_tracks(mono)
        check(
            "valid_manifest_order_and_explicit_excluded_allow",
            topo_valid_man["manifest"]["state"] == "valid"
            and topo_valid_man["tracks"] == ["services/api", "apps/web", "fixtures/demo"]
            and topo_valid_man["manifest"]["invalidCount"] == 1,
            str(topo_valid_man),
        )
        (mono / ".ideo-scrum-tracks").unlink()

        # Symlink / Windows junction escape guard
        outside = tmp / "outside_secret"
        (outside / "scrum").mkdir(parents=True)
        (outside / "scrum" / "ProductBacklog.md").write_text(_sample_pb("Leaked"), encoding="utf-8")
        (outside / "secret.txt").write_text("TOP_SECRET_TOKEN", encoding="utf-8")
        link_track = mono / "packages" / "linked"
        link_track.parent.mkdir(parents=True, exist_ok=True)
        link_created = False
        is_win_junction = False
        if os.name == "nt":
            jr = subprocess.run(
                ["cmd", "/c", "mklink", "/J", str(link_track), str(outside)],
                capture_output=True,
            )
            link_created = (jr.returncode == 0)
            is_win_junction = link_created
        else:
            try:
                os.symlink(outside, link_track)
                link_created = True
            except OSError:
                link_created = False

        if link_created:
            topo_link = discover_tracks(mono)
            check(
                "junction_or_symlink_track_rejected",
                "packages/linked" not in topo_link["tracks"],
                str(topo_link["tracks"]),
            )

        # 3. WatcherSnapshotState resilience: 0 B truncate, unclosed ## 3. How, half-written row, clean recovery
        eng = BoardMonitorEngine(single)
        s_init = eng.get_live_snapshot()
        check(
            "initial_snapshot_clean",
            not s_init["stale"]
            and len(s_init["sprints"]) == 1
            and len(s_init["sprints"][0]["blocks"]) == 2
            and len(s_init["product"]["map"]) == 3,
            str(s_init),
        )
        sp_file = single / "scrum" / "sprint-01-demo" / "SprintBacklog.md"
        orig_sp = sp_file.read_text(encoding="utf-8")

        # 3a. 0 B truncate frame
        sp_file.write_text("", encoding="utf-8")
        s_zero = eng.get_live_snapshot()
        check(
            "watcher_survives_0b_truncate",
            s_zero["stale"] is True
            and len(s_zero["sprints"][0]["blocks"]) == 2
            and "empty file" in s_zero["staleReason"],
            str(s_zero),
        )

        # 3b. Partial write truncated in Chapter 2 before ## 3. How is reached, and unclosed ## 3. How lacking Gate / ## 4.
        sp_file.write_text(
            "# Sprint 01\n\n## 1. Why\n### 1.1 Sprint Goal\n| 承诺 | 半截头部刷新 |\n| --- | --- |\n\n## 2. What\nSelected PBIs: PBI-1\n",
            encoding="utf-8",
        )
        s_pre_how = eng.get_live_snapshot()
        check(
            "watcher_survives_pre_how_truncation",
            s_pre_how["stale"] is True
            and len(s_pre_how["sprints"][0]["blocks"]) == 2
            and "before ## How" in s_pre_how["staleReason"],
            str(s_pre_how),
        )
        sp_file.write_text(
            "# Sprint 01\n\n## 2. What\nSelected PBIs: PBI-1\n\n## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | 半截写入 (PBI-1) | 尚未写出闭合锚点 |\n",
            encoding="utf-8",
        )
        s_unclosed = eng.get_live_snapshot()
        check(
            "watcher_survives_unclosed_how_anchor",
            s_unclosed["stale"] is True
            and len(s_unclosed["sprints"][0]["blocks"]) == 2
            and s_unclosed["sprints"][0]["blocks"][0]["done"] is False
            and "anchor missing" in s_unclosed["staleReason"],
            str(s_unclosed),
        )

        # 3c. Transient mid-row syntax error with closing Gate present
        sp_file.write_text(
            "## 2. What\nSelected PBIs: PBI-1\n\n## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| BAD_DONE | 切片 (PBI-1) | 计划 |\n\nGate (How → Increment): Pending\n",
            encoding="utf-8",
        )
        s_badcell = eng.get_live_snapshot()
        check(
            "watcher_survives_mid_edit_syntax_error",
            s_badcell["stale"] is True and len(s_badcell["sprints"][0]["blocks"]) == 2,
            str(s_badcell),
        )

        # 3d. Valid save marking slice 1 done clears stale and updates fingerprint
        sp_file.write_text(_sample_sprint("PBI-1", done1=True), encoding="utf-8")
        s_recovered = eng.get_live_snapshot()
        check(
            "watcher_recovers_and_updates_done_tick",
            s_recovered["stale"] is False
            and s_recovered["sprints"][0]["blocks"][0]["done"] is True
            and s_recovered["fingerprint"] != s_init["fingerprint"],
            str(s_recovered),
        )
        _ = orig_sp

        # 4. Local branch discovery on multi-track repo without cross-track leakage
        def run_git_mono(*args: str) -> None:
            subprocess.run(["git", "-C", str(mono), *args], check=True, capture_output=True, env=_clean_git_env())

        if is_win_junction and link_track.exists():
            subprocess.run(["cmd", "/c", "rmdir", str(link_track)], capture_output=True)
            is_win_junction = False
        elif link_created and os.path.lexists(link_track):
            os.unlink(link_track)

        run_git_mono("init", "-q", "-b", "main")
        run_git_mono("config", "user.email", "t@example.com")
        run_git_mono("config", "user.name", "Tester")
        run_git_mono("add", ".")
        run_git_mono("commit", "-qm", "init mono")
        run_git_mono("checkout", "-qb", "sprint-02-api-only")
        sp2_dir = mono / "services" / "api" / "scrum" / "sprint-02-api-only"
        sp2_dir.mkdir(parents=True)
        (sp2_dir / "SprintBacklog.md").write_text(_sample_sprint("PBI-20", done1=False), encoding="utf-8")
        run_git_mono("add", ".")
        run_git_mono("commit", "-qm", "open sprint 02 on api track branch")
        run_git_mono("checkout", "-q", "main")

        mono_eng = BoardMonitorEngine(mono)
        mono_snap = mono_eng.get_live_snapshot()
        t_by_id = {t["track"]: t for t in mono_snap["tracks"]}
        check(
            "branch_sprint_scoped_to_owning_track",
            [s["id"] for s in t_by_id["apps/web"]["sprints"]] == ["sprint-01-init"]
            and [s["id"] for s in t_by_id["services/api"]["sprints"]] == ["sprint-01-init", "sprint-02-api-only"]
            and t_by_id["services/api"]["sprints"][1]["source"].startswith("branch sprint-02-api-only @ "),
            str(t_by_id),
        )

        # 5. Live HTTP loopback server security & routes (127.0.0.1, GET/HEAD vs 405, no-store, nosniff, traversal 403)
        srv = BoardHTTPServer(("127.0.0.1", 0), mono_eng)
        srv.quiet_logs = True  # type: ignore[attr-defined]
        port = srv.server_address[1]
        th = threading.Thread(target=srv.serve_forever, daemon=True)
        th.start()
        base_url = "http://127.0.0.1:%d" % port
        try:
            # GET /
            with urllib.request.urlopen(base_url + "/", timeout=5) as resp:
                html_body = resp.read().decode("utf-8")
                hdrs = {k.lower(): v for k, v in resp.headers.items()}
                check(
                    "http_get_root_headers_and_live_html",
                    resp.status == 200
                    and hdrs.get("cache-control") == "no-store"
                    and hdrs.get("x-content-type-options") == "nosniff"
                    and '"live":true' in html_body.replace(" ", ""),
                    str(hdrs),
                )

            # GET /api/board and ?since=<fp>
            with urllib.request.urlopen(base_url + "/api/board", timeout=5) as resp:
                api_full = json.loads(resp.read().decode("utf-8"))
            fp_now = api_full["fingerprint"]
            with urllib.request.urlopen(base_url + "/api/board?since=" + fp_now, timeout=5) as resp:
                api_unchanged = json.loads(resp.read().decode("utf-8"))
            check(
                "http_api_board_since_unchanged",
                api_full["live"] is True
                and len(api_full["tracks"]) == 2
                and api_unchanged == {"unchanged": True, "fingerprint": fp_now},
                str(api_unchanged),
            )

            # HEAD /api/board
            head_req = urllib.request.Request(base_url + "/api/board", method="HEAD")
            with urllib.request.urlopen(head_req, timeout=5) as resp:
                check("http_head_allowed", resp.status == 200 and resp.read() == b"", "")

            # POST / PUT / DELETE -> 405
            for verb in ("POST", "PUT", "DELETE"):
                bad_req = urllib.request.Request(base_url + "/api/board", data=b"{}", method=verb)
                try:
                    urllib.request.urlopen(bad_req, timeout=5)
                    check("http_reject_%s" % verb, False, "expected 405")
                except urllib.error.HTTPError as he:
                    allow_hdr = he.headers.get("Allow", "")
                    he.close()
                    check("http_reject_%s" % verb, he.code == 405 and "GET" in allow_hdr, "code=%d" % he.code)

            # Validated read-only /log route
            ok_log_url = base_url + "/log?track=apps%2Fweb&file=sprint-01-init%2FSprintBacklog.md"
            with urllib.request.urlopen(ok_log_url, timeout=5) as resp:
                log_txt = resp.read().decode("utf-8")
                check("http_valid_track_log_read", resp.status == 200 and "Sprint Goal" in log_txt, "")

            # Path traversal, arbitrary repo files, and excluded fixture track -> 403/404
            for attack_label, attack_path, want_codes in [
                ("dotdot_query", "/log?track=apps/web&file=../../secret.txt", (403,)),
                ("encoded_dotdot", "/log?track=apps/web&file=%2e%2e%2fProductBacklog.md", (403,)),
                ("backslash_query", "/log?track=apps\\web&file=ProductBacklog.md", (403,)),
                ("encoded_backslash", "/log?track=apps%5cweb&file=ProductBacklog.md", (403,)),
                ("ineligible_fixture_track", "/log?track=fixtures/demo&file=ProductBacklog.md", (403,)),
                ("disallowed_git_config", "/log?track=apps/web&file=.git/config", (403,)),
                ("arbitrary_root_file", "/package.json", (404,)),
                ("raw_dotdot_url", "/../outside_secret/secret.txt", (403,)),
            ]:
                try:
                    urllib.request.urlopen(base_url + attack_path, timeout=5)
                    check("http_block_" + attack_label, False, "unexpectedly returned 200")
                except urllib.error.HTTPError as he:
                    he.close()
                    check(
                        "http_block_" + attack_label,
                        he.code in want_codes,
                        "got %d want %s" % (he.code, want_codes),
                    )
        finally:
            srv.shutdown()
            srv.server_close()
            th.join(timeout=3)
            if is_win_junction and link_track.exists():
                subprocess.run(["cmd", "/c", "rmdir", str(link_track)], capture_output=True)

        # 6. Sprint 50 Test remediation regressions (H1..H4, M1..M6, L1, regression case 2)
        # H1: untagged slice with empty selected PBIs formats error cleanly without TypeError
        _, h1_errs, _ = attribute_slices_to_pbis([("1", "孤立切片", False, 12)], [], set(), ident="sprint-01-h1")
        check(
            "h1_empty_selected_pbis_format_safe",
            len(h1_errs) == 1 and "孤立切片" in h1_errs[0] and "selected PBIs set is empty" in h1_errs[0],
            str(h1_errs),
        )

        # M5: clean 0-item ProductBacklog.md passes empty authoritative set() and rejects phantom selected/cited PBIs
        empty_pb_proj = tmp / "empty_pb_proj"
        (empty_pb_proj / "scrum" / "sprint-01-ghost").mkdir(parents=True)
        (empty_pb_proj / "scrum" / "ProductBacklog.md").write_text(
            "# Product Backlog\n\n### 1.1 Product\n| 承诺 | EmptyPB——零条目产品。 |\n| --- | --- |\n\n"
            "### 1.2 Product Goal\n| 承诺 | 验证空产品日志权威集合。 |\n| --- | --- |\n\n"
            "## 3. Product Backlog Items\n\n### <ID>: <Title>\n",
            encoding="utf-8",
        )
        (empty_pb_proj / "scrum" / "sprint-01-ghost" / "SprintBacklog.md").write_text(
            _sample_sprint("PBI-999"),
            encoding="utf-8",
        )
        eng_empty_pb = BoardMonitorEngine(empty_pb_proj)
        snap_empty_pb = eng_empty_pb.get_live_snapshot()
        check(
            "m5_empty_pb_rejects_nonexistent_pbi",
            any("do not exist in ProductBacklog.md ## 3" in e for e in snap_empty_pb["errors"]),
            str(snap_empty_pb["errors"]),
        )

        # H3: fenced `## 4.` earlier in SprintBacklog.md must NOT spoof closing anchor after unfenced `## 3. How`
        sp_file.write_text(_sample_sprint("PBI-1", done1=False), encoding="utf-8")
        eng_h3 = BoardMonitorEngine(single)
        _ = eng_h3.get_live_snapshot()
        sp_file.write_text(
            "# Sprint 01\n\n## 2. What\nSelected PBIs: PBI-1\n\n"
            "```markdown\nGate (How → Increment): 2026-12-24 — Fenced example\n## 4. Increment\n```\n\n"
            "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | 半截无真锚点 (PBI-1) | 仍在流式写出 |\n",
            encoding="utf-8",
        )
        snap_h3 = eng_h3.get_live_snapshot()
        check(
            "h3_fenced_anchor_before_how_never_spoofs_close",
            snap_h3["stale"] is True
            and snap_h3["sprints"][0]["blocks"][0]["done"] is False
            and "anchor missing" in snap_h3["staleReason"],
            str(snap_h3),
        )
        sp_file.write_text(_sample_sprint("PBI-1", done1=True), encoding="utf-8")
        _ = eng_h3.get_live_snapshot()

        # M3: ProductBacklog.md & IdeoBacklog.md partial-write guards (unclosed 1.1/1.2 table, ## 3 trailing blank/header, header-only IDEO)
        pb_file = single / "scrum" / "ProductBacklog.md"
        orig_pb = pb_file.read_text(encoding="utf-8")
        ideo_dir = single / "scrum" / "ideo-ux-flow"
        ideo_dir.mkdir(parents=True, exist_ok=True)
        ideo_file = ideo_dir / "IdeoBacklog.md"
        full_ideo = (
            "# IDEO Backlog — ux-flow\n\n"
            "> Opened: 2026-12-24 | Question: 如何消除半截落盘闪屏？ | For: ../ProductBacklog.md | Owner: Dev\n"
            "> Now: Ideate | Waiting for PO: None\n\n"
            "## 1. Empathize\n已访谈单人开发者。\n\nGate (Empathize → Define): 2026-12-24 — Signed\n\n"
            "## 2. Define\n\nGate (Define → Ideate): 2026-12-24 — Signed\n\n"
            "## 3. Ideate\n\n### Proposal\n快照状态机。\n\nGate (Ideate → Prototype): Pending\n\n"
            "## 4. Prototype\n\nGate (Prototype → Test): Pending\n\n"
            "## 5. Test\n\nGate (Test → Close): Pending\n"
        )
        ideo_file.write_text(full_ideo, encoding="utf-8")
        s_m3_base = eng_h3.get_live_snapshot()
        check(
            "m3_baseline_clean",
            s_m3_base["stale"] is False and len(s_m3_base["items"]) == 1 and s_m3_base["ideos"][0]["gates"][0]["signed"] is True,
            str(s_m3_base),
        )
        # PBI-152: nested Sprint IDEO logs are discovered, resolve ../SprintBacklog.md, and may be cropped.
        nested_dir = single / "scrum" / "sprint-01-demo" / "ideo-nested"
        nested_dir.mkdir(parents=True, exist_ok=True)
        (nested_dir / "IdeoBacklog.md").write_text(
            "# IDEO Backlog — nested\n\n"
            "> Opened: 2026-12-24 | Question: nested crop | For: ../SprintBacklog.md | Owner: Dev\n"
            "> Now: Define\n\n"
            "## 1. Empathize\n\nGate (Empathize → Define): 2026-12-24 — Signed\n\n"
            "## 2. Define\n\nGate (Define → Ideate): Pending\n\n",
            encoding="utf-8",
        )
        outside_ideo = single / "outside" / "ideo-not-discovered" / "IdeoBacklog.md"
        outside_ideo.parent.mkdir(parents=True, exist_ok=True)
        outside_ideo.write_text("# outside\\n", encoding="utf-8")
        s_m3_nested = eng_h3.get_live_snapshot()
        nested_cards = [x for x in s_m3_nested["ideos"] if x["id"] == "sprint-01-demo/ideo-nested"]
        check(
            "pbi152_nested_cropped_ideo_is_live",
            len(nested_cards) == 1
            and nested_cards[0]["target"] == "sprint-01-demo"
            and nested_cards[0]["stale"] is False
            and len(nested_cards[0]["gates"]) == 2
            and not any(x["id"] == "ideo-not-discovered" for x in s_m3_nested["ideos"]),
            str(s_m3_nested),
        )
        nested_file = nested_dir / "IdeoBacklog.md"
        nested_file.write_text(
            "# IDEO Backlog — nested\n\n"
            "> Opened: 2026-12-24 | Question: nested crop | For: ../SprintBacklog.md | Owner: Dev\n"
            "> Now: Test\n\n"
            "## 1. Empathize\n\nGate (Empathize → Define): Signed\n\n"
            "## 2. Define\n\nGate (Define → Ideate): Signed\n\n"
            "## 5. Test\n\nGate (Test → Close): Signed\n",
            encoding="utf-8",
        )
        eng_h3.get_live_snapshot()
        nested_file.write_text(
            "# IDEO Backlog — nested\n\n"
            "> Opened: 2026-12-24 | Question: nested crop | For: ../SprintBacklog.md | Owner: Dev\n"
            "> Now: Define\n\n"
            "## 1. Empathize\n\nGate (Empathize → Define): Signed\n\n"
            "## 2. Define\n\nGate (Define → Ideate): Pending\n",
            encoding="utf-8",
        )
        cropped_after_full = eng_h3.get_live_snapshot()
        cropped_card = next(x for x in cropped_after_full["tracks"][0]["ideos"] if x["id"] == "sprint-01-demo/ideo-nested")
        check(
            "pbi152_crop_without_test_gate_is_not_stale",
            cropped_card["stale"] is False and len(cropped_card["gates"]) == 2,
            str(cropped_card),
        )
        shutil.rmtree(nested_dir, ignore_errors=True)
        shutil.rmtree(outside_ideo.parent.parent, ignore_errors=True)
        # M3a: PB truncated right after `## 3.` heading with 0 items
        pb_file.write_text(
            "# Product Backlog\n\n### 1.1 Product\n| 承诺 | SoloApp——面向本地开发的轻量产品。 |\n| --- | --- |\n\n"
            "### 1.2 Product Goal\n| 承诺 | 稳定交付：零人工刷新看清冲刺进度。 |\n| --- | --- |\n\n"
            "## 3. Product Backlog Items\n\n",
            encoding="utf-8",
        )
        s_m3_pb_ch3 = eng_h3.get_live_snapshot()
        check(
            "m3_pb_truncated_at_ch3_holds_items",
            s_m3_pb_ch3["stale"] is True and len(s_m3_pb_ch3["items"]) == 1,
            str(s_m3_pb_ch3),
        )
        # M3b: PB unclosed 1.2 commitment table
        pb_file.write_text(
            "# Product Backlog\n\n### 1.1 Product\n| 承诺 | SoloApp——面向本地开发的轻量产品。 |\n| --- | --- |\n\n"
            "### 1.2 Product Goal\n| 承诺 | 半截未写分隔行 |\n\n## 3. Product Backlog Items\n\n### PBI-1: X\n- **Status**: next\n",
            encoding="utf-8",
        )
        s_m3_pb_tbl = eng_h3.get_live_snapshot()
        check(
            "m3_pb_unclosed_1_2_table_holds_snapshot",
            s_m3_pb_tbl["stale"] is True and "1.1/1.2" in s_m3_pb_tbl["staleReason"],
            str(s_m3_pb_tbl),
        )
        pb_file.write_text(orig_pb, encoding="utf-8")
        # M3c: IDEO header-only mid-save without closing Test Gate holds signed Gates
        ideo_file.write_text(
            "# IDEO Backlog — ux-flow\n\n> Opened: 2026-12-24 | Question: 如何消除半截落盘闪屏？ | For: ../ProductBacklog.md\n> Now: Define\n",
            encoding="utf-8",
        )
        s_m3_ideo = eng_h3.get_live_snapshot()
        check(
            "m3_ideo_header_only_mid_save_holds_gates",
            s_m3_ideo["stale"] is True and s_m3_ideo["ideos"][0]["gates"][0]["signed"] is True,
            str(s_m3_ideo),
        )
        ideo_file.write_text(full_ideo, encoding="utf-8")
        s_m3_rec = eng_h3.get_live_snapshot()
        check("m3_pb_and_ideo_recover_clean", s_m3_rec["stale"] is False, str(s_m3_rec))

        # M1: same-size + preserved-mtime edit MUST still invalidate fs_tok via content sha256 digest
        st_before = os.stat(sp_file)
        txt_a = _sample_sprint("PBI-1", done1=True, waiting="WaitA")
        txt_b = _sample_sprint("PBI-1", done1=True, waiting="WaitB")
        assert len(txt_a.encode("utf-8")) == len(txt_b.encode("utf-8"))
        sp_file.write_text(txt_a, encoding="utf-8")
        os.utime(sp_file, ns=(st_before.st_atime_ns, st_before.st_mtime_ns))
        snap_m1_a = eng_h3.get_live_snapshot()
        sp_file.write_text(txt_b, encoding="utf-8")
        os.utime(sp_file, ns=(st_before.st_atime_ns, st_before.st_mtime_ns))
        snap_m1_b = eng_h3.get_live_snapshot()
        check(
            "m1_same_size_same_mtime_detected_via_digest",
            snap_m1_a["sprints"][0]["waiting"] == "WaitA"
            and snap_m1_b["sprints"][0]["waiting"] == "WaitB"
            and snap_m1_a["fingerprint"] != snap_m1_b["fingerprint"],
            "%r vs %r" % (snap_m1_a["fingerprint"], snap_m1_b["fingerprint"]),
        )

        # H2: branch-only root ProductBacklog.md still detects working-tree SprintBacklog.md edits immediately
        h2_repo = tmp / "h2_branch_only_pb"
        (h2_repo / "scrum" / "sprint-01-live").mkdir(parents=True)
        subprocess.run(["git", "init", "-q", "-b", "main", str(h2_repo)], check=True, env=_clean_git_env())
        subprocess.run(["git", "-C", str(h2_repo), "config", "user.email", "t@example.com"], check=True, env=_clean_git_env())
        subprocess.run(["git", "-C", str(h2_repo), "config", "user.name", "Tester"], check=True, env=_clean_git_env())
        (h2_repo / ".keep").write_text("base\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(h2_repo), "add", ".keep"], check=True, env=_clean_git_env())
        subprocess.run(["git", "-C", str(h2_repo), "commit", "-qm", "base"], check=True, env=_clean_git_env())
        subprocess.run(["git", "-C", str(h2_repo), "checkout", "-qb", "pb-branch"], check=True, env=_clean_git_env())
        (h2_repo / "scrum" / "ProductBacklog.md").write_text(_sample_pb("BranchRootPB"), encoding="utf-8")
        subprocess.run(["git", "-C", str(h2_repo), "add", "scrum/ProductBacklog.md"], check=True, env=_clean_git_env())
        subprocess.run(["git", "-C", str(h2_repo), "commit", "-qm", "pb on branch"], check=True, env=_clean_git_env())
        subprocess.run(["git", "-C", str(h2_repo), "checkout", "-q", "main"], check=True, env=_clean_git_env())
        h2_sp = h2_repo / "scrum" / "sprint-01-live" / "SprintBacklog.md"
        h2_sp.write_text(_sample_sprint("PBI-1", done1=False), encoding="utf-8")
        eng_h2 = BoardMonitorEngine(h2_repo)
        s_h2_1 = eng_h2.get_live_snapshot()
        h2_sp.write_text(_sample_sprint("PBI-1", done1=True), encoding="utf-8")
        s_h2_2 = eng_h2.get_live_snapshot()
        check(
            "h2_branch_only_root_pb_detects_working_sprint_edit",
            s_h2_1["product"]["source"].startswith("branch pb-branch @ ")
            and s_h2_1["sprints"][0]["blocks"][0]["done"] is False
            and s_h2_2["sprints"][0]["blocks"][0]["done"] is True
            and s_h2_1["fingerprint"] != s_h2_2["fingerprint"],
            "%r -> %r" % (s_h2_1["sprints"], s_h2_2["sprints"]),
        )

        # M2 & M4: transient git failure not cached & transient listdir OSError keeps prior watcher stale without pruning
        orig_git_raw_checked = globals()["git_raw_checked"]
        try:
            globals()["git_raw_checked"] = lambda *a, **kw: (False, b"")
            eng_m2 = BoardMonitorEngine(h2_repo)
            ok_br, _ = eng_m2._get_git_branches(("tok1",))
            check("m2_failed_git_not_cached_token", ok_br is False and eng_m2._git_token is None, str(eng_m2._git_token))
        finally:
            globals()["git_raw_checked"] = orig_git_raw_checked
        s_m2_recovered = eng_m2.get_live_snapshot()
        check(
            "m2_recovers_after_transient_git_failure",
            s_m2_recovered["product"]["name"] == "BranchRootPB" and len(s_m2_recovered["sprints"]) == 1,
            str(s_m2_recovered["product"]),
        )

        orig_listdir = os.listdir
        scrum_single_str = str(single / "scrum")
        try:
            def flaky_listdir(p):
                if str(p) == scrum_single_str:
                    raise OSError("simulated transient directory lock")
                return orig_listdir(p)
            os.listdir = flaky_listdir  # type: ignore[assignment]
            s_m4_flaky = eng_h3.get_live_snapshot()
            check(
                "m4_listdir_oserror_keeps_watchers_stale",
                s_m4_flaky["stale"] is True
                and len(s_m4_flaky["sprints"]) == 1
                and len(s_m4_flaky["ideos"]) == 1,
                str(s_m4_flaky),
            )
        finally:
            os.listdir = orig_listdir  # type: ignore[assignment]
        s_m4_back = eng_h3.get_live_snapshot()
        check("m4_recovers_clean_after_listdir_oserror", s_m4_back["stale"] is False, str(s_m4_back))

        def run_cli_quiet(cli_args: list[str]) -> tuple[int, str, str]:
            buf_out, buf_err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(buf_out), contextlib.redirect_stderr(buf_err):
                rc = main(cli_args)
            return rc, buf_out.getvalue(), buf_err.getvalue()

        # H4, M6, L1 & regression case 2: --write-static default path, child-only Monorepo refusal, stale refusal, and invalid-manifest dedup
        rc_l1, _, _ = run_cli_quiet(["--project", str(single), "--write-static"])
        default_board_html = single / "scrum" / "ScrumBoard.html"
        check("l1_write_static_default_path", rc_l1 == 0 and default_board_html.is_file(), "rc=%d" % rc_l1)
        if default_board_html.is_file():
            default_board_html.unlink()

        rc_h4, _, err_h4 = run_cli_quiet(["--project", str(mono), "--write-static"])
        check(
            "h4_write_static_refuses_child_only_monorepo_without_track",
            rc_h4 != 0 and "--track" in err_h4 and not (mono / "scrum" / "ScrumBoard.html").exists(),
            "rc=%d err=%r" % (rc_h4, err_h4),
        )
        rc_h4_explicit, _, _ = run_cli_quiet(["--project", str(mono), "--track", "apps/web", "--write-static"])
        web_board_html = mono / "apps" / "web" / "scrum" / "ScrumBoard.html"
        check("l1_write_static_explicit_subtrack_default_out", rc_h4_explicit == 0 and web_board_html.is_file(), "rc=%d" % rc_h4_explicit)
        if web_board_html.is_file():
            web_board_html.unlink()

        # M6: --write-static rejects stale/0B log snapshot
        sp_file.write_text("", encoding="utf-8")
        stale_out = tmp / "should_not_exist_stale.html"
        rc_m6, _, err_m6 = run_cli_quiet(["--project", str(single), "--write-static", str(stale_out)])
        check("m6_write_static_rejects_stale_snapshot", rc_m6 != 0 and "stale" in err_m6 and not stale_out.exists(), "rc=%d err=%r" % (rc_m6, err_m6))
        sp_file.write_text(orig_sp, encoding="utf-8")

        # regression case 2: invalid .ideo-scrum-tracks deduplicates top-level warnings vs errors
        (mono / ".ideo-scrum-tracks").write_text("# empty\n", encoding="utf-8")
        snap_inv_man = BoardMonitorEngine(mono).get_live_snapshot()
        check(
            "dedup_invalid_manifest_warnings_vs_errors",
            len(snap_inv_man["errors"]) == 1 and snap_inv_man["warnings"] == [],
            "errors=%r warnings=%r" % (snap_inv_man["errors"], snap_inv_man["warnings"]),
        )
        (mono / ".ideo-scrum-tracks").unlink()

        # P1-01: _workspace_fs_token validates every directory component & track containment BEFORE enumerating/hashing
        sec_repo = tmp / "p1_01_sec_repo"
        outside_sec = tmp / "p1_01_outside"
        (sec_repo / "scrum" / "sprint-01-real" / "ideo-filelink").mkdir(parents=True)
        (sec_repo / "scrum" / "ProductBacklog.md").write_text(_sample_pb("SecPB"), encoding="utf-8")
        (sec_repo / "scrum" / "sprint-01-real" / "SprintBacklog.md").write_text(_sample_sprint("PBI-1"), encoding="utf-8")
        (outside_sec / "outside_sprint" / "ideo-ext").mkdir(parents=True)
        (outside_sec / "outside_sprint" / "SprintBacklog.md").write_text(_sample_sprint("PBI-1"), encoding="utf-8")
        (outside_sec / "outside_sprint" / "ideo-ext" / "IdeoBacklog.md").write_text(full_ideo, encoding="utf-8")
        (outside_sec / "outside_ideo").mkdir(parents=True)
        (outside_sec / "outside_ideo" / "IdeoBacklog.md").write_text(full_ideo, encoding="utf-8")
        (outside_sec / "outside_log.md").write_text(full_ideo, encoding="utf-8")

        def _make_dir_link(link_p: pathlib.Path, target_p: pathlib.Path) -> tuple[bool, bool]:
            if os.name == "nt":
                r = subprocess.run(["cmd", "/c", "mklink", "/J", str(link_p), str(target_p)], capture_output=True)
                return r.returncode == 0, r.returncode == 0
            try:
                os.symlink(target_p, link_p)
                return True, False
            except OSError:
                return False, False

        linked_sprint = sec_repo / "scrum" / "sprint-99-link"
        linked_nested_ideo = sec_repo / "scrum" / "sprint-01-real" / "ideo-link"
        linked_final_log = sec_repo / "scrum" / "sprint-01-real" / "ideo-filelink" / "IdeoBacklog.md"
        win_junctions: list[pathlib.Path] = []
        ok_sp_l, is_j_sp = _make_dir_link(linked_sprint, outside_sec / "outside_sprint")
        if is_j_sp:
            win_junctions.append(linked_sprint)
        ok_id_l, is_j_id = _make_dir_link(linked_nested_ideo, outside_sec / "outside_ideo")
        if is_j_id:
            win_junctions.append(linked_nested_ideo)
        file_symlink_real = False
        try:
            os.symlink(outside_sec / "outside_log.md", linked_final_log)
            file_symlink_real = True
        except OSError:
            linked_final_log.write_text(full_ideo, encoding="utf-8")

        hashed_paths: list[str] = []
        orig_digest = globals()["_file_stat_digest"]
        orig_is_link = globals()["_is_link_or_junction"]
        try:
            def spy_digest(p: pathlib.Path) -> tuple:
                hashed_paths.append(str(p))
                return orig_digest(p)

            def spy_is_link(p: pathlib.Path | str, st: os.stat_result) -> bool:
                if not file_symlink_real and pathlib.Path(p) == linked_final_log:
                    return True
                return orig_is_link(p, st)

            globals()["_file_stat_digest"] = spy_digest
            globals()["_is_link_or_junction"] = spy_is_link
            snap_sec = BoardMonitorEngine(sec_repo).get_live_snapshot()
        finally:
            globals()["_file_stat_digest"] = orig_digest
            globals()["_is_link_or_junction"] = orig_is_link
            for jp in win_junctions:
                if os.path.lexists(jp):
                    subprocess.run(["cmd", "/c", "rmdir", str(jp)], capture_output=True)

        outside_str = str(outside_sec.resolve())
        hashed_bad = [
            hp for hp in hashed_paths
            if outside_str in hp
            or "sprint-99-link" in hp
            or "ideo-link" in hp
            or "ideo-filelink" in hp
        ]
        check(
            "p1_01_fs_token_never_hashes_linked_dirs_or_files",
            (not ok_sp_l or any("sprint-99-link" in e for e in snap_sec["errors"]))
            and (not ok_id_l or any("ideo-link" in e for e in snap_sec["errors"]))
            and any("ideo-filelink" in e for e in snap_sec["errors"])
            and hashed_bad == [],
            "hashed_bad=%r errors=%r" % (hashed_bad, snap_sec["errors"]),
        )

        # P2 #7d: unfinished final IDEO mode section holds stale even if earlier Gate exists; initially empty 0B IDEO has gates==[]
        p2_ideo_proj = tmp / "p2_ideo_partial"
        (p2_ideo_proj / "scrum" / "ideo-part").mkdir(parents=True)
        (p2_ideo_proj / "scrum" / "ideo-empty0").mkdir(parents=True)
        (p2_ideo_proj / "scrum" / "ProductBacklog.md").write_text(_sample_pb("PartPB"), encoding="utf-8")
        p2_part_f = p2_ideo_proj / "scrum" / "ideo-part" / "IdeoBacklog.md"
        p2_part_f.write_text(
            "# IDEO — part\n\n> Question: 增量保存测试 | For: ../ProductBacklog.md | Now: Define\n\n"
            "## 1. Empathize\nNotes.\n\nGate (Empathize → Define): 2026-12-29 — Signed\n\n"
            "## 2. Define\nNotes.\n\nGate (Define → Ideate): Pending\n",
            encoding="utf-8",
        )
        (p2_ideo_proj / "scrum" / "ideo-empty0" / "IdeoBacklog.md").write_text("", encoding="utf-8")
        eng_p2_ideo = BoardMonitorEngine(p2_ideo_proj)
        snap_p2_base = eng_p2_ideo.get_live_snapshot()
        empty0_card = next(x for x in snap_p2_base["ideos"] if x["id"] == "ideo-empty0")
        check(
            "p2_7d_initially_empty_ideo_does_not_fabricate_5_gates",
            empty0_card["stale"] is True and empty0_card["gates"] == [],
            str(empty0_card),
        )
        p2_part_f.write_text(
            "# IDEO — part\n\n> Question: 增量保存测试 | For: ../ProductBacklog.md | Now: Define\n\n"
            "## 1. Empathize\nNotes.\n\nGate (Empathize → Define): 2026-12-29 — Signed\n\n"
            "## 2. Define\nHalf-written body before Gate line...\n",
            encoding="utf-8",
        )
        snap_p2_partial = eng_p2_ideo.get_live_snapshot()
        part_card = next(x for x in snap_p2_partial["ideos"] if x["id"] == "ideo-part")
        check(
            "p2_7d_unfinished_final_mode_section_holds_stale",
            part_card["stale"] is True
            and len(part_card["gates"]) == 2
            and part_card["gates"][0]["signed"] is True,
            str(part_card),
        )
        p2_part_f.write_text(
            "# IDEO — part\n\n> Question: 增量保存测试 | For: ../ProductBacklog.md | Now: Define\n\n"
            "## 1. Empathize\nNotes.\n\nGate (Empathize → Define): 2026-12-29 — Signed\n\n"
            "## 2. Define\nCompleted notes.\n\nGate (Define → Ideate): 2026-12-29 — Signed\n",
            encoding="utf-8",
        )
        snap_p2_rec = eng_p2_ideo.get_live_snapshot()
        part_rec = next(x for x in snap_p2_rec["ideos"] if x["id"] == "ideo-part")
        check(
            "p2_7d_recovers_after_final_mode_gate_written",
            part_rec["stale"] is False and part_rec["gates"][1]["signed"] is True,
            str(part_rec),
        )

        # P2 #7e: transient nested os.listdir OSError must NOT silently fall back to older branch snapshot marked current
        p2_nest_repo = tmp / "p2_nested_listdir_branch"
        p2_nest_sp = p2_nest_repo / "scrum" / "sprint-01-demo"
        p2_nest_id = p2_nest_sp / "ideo-nested"
        p2_nest_id.mkdir(parents=True)
        (p2_nest_repo / "scrum" / "ProductBacklog.md").write_text(_sample_pb("NestPB"), encoding="utf-8")
        (p2_nest_sp / "SprintBacklog.md").write_text(_sample_sprint("PBI-1"), encoding="utf-8")
        p2_nest_file = p2_nest_id / "IdeoBacklog.md"
        p2_nest_file.write_text(
            "# IDEO — nested\n\n> Question: branch vs wc | For: ../SprintBacklog.md | Now: Empathize\n\n"
            "## 1. Empathize\nOld branch copy.\n\nGate (Empathize → Define): Pending\n",
            encoding="utf-8",
        )
        subprocess.run(["git", "init", "-q", "-b", "main", str(p2_nest_repo)], check=True, env=_clean_git_env())
        subprocess.run(["git", "-C", str(p2_nest_repo), "config", "user.email", "t@example.com"], check=True, env=_clean_git_env())
        subprocess.run(["git", "-C", str(p2_nest_repo), "config", "user.name", "Tester"], check=True, env=_clean_git_env())
        subprocess.run(["git", "-C", str(p2_nest_repo), "add", "."], check=True, env=_clean_git_env())
        subprocess.run(["git", "-C", str(p2_nest_repo), "commit", "-qm", "commit older nested ideo"], check=True, env=_clean_git_env())
        p2_nest_file.write_text(
            "# IDEO — nested\n\n> Question: branch vs wc | For: ../SprintBacklog.md | Now: Prototype\n\n"
            "## 1. Empathize\nNewer working copy.\n\nGate (Empathize → Define): 2026-12-29 — Signed\n",
            encoding="utf-8",
        )
        eng_p2_nest = BoardMonitorEngine(p2_nest_repo)
        snap_n_warm = eng_p2_nest.get_live_snapshot()
        orig_listdir_n = os.listdir
        nest_sp_resolved = str(p2_nest_sp.resolve())
        try:
            def flaky_nested_listdir(p):
                if str(pathlib.Path(p).resolve()) == nest_sp_resolved:
                    raise OSError("simulated nested sprint dir lock")
                return orig_listdir_n(p)

            os.listdir = flaky_nested_listdir  # type: ignore[assignment]
            snap_n_err = eng_p2_nest.get_live_snapshot()
            snap_n_cold = BoardMonitorEngine(p2_nest_repo).get_live_snapshot()
        finally:
            os.listdir = orig_listdir_n  # type: ignore[assignment]
        warm_card = next((x for x in snap_n_err["ideos"] if x["id"] == "sprint-01-demo/ideo-nested"), None)
        cold_card = next((x for x in snap_n_cold["ideos"] if x["id"] == "sprint-01-demo/ideo-nested"), None)
        check(
            "p2_7e_nested_listdir_error_holds_wc_stale_without_branch_fallback",
            snap_n_warm["ideos"][0]["now"] == "Prototype"
            and snap_n_err["stale"] is True
            and warm_card is not None
            and warm_card["now"] == "Prototype"
            and warm_card["stale"] is True
            and warm_card["source"] == "working copy"
            and snap_n_cold["stale"] is True
            and (cold_card is None or cold_card["stale"] is True),
            "warm=%r cold=%r snap_cold=%r" % (warm_card, cold_card, snap_n_cold),
        )
        snap_n_rec = eng_p2_nest.get_live_snapshot()
        check(
            "p2_7e_nested_listdir_recovers_clean",
            snap_n_rec["stale"] is False and snap_n_rec["ideos"][0]["now"] == "Prototype",
            str(snap_n_rec),
        )

        # P2 #7f: nested relative For: resolution (reject ../ProductBacklog.md inside sprint-*/ideo-*/, accept ../../sprint-02/SprintBacklog.md)
        t_bad_prod, w_bad_prod = resolve_ideo_target("sprint-01/ideo-x", "../ProductBacklog.md", {"sprint-01", "sprint-02"})
        t_ok_prod, w_ok_prod = resolve_ideo_target("sprint-01/ideo-x", "../../ProductBacklog.md", {"sprint-01", "sprint-02"})
        t_ok_sp2, w_ok_sp2 = resolve_ideo_target("sprint-01/ideo-x", "../../sprint-02/SprintBacklog.md", {"sprint-01", "sprint-02"})
        t_bad_sp2, w_bad_sp2 = resolve_ideo_target("sprint-01/ideo-x", "../sprint-02/SprintBacklog.md", {"sprint-01", "sprint-02"})
        t_top_bad, w_top_bad = resolve_ideo_target("ideo-top", "../../ProductBacklog.md", {"sprint-01"})
        check(
            "p2_7f_nested_relative_for_resolution",
            t_bad_prod == "unattached" and bool(w_bad_prod)
            and t_ok_prod == "product" and not w_ok_prod
            and t_ok_sp2 == "sprint-02" and not w_ok_sp2
            and t_bad_sp2 == "unattached" and bool(w_bad_sp2)
            and t_top_bad == "unattached" and bool(w_top_bad),
            "bad_prod=%r ok_prod=%r ok_sp2=%r bad_sp2=%r top_bad=%r"
            % ((t_bad_prod, w_bad_prod), (t_ok_prod, w_ok_prod), (t_ok_sp2, w_ok_sp2), (t_bad_sp2, w_bad_sp2), (t_top_bad, w_top_bad)),
        )

        # P2 #7a/#7b: Unicode & space folder names work through /log endpoint
        uni_dir = single / "scrum" / "ideo-调研"
        sp_space_dir = single / "scrum" / "sprint-01 demo" / "ideo-user flow"
        uni_dir.mkdir(parents=True, exist_ok=True)
        sp_space_dir.mkdir(parents=True, exist_ok=True)
        (uni_dir / "IdeoBacklog.md").write_text(full_ideo, encoding="utf-8")
        (sp_space_dir / "IdeoBacklog.md").write_text(full_ideo, encoding="utf-8")
        st_u, _, b_u = eng_h3.resolve_active_log_bytes(".", "ideo-调研/IdeoBacklog.md")
        st_sp, _, b_sp = eng_h3.resolve_active_log_bytes(".", "sprint-01 demo/ideo-user flow/IdeoBacklog.md")
        check(
            "p2_7ab_unicode_and_spaced_log_routes",
            st_u == 200 and b"ux-flow" in b_u and st_sp == 200 and b"ux-flow" in b_sp,
            "st_u=%d st_sp=%d" % (st_u, st_sp),
        )
        shutil.rmtree(uni_dir, ignore_errors=True)
        shutil.rmtree(single / "scrum" / "sprint-01 demo", ignore_errors=True)

        # Round-2 P2 #4: trailing non-mode ## Notes must NOT trigger stale; truncated Pending prefix ("Pen") must NOT be signed & holds stale
        check(
            "r2_p2_4_pending_prefix_not_signed",
            is_gate_signed("Pen") is False
            and is_gate_signed("Pend") is False
            and is_gate_signed("P") is False
            and is_gate_signed("2026-12-29 — Pen") is False
            and is_gate_signed("PO") is True
            and is_gate_signed("2026-12-29 — PO") is True,
            "pending prefix signing check failed",
        )
        p2_part_f.write_text(
            "# IDEO — part\n\n> Question: 增量保存测试 | For: ../ProductBacklog.md | Now: Define\n\n"
            "## 1. Empathize\nNotes.\n\nGate (Empathize → Define): 2026-12-29 — Signed\n\n"
            "## 2. Define\nCompleted notes.\n\nGate (Define → Ideate): 2026-12-29 — Signed\n\n"
            "## Notes\nAppendix outside the five modes.\n",
            encoding="utf-8",
        )
        snap_notes = eng_p2_ideo.get_live_snapshot()
        notes_card = next(x for x in snap_notes["ideos"] if x["id"] == "ideo-part")
        check(
            "r2_p2_4_non_mode_notes_section_not_stale",
            notes_card["stale"] is False and len(notes_card["gates"]) == 2 and notes_card["gates"][1]["signed"] is True,
            str(notes_card),
        )
        p2_part_f.write_text(
            "# IDEO — part\n\n> Question: 增量保存测试 | For: ../ProductBacklog.md | Now: Define\n\n"
            "## 1. Empathize\nNotes.\n\nGate (Empathize → Define): 2026-12-29 — Signed\n\n"
            "## 2. Define\nCompleted notes.\n\nGate (Define → Ideate): Pen",
            encoding="utf-8",
        )
        snap_pen = eng_p2_ideo.get_live_snapshot()
        pen_card = next(x for x in snap_pen["ideos"] if x["id"] == "ideo-part")
        check(
            "r2_p2_4_truncated_pending_prefix_holds_stale",
            pen_card["stale"] is True and "Gate value" in pen_card["staleReason"],
            str(pen_card),
        )

        # Round-2 P2 #5 & #6: branch-only IDEO preserves branch source on listdir error; transient newest-branch git ls-tree failure does NOT let older branch win
        r2_git_repo = tmp / "r2_branch_only_and_lstree"
        (r2_git_repo / "scrum" / "sprint-01-live").mkdir(parents=True)
        (r2_git_repo / "scrum" / "ProductBacklog.md").write_text(_sample_pb("R2BranchPB"), encoding="utf-8")
        (r2_git_repo / "scrum" / "sprint-01-live" / "SprintBacklog.md").write_text(_sample_sprint("PBI-1"), encoding="utf-8")
        env_git_r2 = _clean_git_env()
        subprocess.run(["git", "init", "-q", "-b", "main", str(r2_git_repo)], check=True, env=env_git_r2)
        subprocess.run(["git", "-C", str(r2_git_repo), "config", "user.email", "t@example.com"], check=True, env=env_git_r2)
        subprocess.run(["git", "-C", str(r2_git_repo), "config", "user.name", "Tester"], check=True, env=env_git_r2)
        subprocess.run(["git", "-C", str(r2_git_repo), "add", "."], check=True, env=env_git_r2)
        subprocess.run(["git", "-C", str(r2_git_repo), "commit", "-qm", "base"], check=True, env={**env_git_r2, "GIT_COMMITTER_DATE": "2026-12-20T10:00:00Z", "GIT_AUTHOR_DATE": "2026-12-20T10:00:00Z"})

        # Older branch (2026-12-21)
        subprocess.run(["git", "-C", str(r2_git_repo), "checkout", "-qb", "ideo-old", "main"], check=True, env=env_git_r2)
        br_id_dir = r2_git_repo / "scrum" / "sprint-01-live" / "ideo-br"
        br_id_dir.mkdir(parents=True)
        (br_id_dir / "IdeoBacklog.md").write_text(
            "# IDEO — br\n\n> Question: branch race | For: ../SprintBacklog.md | Now: OlderBranch\n\n"
            "## 1. Empathize\nOld.\n\nGate (Empathize → Define): Pending\n",
            encoding="utf-8",
        )
        subprocess.run(["git", "-C", str(r2_git_repo), "add", "."], check=True, env=env_git_r2)
        subprocess.run(["git", "-C", str(r2_git_repo), "commit", "-qm", "old ideo branch"], check=True, env={**env_git_r2, "GIT_COMMITTER_DATE": "2026-12-21T10:00:00Z", "GIT_AUTHOR_DATE": "2026-12-21T10:00:00Z"})

        # Newer branch (2026-12-22)
        subprocess.run(["git", "-C", str(r2_git_repo), "checkout", "-qb", "ideo-new", "ideo-old"], check=True, env=env_git_r2)
        (br_id_dir / "IdeoBacklog.md").write_text(
            "# IDEO — br\n\n> Question: branch race | For: ../SprintBacklog.md | Now: NewerBranch\n\n"
            "## 1. Empathize\nNew.\n\nGate (Empathize → Define): 2026-12-22 — Signed\n",
            encoding="utf-8",
        )
        subprocess.run(["git", "-C", str(r2_git_repo), "add", "."], check=True, env=env_git_r2)
        subprocess.run(["git", "-C", str(r2_git_repo), "commit", "-qm", "new ideo branch"], check=True, env={**env_git_r2, "GIT_COMMITTER_DATE": "2026-12-22T10:00:00Z", "GIT_AUTHOR_DATE": "2026-12-22T10:00:00Z"})
        new_sha = subprocess.run(["git", "-C", str(r2_git_repo), "rev-parse", "ideo-new"], capture_output=True, text=True, check=True, env=env_git_r2).stdout.strip()
        subprocess.run(["git", "-C", str(r2_git_repo), "checkout", "-q", "main"], check=True, env=env_git_r2)

        eng_r2 = BoardMonitorEngine(r2_git_repo)
        snap_r2_warm = eng_r2.get_live_snapshot()
        r2_warm_card = next(x for x in snap_r2_warm["ideos"] if x["id"] == "sprint-01-live/ideo-br")

        # P2 #5: transient nested listdir OSError preserves original branch source (never rewrites to "working copy")
        orig_listdir_r2 = os.listdir
        r2_sp_resolved = str((r2_git_repo / "scrum" / "sprint-01-live").resolve())
        try:
            def flaky_r2_listdir(p):
                if str(pathlib.Path(p).resolve()) == r2_sp_resolved:
                    raise OSError("simulated nested dir lock")
                return orig_listdir_r2(p)
            os.listdir = flaky_r2_listdir  # type: ignore[assignment]
            snap_r2_ld = eng_r2.get_live_snapshot()
        finally:
            os.listdir = orig_listdir_r2  # type: ignore[assignment]
        r2_ld_card = next(x for x in snap_r2_ld["ideos"] if x["id"] == "sprint-01-live/ideo-br")
        check(
            "r2_p2_5_listdir_error_preserves_branch_only_source",
            r2_warm_card["source"].startswith("branch ideo-new @ ")
            and r2_ld_card["stale"] is True
            and r2_ld_card["source"] == r2_warm_card["source"]
            and r2_ld_card["now"] == "NewerBranch",
            "warm=%r ld=%r" % (r2_warm_card, r2_ld_card),
        )
        # Recover clean before testing P2 #6
        _ = eng_r2.get_live_snapshot()

        # P2 #6: transient git ls-tree failure on newest branch must NOT let older branch win (both warm & cold) and must recover on next poll
        eng_r2._git_trees_cache.clear()
        orig_tree_paths = eng_r2._git_tree_paths
        fail_new = True

        def flaky_tree_paths(sha: str, prefix: str):
            if fail_new and sha == new_sha:
                return False, []
            return orig_tree_paths(sha, prefix)

        eng_r2._git_tree_paths = flaky_tree_paths  # type: ignore[method-assign]
        eng_r2._last_fs_token = None  # force re-evaluation on transient git call
        snap_r2_warm_fail = eng_r2.get_live_snapshot()
        warm_fail_card = next(x for x in snap_r2_warm_fail["ideos"] if x["id"] == "sprint-01-live/ideo-br")

        eng_r2_cold = BoardMonitorEngine(r2_git_repo)
        orig_cold_tree = eng_r2_cold._git_tree_paths
        eng_r2_cold._git_tree_paths = (lambda sha, prefix: (False, []) if (fail_new and sha == new_sha) else orig_cold_tree(sha, prefix))  # type: ignore[method-assign]
        snap_r2_cold_fail = eng_r2_cold.get_live_snapshot()
        cold_fail_card = next((x for x in snap_r2_cold_fail["ideos"] if x["id"] == "sprint-01-live/ideo-br"), None)

        fail_new = False
        snap_r2_warm_rec = eng_r2.get_live_snapshot()
        snap_r2_cold_rec = eng_r2_cold.get_live_snapshot()
        warm_rec_card = next(x for x in snap_r2_warm_rec["ideos"] if x["id"] == "sprint-01-live/ideo-br")
        cold_rec_card = next(x for x in snap_r2_cold_rec["ideos"] if x["id"] == "sprint-01-live/ideo-br")
        check(
            "r2_p2_6_lstree_failure_never_lets_older_branch_win_and_recovers",
            snap_r2_warm_fail["stale"] is True
            and warm_fail_card["now"] == "NewerBranch"
            and warm_fail_card["stale"] is True
            and warm_fail_card["source"].startswith("branch ideo-new @ ")
            and snap_r2_cold_fail["stale"] is True
            and (cold_fail_card is None or cold_fail_card["stale"] is True)
            and snap_r2_warm_rec["stale"] is False
            and warm_rec_card["now"] == "NewerBranch"
            and snap_r2_cold_rec["stale"] is False
            and cold_rec_card["now"] == "NewerBranch",
            "wf=%r cf=%r wr=%r cr=%r" % (warm_fail_card, cold_fail_card, warm_rec_card, cold_rec_card),
        )

        # Sprint 55 (PBI-155) P1-2: checkbox Gate HOW_CLOSE_ANCHOR_RE & Sprint/IDEO WatcherSnapshotState partial-write & recovery
        check(
            "s55_p1_2_how_close_anchor_closed_vs_truncated",
            bool(HOW_CLOSE_ANCHOR_RE.match("- [x] Gate (How → Increment)"))
            and bool(HOW_CLOSE_ANCHOR_RE.match("- [ ] Gate (How → Increment)"))
            and bool(HOW_CLOSE_ANCHOR_RE.match("- [X] **Gate (How → Increment)**"))
            and bool(HOW_CLOSE_ANCHOR_RE.match("- [x] **Gate (How → Increment):** local | no push"))
            and _is_how_close_anchor("- [x] Gate (How → Increment)")
            and _is_how_close_anchor("- [ ] Gate (How → Increment)")
            and not HOW_CLOSE_ANCHOR_RE.match("- [x] Gate (How → Incre")
            and not HOW_CLOSE_ANCHOR_RE.match("- [x] Gate (How → Increment):")
            and not HOW_CLOSE_ANCHOR_RE.match("- [x] Gate (How → Increment) — ")
            and not HOW_CLOSE_ANCHOR_RE.match("- [x] **Gate (How → Increment):**")
            and not _is_how_close_anchor("- [x] Gate (How → Incre")
            and not _is_how_close_anchor("- [x] Gate (How → Increment):")
            and not _is_how_close_anchor("- [x] Gate (How → Increment) — ")
            and not _is_how_close_anchor("- [x] Gate (How → Increment) — Pen"),
            "HOW_CLOSE_ANCHOR_RE / _is_how_close_anchor checkbox closure check failed",
        )

        s55_proj = tmp / "s55_checkbox_watcher"
        (s55_proj / "scrum" / "sprint-55-live").mkdir(parents=True)
        (s55_proj / "scrum" / "ideo-55-live").mkdir(parents=True)
        (s55_proj / "scrum" / "ProductBacklog.md").write_text(_sample_pb("S55PB"), encoding="utf-8")
        s55_sp_f = s55_proj / "scrum" / "sprint-55-live" / "SprintBacklog.md"
        s55_id_f = s55_proj / "scrum" / "ideo-55-live" / "IdeoBacklog.md"

        s55_sp_head = (
            "# Sprint Backlog — Sprint 55 (live)\n\n"
            "> Started: 2026-12-30 | Branch: sprint-55-live\n> Now: Increment\n> Waiting for PO: None\n\n"
            "## 1. Why\n### 1.1 Sprint Goal\n| Commitment | Clear gates. |\n| --- | --- |\n\n"
            "- [x] Gate (Why → What)\n\n"
            "## 2. What\n### 2.2 Refinement\nSelected PBIs: PBI-1\n\n"
            "- [x] Gate (What → How)\n\n"
            "## 3. How\n\n"
            "| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n"
            "| ✓ | (PBI-1) Slice 1 | Template |\n"
            "| | (PBI-1) Slice 2 | Parser |\n"
        )
        s55_sp_f.write_text(
            s55_sp_head
            + "- [x] Gate (How → Increment)\n\n"
            + "## 4. Increment\n\n- [ ] Gate (Increment → Test)\n\n"
            + "## 5. Test\n\n- [ ] Gate (Test → Close)\n",
            encoding="utf-8",
        )
        s55_id_head = (
            "# IDEO Backlog — live\n\n"
            "> Opened: 2026-12-30 | Question: Checkbox watcher? | For: ../ProductBacklog.md\n"
            "> Now: Define\n> Waiting for PO: None\n\n"
            "## 1. Empathize\nNotes.\n\n- [x] Gate (Empathize → Define)\n\n"
        )
        s55_id_f.write_text(
            s55_id_head + "## 2. Define\nNotes.\n\n- [ ] Gate (Define → Ideate)\n",
            encoding="utf-8",
        )

        eng_s55 = BoardMonitorEngine(s55_proj)
        snap_s55_0 = eng_s55.get_live_snapshot()
        sp0 = next(x for x in snap_s55_0["sprints"] if x["id"] == "sprint-55-live")
        id0 = next(x for x in snap_s55_0["ideos"] if x["id"] == "ideo-55-live")
        check(
            "s55_p1_2_bare_checkbox_clears_stale_initially",
            sp0["stale"] is False
            and [g["signed"] for g in sp0["gates"]] == [True, True, True, False, False]
            and all(g["text"] == "" for g in sp0["gates"])
            and len(sp0["blocks"]) == 2
            and id0["stale"] is False
            and [g["signed"] for g in id0["gates"]] == [True, False]
            and all(g["text"] == "" for g in id0["gates"]),
            "sp0=%r id0=%r" % (sp0, id0),
        )

        # Sprint truncated Gate (How → Incre (no ## 4.) holds stale & preserves prior blocks/gates
        s55_sp_f.write_text(s55_sp_head + "- [x] Gate (How → Incre", encoding="utf-8")
        snap_s55_sp_trunc = eng_s55.get_live_snapshot()
        sp_trunc = next(x for x in snap_s55_sp_trunc["sprints"] if x["id"] == "sprint-55-live")
        check(
            "s55_p1_2_sprint_truncated_how_gate_holds_stale",
            sp_trunc["stale"] is True
            and len(sp_trunc["blocks"]) == 2
            and [g["signed"] for g in sp_trunc["gates"]] == [True, True, True, False, False],
            str(sp_trunc),
        )

        # Sprint dangling separator on Gate (How → Increment): holds stale
        s55_sp_f.write_text(s55_sp_head + "- [x] Gate (How → Increment):", encoding="utf-8")
        snap_s55_sp_dang = eng_s55.get_live_snapshot()
        sp_dang = next(x for x in snap_s55_sp_dang["sprints"] if x["id"] == "sprint-55-live")
        check(
            "s55_p1_2_sprint_dangling_sep_how_gate_holds_stale",
            sp_dang["stale"] is True and len(sp_dang["blocks"]) == 2,
            str(sp_dang),
        )

        # Sprint trailing truncated Gate / Pen prefix after ## 5. Test holds stale
        s55_sp_f.write_text(
            s55_sp_head
            + "- [x] Gate (How → Increment)\n\n## 4. Increment\n\n- [x] Gate (Increment → Test)\n\n"
            + "## 5. Test\n\n- [ ] Gate (Test → Clo",
            encoding="utf-8",
        )
        sp_tail_trunc = next(x for x in eng_s55.get_live_snapshot()["sprints"] if x["id"] == "sprint-55-live")
        s55_sp_f.write_text(
            s55_sp_head
            + "- [x] Gate (How → Increment)\n\n## 4. Increment\n\n- [x] Gate (Increment → Test)\n\n"
            + "## 5. Test\n\n- [x] Gate (Test → Close) — Pen",
            encoding="utf-8",
        )
        sp_tail_pen = next(x for x in eng_s55.get_live_snapshot()["sprints"] if x["id"] == "sprint-55-live")
        check(
            "s55_p1_2_sprint_trailing_trunc_and_pen_hold_stale",
            sp_tail_trunc["stale"] is True
            and sp_tail_pen["stale"] is True
            and sp_tail_pen["gates"][3]["signed"] is False,
            "trunc=%r pen=%r" % (sp_tail_trunc, sp_tail_pen),
        )

        # Sprint clean recovery with bare checkbox Gate (Increment → Test) checked
        s55_sp_f.write_text(
            s55_sp_head
            + "- [x] Gate (How → Increment)\n\n## 4. Increment\n\n- [x] Gate (Increment → Test)\n\n"
            + "## 5. Test\n\n- [ ] Gate (Test → Close)\n",
            encoding="utf-8",
        )
        sp_rec = next(x for x in eng_s55.get_live_snapshot()["sprints"] if x["id"] == "sprint-55-live")
        check(
            "s55_p1_2_sprint_bare_checkbox_recovers",
            sp_rec["stale"] is False
            and [g["signed"] for g in sp_rec["gates"]] == [True, True, True, True, False],
            str(sp_rec),
        )

        # IDEO truncated Gate, final-mode body without Gate, dangling sep, and Pen prefix all hold stale; bare checkbox recovers
        s55_id_f.write_text(s55_id_head + "## 2. Define\nNotes.\n\n- [ ] Gate (Define → Ide", encoding="utf-8")
        id_trunc = next(x for x in eng_s55.get_live_snapshot()["ideos"] if x["id"] == "ideo-55-live")
        s55_id_f.write_text(s55_id_head + "## 2. Define\nCompleted notes without gate yet.\n", encoding="utf-8")
        id_nogate = next(x for x in eng_s55.get_live_snapshot()["ideos"] if x["id"] == "ideo-55-live")
        s55_id_f.write_text(s55_id_head + "## 2. Define\nCompleted notes.\n\n- [x] Gate (Define → Ideate) — ", encoding="utf-8")
        id_dang = next(x for x in eng_s55.get_live_snapshot()["ideos"] if x["id"] == "ideo-55-live")
        s55_id_f.write_text(s55_id_head + "## 2. Define\nCompleted notes.\n\n- [x] Gate (Define → Ideate): Pen", encoding="utf-8")
        id_pen = next(x for x in eng_s55.get_live_snapshot()["ideos"] if x["id"] == "ideo-55-live")
        check(
            "s55_p1_2_ideo_partial_writes_hold_stale",
            id_trunc["stale"] is True
            and id_nogate["stale"] is True
            and id_dang["stale"] is True
            and id_pen["stale"] is True
            and [g["signed"] for g in id_pen["gates"]] == [True, False],
            "trunc=%r nogate=%r dang=%r pen=%r" % (id_trunc, id_nogate, id_dang, id_pen),
        )

        s55_id_f.write_text(s55_id_head + "## 2. Define\nCompleted notes.\n\n- [x] Gate (Define → Ideate)\n", encoding="utf-8")
        id_rec = next(x for x in eng_s55.get_live_snapshot()["ideos"] if x["id"] == "ideo-55-live")
        check(
            "s55_p1_2_ideo_bare_checkbox_recovers",
            id_rec["stale"] is False
            and [g["signed"] for g in id_rec["gates"]] == [True, True]
            and id_rec["gates"][1]["next"] == "Ideate"
            and id_rec["gates"][1]["text"] == "",
            str(id_rec),
        )

        # Sprint 56 (PBI-160 P0-1/P0-2/P0-3 + P1-1/P1-2): S1 unnumbered WatcherSnapshotState, ## How Might We / ## How-to guard, Chinese ## 如何做/## 增量/## 5. 增量, ## 2. Refinement & emptyPlaceholder
        check(
            "s56_p0_1_how_and_increment_anchors",
            bool(HOW_SECTION_RE.match("## How"))
            and bool(HOW_SECTION_RE.match("## How — Plan"))
            and bool(HOW_SECTION_RE.match("## How / 方案"))
            and bool(HOW_SECTION_RE.match("## 3. How"))
            and bool(HOW_SECTION_RE.match("## 如何做"))
            and bool(HOW_SECTION_RE.match("## 方案"))
            and bool(HOW_SECTION_RE.match("## 4. 如何做"))
            and not HOW_SECTION_RE.match("## How Might We")
            and not HOW_SECTION_RE.match("## How-to")
            and not HOW_SECTION_RE.match("## How-to Guide")
            and not HOW_SECTION_RE.match("## 3. What")
            and not HOW_SECTION_RE.match("## 3. How Might We")
            and not HOW_SECTION_RE.match("## 3. How-to")
            and bool(HOW_CLOSE_ANCHOR_RE.match("## Increment"))
            and bool(HOW_CLOSE_ANCHOR_RE.match("## 4. Increment"))
            and bool(HOW_CLOSE_ANCHOR_RE.match("## 5. Increment"))
            and bool(HOW_CLOSE_ANCHOR_RE.match("## 增量"))
            and bool(HOW_CLOSE_ANCHOR_RE.match("## 增量：自检"))
            and bool(HOW_CLOSE_ANCHOR_RE.match("## 5. 增量"))
            and not HOW_CLOSE_ANCHOR_RE.match("## 4. How")
            and not HOW_CLOSE_ANCHOR_RE.match("## 4. 如何做")
            and not HOW_CLOSE_ANCHOR_RE.match("## 4. 方案")
            and _is_how_close_anchor("## Increment")
            and _is_how_close_anchor("## 增量")
            and _is_how_close_anchor("## 5. 增量")
            and not _is_how_close_anchor("## 4. How")
            and not _is_how_close_anchor("## 4. 如何做")
            and not _is_how_close_anchor("## Incremental notes")
            and not _is_how_close_anchor("## Increment-based")
            and bool(REFINEMENT_SECTION_RE.match("## 2. Refinement"))
            and bool(REFINEMENT_SECTION_RE.match("## 2. 精化")),
            "Sprint 56 P0-1/P1-1/P1-2 HOW/INCREMENT/REFINEMENT regex check failed",
        )
        s56_proj = tmp / "s56_unnumbered_watcher"
        (s56_proj / "scrum" / "sprint-56-s1").mkdir(parents=True)
        (s56_proj / "scrum" / "ProductBacklog.md").write_text(_sample_pb("S56PB"), encoding="utf-8")
        s56_sp_f = s56_proj / "scrum" / "sprint-56-s1" / "SprintBacklog.md"
        s56_full = (
            "# Sprint Backlog — Sprint 56 (s1)\n\n"
            "> Started: 2026-12-30 | Branch: sprint-56-s1\n> Now: Increment\n> Waiting for PO: None\n\n"
            "## Why\n### Sprint Goal\n| Commitment | Unnumbered flow. |\n| --- | --- |\n\n"
            "## Refinement\n\n- [x] Gate (Refinement → What)\n\n"
            "## What\n### Map\nSelected PBIs: PBI-1\n### HMW\n\n- [x] Gate (What → How)\n\n"
            "## How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n"
            "| ✓ | (PBI-1) S1 slice | Ship S1 |\n\n"
            "- [x] Gate (How → Increment)\n\n"
            "## Increment\n\n- [ ] Gate (Increment → Test)\n\n"
            "## Test\n\n- [ ] Gate (Test → Close)\n"
        )
        s56_sp_f.write_text("", encoding="utf-8")
        eng_s56 = BoardMonitorEngine(s56_proj)
        snap_s56_empty = eng_s56.get_live_snapshot()
        sp56_empty = next(x for x in snap_s56_empty["sprints"] if x["id"] == "sprint-56-s1")
        check(
            "s56_p0_3_empty_placeholder_defaults_refinement_what",
            sp56_empty["stale"] is True
            and [g["id"] for g in sp56_empty["gates"]]
            == ["refinement-what", "what-how", "how-increment", "increment-test", "test-close"],
            str(sp56_empty),
        )
        s56_sp_f.write_text(s56_full, encoding="utf-8")
        sp56_ok = next(x for x in eng_s56.get_live_snapshot()["sprints"] if x["id"] == "sprint-56-s1")
        check(
            "s56_unnumbered_initial_clean",
            sp56_ok["stale"] is False
            and sp56_ok["items"] == ["PBI-1"]
            and len(sp56_ok["blocks"]) == 1
            and [g["id"] for g in sp56_ok["gates"]]
            == ["refinement-what", "what-how", "how-increment", "increment-test", "test-close"]
            and [g["signed"] for g in sp56_ok["gates"]] == [True, True, True, False, False],
            str(sp56_ok),
        )
        s56_sp_f.write_text(
            "# Sprint Backlog — Sprint 56 (s1)\n\n## Why\n## Refinement\n## What\n## How Might We\n\n"
            "## How\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | (PBI-1) Partial | Writing |\n",
            encoding="utf-8",
        )
        sp56_unclosed = next(x for x in eng_s56.get_live_snapshot()["sprints"] if x["id"] == "sprint-56-s1")
        check(
            "s56_unnumbered_unclosed_how_holds_stale",
            sp56_unclosed["stale"] is True and len(sp56_unclosed["blocks"]) == 1 and "anchor missing" in sp56_unclosed["staleReason"],
            str(sp56_unclosed),
        )
        s56_sp_f.write_text(s56_full.replace("- [ ] Gate (Increment → Test)", "- [x] Gate (Increment → Test)"), encoding="utf-8")
        sp56_rec = next(x for x in eng_s56.get_live_snapshot()["sprints"] if x["id"] == "sprint-56-s1")
        check(
            "s56_unnumbered_recovers_cleanly",
            sp56_rec["stale"] is False and [g["signed"] for g in sp56_rec["gates"]] == [True, True, True, True, False],
            str(sp56_rec),
        )
        # P1-1 live WatcherSnapshotState: unnumbered Chinese ## 如何做 closed solely by ## 增量 (and 6-ch ## 4. 如何做 closed by ## 5. 增量) must NOT stick in stale=True
        for zh_tag, how_hdr, inc_hdr in (("zh_unnumbered", "## 如何做", "## 增量"), ("zh_6ch", "## 4. 如何做", "## 5. 增量")):
            s56_sp_f.write_text(
                "# Sprint Backlog — Sprint 56 (zh)\n\n> Started: 2026-12-30 | Branch: sprint-56-s1\n> Now: 施工\n> Waiting for PO: None\n\n"
                "## Why\n### 冲刺目标\n| 承诺 | 中文无序号看板不卡护快照。 |\n| --- | --- |\n\n"
                "## 2. 精化\n选中条目：PBI-1\n\n- [x] 阶段门（Refinement → What）\n\n"
                "## 做什么\n\n- [x] 阶段门（What → How）\n\n"
                + how_hdr + "\n\n| 完成 | 切片 | 行动计划 |\n| :---: | --- | --- |\n| ✓ | (PBI-1) 中文切片 | 闭环 |\n\n"
                + inc_hdr + "\n\n- [ ] 阶段门（Increment → Test）\n\n## 测试\n\n- [ ] 阶段门（Test → Close）\n",
                encoding="utf-8",
            )
            sp56_zh_live = next(x for x in eng_s56.get_live_snapshot()["sprints"] if x["id"] == "sprint-56-s1")
            check(
                "s56_p1_1_watcher_" + zh_tag + "_clears_stale",
                sp56_zh_live["stale"] is False
                and sp56_zh_live["items"] == ["PBI-1"]
                and len(sp56_zh_live["blocks"]) == 1,
                str(sp56_zh_live),
            )

        # Sprint 57 (PBI-164): unnumbered ProductBacklog.md & IdeoBacklog.md WatcherSnapshotState + Architecture map + Chinese Ch3 parity
        check(
            "s57_arch_and_ch3_regex_bounds",
            bool(ARCHITECTURE_HEADING_RE.match("### Architecture"))
            and bool(ARCHITECTURE_HEADING_RE.match("## 架构"))
            and bool(ARCHITECTURE_HEADING_RE.match("### 架构：总览"))
            and bool(ARCHITECTURE_HEADING_RE.match("### Architecture: Flow"))
            and bool(ARCHITECTURE_HEADING_RE.match("### Architecture ###"))
            and bool(ARCHITECTURE_HEADING_RE.match("### 2.2 Architecture"))
            and bool(ARCHITECTURE_HEADING_RE.match("## 2.2 架构"))
            and not ARCHITECTURE_HEADING_RE.match("### Architectural notes")
            and not ARCHITECTURE_HEADING_RE.match("### Architecture Decision Record")
            and not ARCHITECTURE_HEADING_RE.match("### 架构说明")
            and not ARCHITECTURE_HEADING_RE.match("### 架构 原则讨论")
            and not ARCHITECTURE_HEADING_RE.match("### PBI-5: Architecture")
            and bool(CHAPTER3_HEADING_RE.match("## Product Backlog Items"))
            and bool(CHAPTER3_HEADING_RE.match("## Product Backlog Items (Active)"))
            and bool(CHAPTER3_HEADING_RE.match("## Backlog Items"))
            and bool(CHAPTER3_HEADING_RE.match("## 产品待办"))
            and bool(CHAPTER3_HEADING_RE.match("## 产品待办事项"))
            and bool(CHAPTER3_HEADING_RE.match("## 待办"))
            and bool(CHAPTER3_HEADING_RE.match("## 待办/事项"))
            and bool(CHAPTER3_HEADING_RE.match("## 待办事项：高优"))
            and bool(CHAPTER3_HEADING_RE.match("## 产品日志条目"))
            and not CHAPTER3_HEADING_RE.match("# 产品待办 — 甲乙")
            and not CHAPTER3_HEADING_RE.match("## 待办状态说明")
            and not CHAPTER3_HEADING_RE.match("## 待办 说明")
            and not CHAPTER3_HEADING_RE.match("## Backlog Items Policy")
            and not CHAPTER3_HEADING_RE.match("## Product Backlog Items Notes"),
            "Sprint 57 ARCHITECTURE_HEADING_RE / CHAPTER3_HEADING_RE boundary check failed",
        )
        check(
            "s57_pb_heading_and_past_ch1_regex_bounds",
            bool(PB_PRODUCT_HEADING_RE.match("## Product"))
            and bool(PB_PRODUCT_HEADING_RE.match("### Product ###"))
            and bool(PB_PRODUCT_HEADING_RE.match("### 1.1、产品"))
            and bool(PB_PRODUCT_HEADING_RE.match("### 1.1：产品"))
            and not PB_PRODUCT_HEADING_RE.match("## Product Overview")
            and not PB_PRODUCT_HEADING_RE.match("### Product Vision")
            and not PB_PRODUCT_HEADING_RE.match("### 产品 目标")
            and not PB_PRODUCT_HEADING_RE.match("## 产品 待办")
            and not PB_PRODUCT_HEADING_RE.match("## 产品 日志")
            and bool(PB_GOAL_HEADING_RE.match("### Product Goal"))
            and bool(PB_GOAL_HEADING_RE.match("### 1.2：产品目标"))
            and bool(PB_GOAL_HEADING_RE.match("### 1.2、产品目标"))
            and not PB_GOAL_HEADING_RE.match("### Product Goal History")
            and bool(_PB_PAST_CH1_RE.match("## 待办/事项"))
            and bool(_PB_PAST_CH1_RE.match("## Context ###"))
            and not _PB_PAST_CH1_RE.match("## Architecture Decision Record")
            and not _PB_PAST_CH1_RE.match("## Backlog Items Notes")
            and not _PB_PAST_CH1_RE.match("## 架构 原则讨论")
            and not _PB_PAST_CH1_RE.match("## 待办 说明"),
            "Sprint 57 PB_PRODUCT_HEADING_RE / PB_GOAL_HEADING_RE / _PB_PAST_CH1_RE boundary check failed",
        )
        s57_proj = tmp / "s57_unnumbered_pb_ideo"
        (s57_proj / "scrum" / "ideo-unnum").mkdir(parents=True)
        s57_pb_f = s57_proj / "scrum" / "ProductBacklog.md"
        s57_id_f = s57_proj / "scrum" / "ideo-unnum" / "IdeoBacklog.md"
        s57_pb_en = (
            "# Product Backlog — UnnumApp\n\n"
            "## Product\n\n### Product\n\n| Commitment | UnnumApp — unified unnumbered log test. |\n| --- | --- |\n\n"
            "### Product Goal\n\n| Commitment | Zero stale refreshes on unnumbered logs. |\n| --- | --- |\n\n"
            "### Definition of Done\n\n**Output Done**\n\n| Guardrail | Standard |\n| --- | --- |\n| Parity | Checks pass |\n\n"
            "## Context\n\n### Stakeholders\n\n| Who | What they want | When to summon |\n| --- | --- | --- |\n\n"
            "### Architecture\n\n```mermaid\nflowchart TD\n"
            '    A["① Write log"] --> B["② Refresh board"] --> C["③ Verify stops"]\n'
            "```\n\n"
            "## Product Backlog Items\n\n"
            "### PBI-1: Unnumbered Product\n\n- **Status**: next\n- **Size**: S\n"
        )
        s57_id_unnum = (
            "# IDEO Backlog — unnum\n\n"
            "> Opened: 2026-12-30 | Question: Unnumbered IDEO refresh works? | For: ../ProductBacklog.md | Owner: PO\n"
            "> Now: Define\n> Waiting for PO: None\n\n"
            "## Empathize\n\nObserved friction.\n\n- [x] Gate (Empathize → Define)\n\n"
            "## Define\n\n### Point of View\n\n| User | Need | Insight |\n| --- | --- |\n\n"
            "### How Might We\n\n| # | How Might We |\n| --- | --- |\n\n"
            "- [ ] Gate (Define → <Next mode or Close>)\n\n"
            "## Ideate\n\n### Proposal\n\n- [ ] Gate (Ideate → <Next mode or Close>)\n\n"
            "## Prototype\n\n- [ ] Gate (Prototype → <Next mode or Close>)\n\n"
            "## Test\n\n- [ ] Gate (Test → <Next mode or Close>)\n"
        )
        s57_pb_f.write_text(s57_pb_en, encoding="utf-8")
        s57_id_f.write_text(s57_id_unnum, encoding="utf-8")
        eng_s57 = BoardMonitorEngine(s57_proj)
        snap_s57_1 = eng_s57.get_live_snapshot()
        check(
            "s57_unnumbered_pb_and_ideo_initial_clean",
            snap_s57_1["stale"] is False
            and snap_s57_1["product"]["name"] == "UnnumApp"
            and [m["text"] for m in snap_s57_1["product"]["map"]] == ["Write log", "Refresh board", "Verify stops"]
            and len(snap_s57_1["items"]) == 1
            and len(snap_s57_1["ideos"]) == 1
            and snap_s57_1["ideos"][0]["stale"] is False
            and [g["signed"] for g in snap_s57_1["ideos"][0]["gates"]] == [True, False, False, False, False],
            str(snap_s57_1),
        )
        # Second refresh after a harmless edit MUST NOT stick in stale=True (guards against 1.1/1.2 hardcoding)
        s57_pb_f.write_text(s57_pb_en + "\n### PBI-2: Second item\n\n- **Status**: later\n- **Size**: XS\n", encoding="utf-8")
        snap_s57_2 = eng_s57.get_live_snapshot()
        check(
            "s57_unnumbered_pb_second_refresh_clears_stale",
            snap_s57_2["stale"] is False and len(snap_s57_2["items"]) == 2,
            str(snap_s57_2),
        )
        # Unclosed ### Product Goal table holds stale=True and preserves prior items
        s57_pb_f.write_text(
            "# Product Backlog — UnnumApp\n\n## Product\n\n### Product\n| Commitment | UnnumApp — unified. |\n| --- | --- |\n\n"
            "### Product Goal\n| Commitment | Half written goal\n\n## Product Backlog Items\n\n### PBI-1: X\n- **Status**: next\n",
            encoding="utf-8",
        )
        snap_s57_unclosed = eng_s57.get_live_snapshot()
        check(
            "s57_unnumbered_pb_unclosed_goal_holds_stale",
            snap_s57_unclosed["stale"] is True and len(snap_s57_unclosed["items"]) == 2,
            str(snap_s57_unclosed),
        )
        # Unnumbered Chinese ProductBacklog (## 产品 -> ### 产品, ### 架构, ## 产品待办) recovers cleanly
        s57_pb_f.write_text(
            "# 产品日志 — 中文无号\n\n## 产品\n\n### 产品\n| 承诺 | 中文无号——看板零退化。 |\n| --- | --- |\n\n"
            "### 产品目标\n| 承诺 | 无序号架构与待办全命中。 |\n| --- | --- |\n\n"
            "## 背景\n\n### 架构\n\n```mermaid\nflowchart TD\n"
            '    A["① 立项"] --> B["② 交付"]\n```\n\n'
            "## 产品待办\n\n### PBI-7：中文卡片\n\n- **状态**：待选\n- **规模**：S\n",
            encoding="utf-8",
        )
        snap_s57_zh = eng_s57.get_live_snapshot()
        check(
            "s57_unnumbered_zh_pb_recovers_with_map_and_items",
            snap_s57_zh["stale"] is False
            and snap_s57_zh["product"]["name"] == "中文无号"
            and [m["text"] for m in snap_s57_zh["product"]["map"]] == ["立项", "交付"]
            and [x["id"] for x in snap_s57_zh["items"]] == ["PBI-7"],
            str(snap_s57_zh),
        )
        # Goal-only unnumbered PB (## Product container -> ### Product Goal, no ### Product) must NOT falsely stall
        s57_goal_proj = tmp / "s57_goal_only"
        (s57_goal_proj / "scrum").mkdir(parents=True)
        s57_goal_f = s57_goal_proj / "scrum" / "ProductBacklog.md"
        s57_goal_doc = (
            "# Product Backlog — GoalOnly\n\n## Product\n\n"
            "### Product Goal\n\n| Commitment | Pure goal log loads cleanly. |\n| --- | --- |\n\n"
            "## 待办事项\n\n### PBI-1: Only goal\n\n- **Status**: next\n"
        )
        s57_goal_f.write_text(s57_goal_doc, encoding="utf-8")
        eng_s57_goal = BoardMonitorEngine(s57_goal_proj)
        snap_g1 = eng_s57_goal.get_live_snapshot()
        s57_goal_f.write_text(s57_goal_doc + "\n### PBI-2: Second\n\n- **Status**: next\n", encoding="utf-8")
        snap_g2 = eng_s57_goal.get_live_snapshot()
        check(
            "s57_goal_only_unnumbered_pb_never_false_stale",
            snap_g1["stale"] is False and snap_g2["stale"] is False and len(snap_g2["items"]) == 2,
            str((snap_g1, snap_g2)),
        )
        # Unnumbered IDEO partial write (truncated before final Gate) holds stale=True then recovers
        s57_id_f.write_text(
            "# IDEO Backlog — unnum\n\n"
            "> Opened: 2026-12-30 | Question: Unnumbered IDEO refresh works? | For: ../ProductBacklog.md | Owner: PO\n"
            "> Now: Define\n\n"
            "## Empathize\n\nObserved friction.\n\n- [x] Gate (Empathize → Define)\n\n"
            "## Define\n\nHalf written without gate yet...\n",
            encoding="utf-8",
        )
        snap_id_stale = eng_s57.get_live_snapshot()["ideos"][0]
        s57_id_f.write_text(s57_id_unnum.replace("- [ ] Gate (Define → <Next mode or Close>)", "- [x] Gate (Define → Ideate)"), encoding="utf-8")
        snap_id_rec = eng_s57.get_live_snapshot()["ideos"][0]
        check(
            "s57_unnumbered_ideo_partial_write_holds_and_recovers",
            snap_id_stale["stale"] is True
            and snap_id_rec["stale"] is False
            and [g["signed"] for g in snap_id_rec["gates"]] == [True, True, False, False, False],
            str((snap_id_stale, snap_id_rec)),
        )
        # Reordered H3 under ## Product (Goal/Summary before ### Product), prose decoys, unclosed ### Product / flat ## Product, and legacy 1.1、/1.2：
        s57_reord_proj = tmp / "s57_reordered_and_decoys"
        (s57_reord_proj / "scrum").mkdir(parents=True)
        s57_reord_f = s57_reord_proj / "scrum" / "ProductBacklog.md"
        s57_reord_doc = (
            "# Product Backlog — ReordApp\n\n"
            "## Product Overview\n\nProse intro without table.\n\n"
            "### Product Vision\n\nLong-term notes.\n\n"
            "### Product Goal History\n\nPrevious goals.\n\n"
            "## Product\n\n"
            "### Summary\n\nShort summary before Product.\n\n"
            "### Product Goal\n\n| Commitment | Reordered goal first. |\n| --- | --- |\n\n"
            "### Product\n\n| Commitment | ReordApp — product after goal. |\n| --- | --- |\n\n"
            "## Context\n\n"
            "### Architecture Decision Record\n\n```mermaid\nflowchart TD\n    X[\"Fake A\"] --> Y[\"Fake B\"]\n```\n\n"
            "### Architecture: Flow\n\n```mermaid\nflowchart TD\n    A[\"① Real Start\"] --> B[\"② Real End\"]\n```\n\n"
            "## Backlog Items Policy\n\nPolicy prose with no items.\n\n"
            "## Product Backlog Items Notes\n\nNotes prose with no items.\n\n"
            "## Product Backlog Items (Active)\n\n"
            "### PBI-10: Real Item\n\n- **Status**: next\n- **Size**: S\n"
        )
        s57_reord_f.write_text(s57_reord_doc, encoding="utf-8")
        eng_s57_reord = BoardMonitorEngine(s57_reord_proj)
        snap_r1 = eng_s57_reord.get_live_snapshot()
        s57_reord_f.write_text(s57_reord_doc + "\n### PBI-11: Second Real\n\n- **Status**: later\n", encoding="utf-8")
        snap_r2 = eng_s57_reord.get_live_snapshot()
        check(
            "s57_reordered_h3_and_prose_decoys_never_poison_or_stale",
            snap_r1["stale"] is False
            and snap_r2["stale"] is False
            and [m["text"] for m in snap_r1["product"]["map"]] == ["Real Start", "Real End"]
            and [x["id"] for x in snap_r2["items"]] == ["PBI-10", "PBI-11"],
            str((snap_r1, snap_r2)),
        )
        # Unclosed ### Product after ### Product Goal must be caught on FIRST load AND refresh
        s57_uncl_proj = tmp / "s57_reordered_unclosed"
        (s57_uncl_proj / "scrum").mkdir(parents=True)
        s57_uncl_f = s57_uncl_proj / "scrum" / "ProductBacklog.md"
        s57_uncl_f.write_text(
            "# Product Backlog — ReordUnclosed\n\n## Product\n\n"
            "### Product Goal\n| Commitment | Goal ok. |\n| --- | --- |\n\n"
            "### Product\n| Commitment | Half written product without sep\n\n"
            "## 待办/事项\n\n### PBI-1: X\n- **Status**: next\n",
            encoding="utf-8",
        )
        eng_s57_uncl = BoardMonitorEngine(s57_uncl_proj)
        snap_u1 = eng_s57_uncl.get_live_snapshot()
        # Flat unclosed ## Product table directly before ### Product Goal must also be caught
        s57_uncl_f.write_text(
            "# Product Backlog — FlatUnclosed\n\n## Product\n| Commitment | Flat half written\n\n"
            "### Product Goal\n| Commitment | Goal ok. |\n| --- | --- |\n\n"
            "## 待办/事项\n\n### PBI-1: X\n- **Status**: next\n",
            encoding="utf-8",
        )
        snap_u2 = eng_s57_uncl.get_live_snapshot()
        # Legacy CJK 1.1、产品 + 1.2：产品目标 recovers cleanly across two refreshes
        s57_leg_doc = (
            "# 产品日志 — 旧标点\n\n## 1、产品\n\n### 1.1、产品\n| 承诺 | 旧标点产品。 |\n| --- | --- |\n\n"
            "### 1.2：产品目标\n| 承诺 | 旧标点目标。 |\n| --- | --- |\n\n"
            "## 待办/事项\n\n### PBI-1：条目一\n- **状态**：待选\n"
        )
        s57_uncl_f.write_text(s57_leg_doc, encoding="utf-8")
        snap_l1 = eng_s57_uncl.get_live_snapshot()
        s57_uncl_f.write_text(s57_leg_doc + "\n### PBI-2：条目二\n- **状态**：待选\n", encoding="utf-8")
        snap_l2 = eng_s57_uncl.get_live_snapshot()
        check(
            "s57_unclosed_reordered_or_flat_product_caught_and_legacy_punct_recovers",
            snap_u1["stale"] is True
            and snap_u2["stale"] is True
            and snap_l1["stale"] is False
            and snap_l2["stale"] is False
            and [x["id"] for x in snap_l2["items"]] == ["PBI-1", "PBI-2"],
            str((snap_u1["stale"], snap_u2["stale"], snap_l1["stale"], snap_l2["stale"], len(snap_l2["items"]))),
        )

    print(
        json.dumps(
            {"selftest": "ok" if not failures else "FAILED", "cases": cases, "failures": failures},
            ensure_ascii=False,
            indent=1,
        )
    )
    return 0 if not failures else 1


# ---------------------------------------------------------------- CLI entrypoint

def _resolve_port(cli_port: int | None) -> int:
    if cli_port is not None:
        port = cli_port
    else:
        raw_env = (os.environ.get("PORT") or "").strip()
        if raw_env:
            try:
                port = int(raw_env)
            except ValueError as e:
                raise ValueError("invalid PORT=%r (expected integer 0..65535)" % raw_env) from e
        else:
            port = 8765
    if not (0 <= port <= 65535):
        raise ValueError("port %d out of range (expected 0..65535)" % port)
    return port


def main(argv: list[str] | None = None) -> int:
    args_list = sys.argv[1:] if argv is None else argv
    if args_list == ["--selftest"]:
        return selftest()

    ap = argparse.ArgumentParser(description="Local read-only auto-updating ScrumBoard HTTP service.")
    ap.add_argument("--project", default=".", help="Repository or project root directory (default: .)")
    ap.add_argument("--host", default="127.0.0.1", help="Bind address (default: 127.0.0.1)")
    ap.add_argument("--port", type=int, default=None, help="Bind port (default: $PORT or 8765; 0 for ephemeral)")
    ap.add_argument("--template", default=str(DEFAULT_TEMPLATE), help="Path to scrum-board-template.html")
    ap.add_argument("--track", default=None, help="Target track for --write-static (default: .)")
    ap.add_argument("--dump-json", "--once", action="store_true", dest="dump_json", help="Print live board JSON and exit")
    ap.add_argument(
        "--write-static",
        nargs="?",
        const="",
        default=None,
        metavar="OUT_HTML",
        help="Write static offline ScrumBoard.html (default: <project>[/<track>]/scrum/ScrumBoard.html) and exit",
    )
    ap.add_argument("--selftest", action="store_true", help="Run deterministic self-tests and exit")
    a = ap.parse_args(args_list)

    if a.selftest:
        return selftest()

    project_root = pathlib.Path(a.project).resolve()
    template_path = pathlib.Path(a.template).resolve()
    engine = BoardMonitorEngine(project_root, template_path=template_path)

    if a.dump_json:
        snap = engine.get_live_snapshot()
        sys.stdout.write(json.dumps(snap, ensure_ascii=False, indent=1) + "\n")
        return 0

    if a.write_static is not None:
        if a.track is None:
            req_track = "."
        else:
            norm_t = normalize_track_arg(a.track)
            if norm_t is None:
                sys.stderr.write("error: invalid --track path %r\n" % (a.track,))
                return 1
            req_track = norm_t
        try:
            tpl_text = template_path.read_text(encoding="utf-8")
            static_data = engine.build_static_data(track=req_track)
            html = inject_template(static_data, tpl_text, indent=1)
            if a.write_static:
                out_path = pathlib.Path(a.write_static)
            else:
                scrum_parts = ("scrum",) if req_track == "." else (*req_track.split("/"), "scrum")
                _, sec_err = inspect_workspace_path(project_root, scrum_parts, expect_dir=True)
                if sec_err:
                    raise ValueError(sec_err)
                out_path = project_root.joinpath(*scrum_parts, "ScrumBoard.html")
                if os.path.lexists(out_path) and _is_link_or_junction(out_path, os.lstat(out_path)):
                    raise ValueError("refusing to overwrite symlinked ScrumBoard.html: %s" % out_path)
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_bytes(html.encode("utf-8"))
        except (ValueError, OSError) as e:
            sys.stderr.write("error: %s\n" % e)
            return 1
        sys.stdout.write("wrote %s\n" % out_path)
        return 0

    port = _resolve_port(a.port)
    srv = BoardHTTPServer((a.host, port), engine)
    bound_host, bound_port = srv.server_address[:2]
    url_host = "[%s]" % bound_host if ":" in str(bound_host) else str(bound_host)
    sys.stdout.write("ScrumBoard live read-only server listening on http://%s:%d/ (project: %s)\n" % (url_host, bound_port, project_root))
    sys.stdout.flush()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
