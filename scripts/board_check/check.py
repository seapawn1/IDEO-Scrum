"""Check a written scrum/ScrumBoard.html against the project's logs (acceptance 68-4, updated for PBI-105/106/107/117).

    python -X utf8 -I scripts/board_check/check.py check --project DIR [--page FILE] [--template FILE] [--render]
    python -X utf8 -I scripts/board_check/check.py selftest
    python -X utf8 -I scripts/board_check/check.py ref --project DIR --summaries FILE --out FILE

`check` compares the data block with the logs (ProductBacklog.md, open SprintBacklog.md files, and open single-level
IdeoBacklog.md files) and the rest of the page with the template. It checks copied fields, map labels, sources, IDEO
For-attachment targets, and chapter 3 work items (matched by header so solution comparison tables in How do not
interfere). It does not judge whether a summary makes sense or follows the map's main line. `--render` counts the
rendered elements, not their visual readability.

`selftest` checks reference pages for fixture projects and verifies that deliberate data errors are reported.
`ref` writes a data file from the logs and supplied summaries.
"""
import argparse
import copy
import datetime
import json
import os
import pathlib
import re
import shutil
import stat
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
TEMPLATE = REPO / "plugins/ideo-scrum/board/scrum-board-template.html"
PLACEHOLDER = '{"todo": "Replace this line with the board JSON data object."}'
LEGACY_DOCS_DIR = "docu" + "ments"
LEGACY_SPRINT_ARCHIVE_DIR = "scrum/" + "sprint"
# the data block runs to the next script, so a stray </script> inside the data cannot hide itself
BLOCK_RE = re.compile(r'(<script type="application/json" id="board-data">)(.*?)(</script>\s*<script>)', re.S)
LOG_FILES = {"sprint": "SprintBacklog.md", "ideo": "IdeoBacklog.md"}
PRODUCT_LOG = "scrum/ProductBacklog.md"
PATHS = {
    "sprint": re.compile(r"^scrum/(sprint-[^/]+)/SprintBacklog\.md$"),
    "ideo": re.compile(r"^scrum/((?:sprint-[^/]+/)?ideo-[^/]+)/IdeoBacklog\.md$"),
}
GROUPS = ("sprint", "next", "later")
LATER_STATUS_RE = re.compile(r"以后|\blater\b", re.I)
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
GATE_LEAD_RE = re.compile(r"^\*{0,2}(?:Gate|阶段门)\s*[（(]", re.I)
NUMERIC_PAREN_PBI_RE = re.compile(r"(?<![A-Za-z0-9_])\(\s*(\d+(?:[ \t]*[,/，、;；][ \t]*\d+)*)\s*\)")
COL2_LEGACY_TICK_RE = re.compile(
    r"^(?:(?:\([^)\n]+\)|\[[^\]\n]+\])[ \t,;/，、；]*)*\*{0,2}(?:✓|✔|✅|☑|\[[xX ]\])\*{0,2}"
)
PLACEHOLDER_VAL_RE = re.compile(r"^<[^>\n]+>$")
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
    r"^(#{1,2})\s*(?:3(?:\.|[ \t]|、|$)|三(?:、|\.|[ \t]|$)|Product\s+Backlog\s+Items\b|产品日志条目|产品待办)",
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
    ("why-what", "why", "what"),
    ("what-how", "what", "how"),
    ("how-increment", "how", "increment"),
    ("increment-test", "increment", "test"),
    ("test-close", "test", "close"),
)
SPRINT_GATE_MAP = {(a, b): gid for gid, a, b in SPRINT_GATE_SPECS}
_SPRINT_GATE_CORE = (
    r"(?:Gate|阶段门)[ \t]*[（(][ \t]*"
    r"(Why|What|How|Increment|Test)[ \t]*(?:→|->)[ \t]*(What|How|Increment|Test|Close)"
    r"[ \t]*[）)]"
)
SPRINT_GATE_LINE_RES = (
    re.compile(r"^(?:[-*>][ \t]*)?\*\*" + _SPRINT_GATE_CORE + r"\*\*[ \t]*[:：][ \t]*(.*)$", re.I),
    re.compile(r"^(?:[-*>][ \t]*)?\*\*" + _SPRINT_GATE_CORE + r"[ \t]*[:：]\*\*[ \t]*(.*)$", re.I),
    re.compile(r"^(?:[-*>][ \t]*)?" + _SPRINT_GATE_CORE + r"[ \t]*[:：][ \t]*(.*)$", re.I),
)
IDEO_MODES = ("Empathize", "Define", "Ideate", "Prototype", "Test")
IDEO_MODE_MAP = {m.lower(): m for m in IDEO_MODES}
_IDEO_GATE_CORE = (
    r"(?:Gate|阶段门)[ \t]*[（(][ \t]*"
    r"(Empathize|Define|Ideate|Prototype|Test)[ \t]*(?:→|->)[ \t]*([^）)\n]+?)"
    r"[ \t]*[）)]"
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


def match_pbi_field(line):
    for rx in PBI_FIELD_RES:
        m = rx.match(line)
        if m:
            return m.group(1), m.group(2)
    return None


def match_sprint_gate(line):
    for rx in SPRINT_GATE_LINE_RES:
        m = rx.match(line)
        if m:
            return m.group(1), m.group(2), m.group(3)
    return None


def match_ideo_gate(line):
    for rx in IDEO_GATE_LINE_RES:
        m = rx.match(line)
        if m:
            return m.group(1), m.group(2), m.group(3)
    return None
HEADER_META_KEY_RE = re.compile(
    r"^(?:(?:Question|For|Now|Opened|Started|Closed|Archived|Updated|Status|Branch|"
    r"Product Owner|PO|Scrum Master|SM|Developers?|Owner|Author|Facilitator|Participants|"
    r"Waiting for PO|Full Definition of Done)\s*:(?!//)|"
    r"Closes when\b|Opened\s+\d)"
)
FULLWIDTH_HEADER_KEY_RE = re.compile(r"^(Question|For|Now|Waiting for PO)\s*：")
UNSAFE_FOLDER_RE = re.compile(r"[/\\\x00-\x1f\x7f]")
REPARSE_LINK_TAGS = (0xA000000C, 0xA0000003)
BROWSERS = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Google\Chrome\Application\chrome.exe"]


# ---------------------------------------------------------------- reading the logs

def _clean_git_env(home_dir=None):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    if home_dir is not None:
        h = str(home_dir)
        env["HOME"] = h
        env["USERPROFILE"] = h
        env["XDG_CONFIG_HOME"] = h
        env["GIT_CONFIG_NOSYSTEM"] = "1"
        env["GIT_CONFIG_GLOBAL"] = os.devnull
    return env


def git(root, *args):
    r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, encoding="utf-8", env=_clean_git_env())
    return r.stdout if r.returncode == 0 else None


def git_raw(root, *args):
    r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, env=_clean_git_env())
    return r.stdout if r.returncode == 0 else None


def norm_nl(text):
    return text.replace("\r\n", "\n")


def _reject_json_constant(val):
    raise ValueError("non-standard JSON constant %r is not allowed" % val)


def _is_link_or_junction(path, st):
    if stat.S_ISLNK(st.st_mode):
        return True
    if getattr(st, "st_reparse_tag", 0) in REPARSE_LINK_TAGS:
        return True
    isj = getattr(os.path, "isjunction", None)
    return bool(isj and isj(path))


def inspect_workspace_path(root, rel_path, expect_dir=False):
    """Validate that every component under `root` is a real non-symlink/non-junction directory/file inside `root`.
    Returns `(resolved_path, err_msg)`: `(None, None)` when simply absent; `(None, reason)` on link/junction/escape."""
    root_path = pathlib.Path(root)
    try:
        root_real = root_path.resolve(strict=True)
    except OSError:
        return None, None
    if not root_real.is_dir():
        return None, None
    parts = pathlib.PurePosixPath(rel_path).parts if isinstance(rel_path, str) else tuple(rel_path)
    if not parts or any(p in ("", ".", "..") or "/" in p or "\\" in p for p in parts):
        return None, "invalid workspace relative path: %r" % (rel_path,)
    cur = root_path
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


def is_safe_folder_id(ident, prefix):
    if not isinstance(ident, str) or not ident.startswith(prefix):
        return False
    if ident in (".", "..") or ".." in ident or UNSAFE_FOLDER_RE.search(ident):
        return False
    return len(ident) > len(prefix)


def is_safe_ideo_id(ident):
    if not isinstance(ident, str):
        return False
    parts = ident.split("/")
    if len(parts) == 1:
        return is_safe_folder_id(parts[0], "ideo-")
    return len(parts) == 2 and is_safe_folder_id(parts[0], "sprint-") and is_safe_folder_id(parts[1], "ideo-")


def _git_branches(root):
    raw = git_raw(root, "for-each-ref", "--sort=refname", "--format=%(refname)%09%(objectname)%00", "refs/heads")
    if not raw:
        return []
    out = []
    for rec in raw.split(b"\0"):
        rec = rec.lstrip(b"\r\n")
        if not rec or b"\t" not in rec:
            continue
        raw_ref, raw_sha = rec.split(b"\t", 1)
        try:
            full_ref = raw_ref.decode("utf-8")
            sha = raw_sha.decode("ascii").strip()
        except UnicodeDecodeError:
            continue
        if not full_ref.startswith("refs/heads/") or not re.fullmatch(r"[0-9a-f]{40}", sha):
            continue
        branch = full_ref[len("refs/heads/"):]
        if branch:
            out.append((branch, sha))
    return out


def discover(root, security_errors=None):
    """Open Sprint and IDEO logs: in the working copy, else on a branch (newest commit wins; ties break lexicographically).
    Ignores legacy uncleaned archive folders and legacy scrum/design-*/."""
    root = pathlib.Path(root)
    found = {}
    blocked = set()
    scrum_list_failed = False
    failed_nested_sprints = set()
    scrum_dir, err = inspect_workspace_path(root, "scrum", expect_dir=True)
    if err:
        if security_errors is not None:
            security_errors.append(err)
        return found
    if scrum_dir is not None:
        try:
            entries = sorted(os.listdir(scrum_dir))
        except OSError as e:
            entries = []
            scrum_list_failed = True
            if security_errors is not None:
                security_errors.append("unreadable workspace directory scrum: %s" % e)
        for entry in entries:
            if entry in ("sprint", LEGACY_DOCS_DIR):
                continue
            kind = "sprint" if entry.startswith("sprint-") else "ideo" if entry.startswith("ideo-") else ""
            if not kind or not is_safe_folder_id(entry, kind + "-"):
                continue
            sub_dir, sub_err = inspect_workspace_path(root, ("scrum", entry), expect_dir=True)
            if sub_err:
                blocked.add((kind, entry))
                if security_errors is not None:
                    security_errors.append(sub_err)
                continue
            if sub_dir is None:
                continue
            log_name = LOG_FILES[kind]
            log_file, file_err = inspect_workspace_path(root, ("scrum", entry, log_name), expect_dir=False)
            if file_err:
                blocked.add((kind, entry))
                if security_errors is not None:
                    security_errors.append(file_err)
                continue
            if log_file is not None:
                rel = "scrum/%s/%s" % (entry, log_name)
                found[(kind, entry)] = {"path": rel, "source": "working copy", "commit": ""}
            if kind == "sprint":
                try:
                    nested_entries = sorted(os.listdir(sub_dir))
                except OSError as e:
                    nested_entries = []
                    failed_nested_sprints.add(entry)
                    if security_errors is not None:
                        security_errors.append("unreadable workspace directory scrum/%s: %s" % (entry, e))
                for nested in nested_entries:
                    if not is_safe_folder_id(nested, "ideo-"):
                        continue
                    nested_dir, nested_err = inspect_workspace_path(root, ("scrum", entry, nested), expect_dir=True)
                    if nested_err:
                        blocked.add(("ideo", "%s/%s" % (entry, nested)))
                        if security_errors is not None:
                            security_errors.append(nested_err)
                        continue
                    if nested_dir is None:
                        continue
                    nested_file, nested_file_err = inspect_workspace_path(
                        root, ("scrum", entry, nested, "IdeoBacklog.md"), expect_dir=False
                    )
                    if nested_file_err:
                        blocked.add(("ideo", "%s/%s" % (entry, nested)))
                        if security_errors is not None:
                            security_errors.append(nested_file_err)
                        continue
                    if nested_file is not None:
                        nested_id = "%s/%s" % (entry, nested)
                        found[("ideo", nested_id)] = {
                            "path": "scrum/%s/%s/IdeoBacklog.md" % (entry, nested),
                            "source": "working copy",
                            "commit": "",
                        }
    if (root / ".git").exists():
        best = {}
        for branch, sha in _git_branches(root):
            stamp = int((git(root, "log", "-1", "--format=%ct", sha) or "0").strip() or 0)
            tree_raw = git_raw(root, "ls-tree", "-r", "--name-only", "-z", sha, "--", "scrum")
            for raw_entry in (tree_raw or b"").split(b"\0"):
                if not raw_entry:
                    continue
                try:
                    rel = raw_entry.decode("utf-8")
                except UnicodeDecodeError:
                    continue
                for kind, pat in PATHS.items():
                    m = pat.match(rel)
                    ident = m.group(1) if m else ""
                    safe = is_safe_ideo_id(ident) if kind == "ideo" else is_safe_folder_id(ident, "sprint-")
                    if m and safe:
                        key = (kind, ident)
                        if key in found or key in blocked:
                            continue
                        if scrum_list_failed or (
                            kind == "ideo" and "/" in ident and ident.split("/", 1)[0] in failed_nested_sprints
                        ):
                            continue
                        if key not in best or stamp > best[key][0] or (stamp == best[key][0] and branch < best[key][1]):
                            best[key] = (stamp, branch, sha, rel)
        for key, (stamp, branch, sha, rel) in best.items():
            found[key] = {"path": rel, "source": "branch %s @ %s" % (branch, sha[:7]), "commit": sha}
    return found


def read_log(root, path, source, commit=""):
    root = pathlib.Path(root)
    if source == "working copy":
        safe_p, err = inspect_workspace_path(root, path, expect_dir=False)
        if safe_p is None or err is not None:
            return None
        return norm_nl(safe_p.read_text(encoding="utf-8"))
    rev = commit if re.fullmatch(r"[0-9a-f]{40}", commit or "") else ""
    if not rev:
        m = re.match(r"^branch (\S+) @ ([0-9a-f]{7,40})$", source or "")
        if m:
            rev = m.group(2)
    if rev:
        raw = git_raw(root, "show", "%s:%s" % (rev, path))
        if raw is None:
            return None
        try:
            return norm_nl(raw.decode("utf-8"))
        except UnicodeDecodeError:
            return None
    return None


def find_product_log(root, security_errors=None):
    """(text, source, commit) of the product log: from the working copy when present, else from the newest branch holding it."""
    root = pathlib.Path(root)
    _, scrum_err = inspect_workspace_path(root, "scrum", expect_dir=True)
    if scrum_err:
        if security_errors is not None:
            security_errors.append(scrum_err)
        return None, None, ""
    in_copy, err = inspect_workspace_path(root, PRODUCT_LOG, expect_dir=False)
    if err:
        if security_errors is not None:
            security_errors.append(err)
        return None, None, ""
    if in_copy is not None:
        return norm_nl(in_copy.read_text(encoding="utf-8")), "working copy", ""
    if (root / ".git").exists():
        best = None
        want_bytes = PRODUCT_LOG.encode("utf-8")
        for branch, sha in _git_branches(root):
            tree_raw = git_raw(root, "ls-tree", "--name-only", "-z", sha, "--", PRODUCT_LOG)
            if want_bytes not in (tree_raw or b"").split(b"\0"):
                continue
            stamp = int((git(root, "log", "-1", "--format=%ct", sha) or "0").strip() or 0)
            if best is None or stamp > best[0] or (stamp == best[0] and branch < best[1]):
                best = (stamp, branch, sha)
        if best:
            source = "branch %s @ %s" % (best[1], best[2][:7])
            return read_log(root, PRODUCT_LOG, source, commit=best[2]), source, best[2]
    return None, None, ""


def _fence_open(line):
    m = re.match(r"^ {0,3}(`{3,})([^`]*)$", line)
    if m:
        return "`", len(m.group(1)), m.group(2)
    m = re.match(r"^ {0,3}(~{3,})(.*)$", line)
    if m:
        return "~", len(m.group(1)), m.group(2)
    return "", 0, ""


def _fence_close(line, ch, flen):
    stripped = re.sub(r"^ {0,3}", "", line).rstrip(" \t")
    if len(stripped) < flen:
        return False
    return (ch == "`" and stripped == "`" * len(stripped)) or (ch == "~" and stripped == "~" * len(stripped))


def iter_unfenced(text):
    """Yield each line outside CommonMark fenced code blocks (``` or ~~~, 3+ chars, 0-3 leading spaces), or None inside fences."""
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


def is_table_sep_row(cells, ncols):
    return bool(cells) and len(cells) == ncols and all(re.fullmatch(r":?-+:?", c) for c in cells)


def is_valid_table(rows):
    return len(rows) >= 2 and len(rows[0]) >= 1 and is_table_sep_row(rows[1], len(rows[0]))


def commitments(text):
    """{kind: exact text} from one-row Commitment/承诺 tables; nearest heading selects product/product_goal/sprint_goal."""
    out, head = {}, ""
    for line in iter_unfenced(text):
        if line is None:
            continue
        if line.startswith("#"):
            head = line.lstrip("# ").strip()
        m = re.match(r"^\|\s*(?:Commitment|承诺)\s*\|\s*(.*?)\s*\|\s*$", line)
        if m:
            h = head.lower()
            if re.search(r"definition of done|完成的定义|完成定义|(?:^|[^a-z])dod(?:[^a-z]|$)|outcome done|output done|结果完成|产出完成", h):
                continue
            kind = ("sprint_goal" if ("sprint goal" in h or "冲刺目标" in h)
                    else "product_goal" if ("product goal" in h or "产品目标" in h)
                    else "product" if ("product backlog" not in h and ("product" in h or "产品" in h)) else "")
            if kind and kind not in out:
                out[kind] = m.group(1)
    return out


def sprint_header(text):
    """Extract Now and Waiting for PO from top `>` lines before the first `## ` heading (outside fences),
    emitting full-width colon warnings consistently with ideo_header()."""
    out = {"now": "", "waiting": "", "warnings": []}
    seen = set()
    fw_seen = set()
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


def now_line(text):
    return sprint_header(text)["now"]


def split_header_segments(body):
    """Split a header `>` line at top-level unescaped `|` characters outside equal-length inline backtick code spans
    where the next segment starts an allowed metadata key (or a malformed full-width Question/For/Now key so it can be warned)."""
    segs = []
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


def waiting_line(text):
    """Extract Waiting for PO from top `>` lines before the first `## ` heading (outside fences)."""
    return sprint_header(text)["waiting"]


def ideo_header(text):
    """Extract Question, For, Now, and Waiting for PO strictly from header `>` lines before the first `## ` heading (skipping code fences)."""
    out = {"question": "", "for": "", "now": "", "waiting": "", "warnings": []}
    seen = set()
    fw_seen = set()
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


def resolve_ideo_target(ident, for_raw, open_sprint_ids):
    """Return (target, warnings) for an IDEO log's raw `For:` header value."""
    warns = []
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
            warns.append("ideo %s: For %r points to %s, which is not an open Sprint (target is unattached)" % (ident, for_raw, nested_sprint))
            return "unattached", warns
        m = re.match(r"^\.\./\.\./(sprint-[^/]+)/SprintBacklog\.md$", clean)
        if m:
            sp_id = m.group(1)
            if sp_id in open_sprint_ids:
                return sp_id, warns
            warns.append("ideo %s: For %r points to %s, which is not an open Sprint (target is unattached)" % (ident, for_raw, sp_id))
            return "unattached", warns
    else:
        if clean == "../ProductBacklog.md":
            return "product", warns
        m = re.match(r"^\.\./(sprint-[^/]+)/SprintBacklog\.md$", clean)
        if m:
            sp_id = m.group(1)
            if sp_id in open_sprint_ids:
                return sp_id, warns
            warns.append("ideo %s: For %r points to %s, which is not an open Sprint (target is unattached)" % (ident, for_raw, sp_id))
            return "unattached", warns
    warns.append("ideo %s: For %r does not match a ProductBacklog.md or open Sprint (target is unattached)" % (ident, for_raw))
    return "unattached", warns


def split_table_row(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if re.search(r"(?<!\\)\|$", s):
        s = s[:-1]
    return [c.replace(r"\|", "|").strip() for c in re.split(r"(?<!\\)\|", s)]


def parse_table_rows(block_lines):
    return [split_table_row(ln) for ln in block_lines]


def table_after(text, heading_re):
    unfenced = list(iter_unfenced(text))
    for i, line in enumerate(unfenced):
        if line is not None and re.match(heading_re, line):
            rows = []
            for nxt in unfenced[i + 1:]:
                if nxt is None:
                    if rows:
                        if is_valid_table(rows):
                            return rows[2:]
                        rows = []
                    continue
                if nxt.startswith("|"):
                    rows.append(split_table_row(nxt))
                else:
                    if rows:
                        if is_valid_table(rows):
                            return rows[2:]
                        rows = []
                    if nxt.startswith("#"):
                        break
            return rows[2:] if is_valid_table(rows) else []
    return []


PBI_COL_RE = re.compile(r"^pbi$", re.I)
PURE_DASH_RE = re.compile(r"^[-—–]+$")
UNREGISTERED_NEW_RE = re.compile(r"^new(?:-\d+)?$", re.I)
SELECTED_PBIS_LINE_RE = re.compile(
    r"^(?:[-*>]\s*)?(?:\*\*)?(?:selected\s+pbis?|选中条目|本期选中条目|入选条目)(?:\*\*)?\s*[:：]\s*(?:\*\*)?\s*(.+)$",
    re.I,
)


def _consume_pbi_tokens(raw_text, ident, items, warns, seen, warned_new, strip_parens=False):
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


def sprint_selected_items(text, ident=""):
    """Extract deduplicated PBI IDs across chapter 2 (`## 2. What`, covering `2.1` and `2.2`):
    1. First valid table with a `PBI` column (`§2.2` Forecast table or legacy `§2.1` `| HMW | PBI |` table);
    2. Fallback when chapter 2 has no `PBI`-column table: explicit `Selected PBIs:` / `选中条目：` lines.

    Skips code fences, non-target tables, short rows, `<...>` placeholders, pure dash runs (`-`, `—`, `–`, `——`),
    and unregistered `NEW` / `NEW-<n>` placeholders (emitting a non-blocking warning for `NEW`).
    """
    unfenced = list(iter_unfenced(text))
    start_idx = None
    start_is_h2 = False
    for i, line in enumerate(unfenced):
        if line is None:
            continue
        if re.match(r"^##\s*2(?:\b|\.)", line):
            start_idx = i + 1
            start_is_h2 = True
            break
        if re.match(r"^###\s*2\.[12]\b", line):
            start_idx = i + 1
            start_is_h2 = False
            break
    if start_idx is None:
        return [], []

    section_lines = []
    for line in unfenced[start_idx:]:
        if line is not None:
            if start_is_h2 and re.match(r"^#{1,2}\s+", line):
                break
            if not start_is_h2 and re.match(r"^#{1,2}\s+(?!2(?:\b|\.))|^###\s+(?![2]\.)", line):
                break
        section_lines.append("" if line is None else line)

    tables = []
    cur = []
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
        items, warns = [], []
        seen, warned_new = set(), set()
        for r in rows[2:]:
            if len(r) <= pbi_idx:
                continue
            raw = r[pbi_idx].strip()
            if not raw:
                continue
            _consume_pbi_tokens(raw, ident, items, warns, seen, warned_new, strip_parens=False)
        return items, warns

    items, warns = [], []
    seen, warned_new = set(), set()
    matched_line = False
    for line in section_lines:
        if not line or line.startswith("|"):
            continue
        m = SELECTED_PBIS_LINE_RE.match(line.strip())
        if m:
            matched_line = True
            _consume_pbi_tokens(m.group(1).strip(), ident, items, warns, seen, warned_new, strip_parens=True)
    if matched_line:
        return items, warns
    return [], []


def is_gate_signed(val):
    """Determine whether a Gate line's decision value represents an actual sign-off (not Pending/placeholder/refusal)."""
    s = (val or "").strip().strip("*_`~").strip()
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
        if head and GATE_REFUSE_LEAD_RE.match(head):
            return False
        return True
    head = re.split(r"[；;。\n]", s, maxsplit=1)[0].strip().strip("*_`~").strip()
    if not head or GATE_REFUSE_LEAD_RE.match(head):
        return False
    return True


def sprint_gates(text):
    """Extract the 5 canonical Sprint Gates outside code fences; last match wins per transition."""
    by_id = {gid: {"id": gid, "signed": False, "text": ""} for gid, _, _ in SPRINT_GATE_SPECS}
    for line in iter_unfenced(text):
        if line is None:
            continue
        m = match_sprint_gate(line.strip())
        if not m:
            continue
        gid = SPRINT_GATE_MAP.get((m[0].lower(), m[1].lower()))
        if not gid:
            continue
        val = m[2].strip()
        by_id[gid] = {"id": gid, "signed": is_gate_signed(val), "text": val}
    return [by_id[gid] for gid, _, _ in SPRINT_GATE_SPECS]


def ideo_gates(text):
    """Extract only the IDEO mode Gates present outside code fences; last match wins per mode."""
    by_mode = {}
    for line in iter_unfenced(text):
        if line is None:
            continue
        m = match_ideo_gate(line.strip())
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
            by_mode[mode] = {"mode": mode, "signed": is_gate_signed(val), "next": raw_next, "text": val}
    return [by_mode[mode] for mode in IDEO_MODES if mode in by_mode]


def extract_product_name(statement):
    s = (statement or "").strip()
    if not s:
        return ""
    return PRODUCT_NAME_SPLIT_RE.split(s, maxsplit=1)[0].strip()


def parse_product_items(text):
    """Parse flattened chapter-3 PBI cards (`### <ID>: <Title>` under `## 3.`) and reject legacy 3.1/3.2,
    unpromoted deeper PBI cards, unnumbered residual subheadings, and legacy PBI tables.
    Returns `(items_list, format_errors)` where `items_list` is `[(id, title, status, size), ...]`."""
    errors = []
    unfenced = list(iter_unfenced(text))
    found_leg32 = False
    found_leg31 = False
    for line in unfenced:
        if line is None:
            continue
        if not found_leg32 and re.match(r"^#{2,4}\s*3\.2\b", line):
            errors.append(
                "product log still contains legacy section 3.2; delete section 3.2 from scrum/ProductBacklog.md "
                "(Sprint history lives in git commit history and any retained sprint-* tags, lasting specs in docs/, and reusable lessons or negative results in project memory)"
            )
            found_leg32 = True
        if not found_leg31 and re.match(r"^#{2,4}\s*3\.1\b", line):
            errors.append(
                "product log still contains legacy section 3.1; remove the orphan 3.1 subheading and promote "
                "each card heading up one level (e.g., #### -> ### under ## 3, or ### -> ## under H1 chapter 3) "
                "(see ideo-scrum's product-backlog-template.md)"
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

    sec_lines = []
    stop_re = re.compile(r"^#{1,%d}\s+" % sec_lvl)
    for line in unfenced[start_idx:]:
        if line is not None and stop_re.match(line):
            break
        sec_lines.append("" if line is None else line)

    item_lvl = sec_lvl + 1
    expected_prefix = "#" * item_lvl

    # Detect legacy PBI tables inside chapter 3 (before any item block, or any >=4-col PBI table)
    tbl_cur = []
    tables_top = []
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
            len(hdr) >= 4 and any(c in ("#", "编号", "number", "id") for c in hdr)
            and any(c in ("title", "标题") for c in hdr)
        )
        if is_legacy_pbi_tbl:
            errors.append(
                "product log chapter 3 uses the legacy table format; migrate each PBI row to a "
                "%s <ID>: <Title> block with Status/Size/Place/User story/Refinement bullets "
                "(see ideo-scrum's product-backlog-template.md)" % expected_prefix
            )
            return [], errors

    items = []
    cur = None
    in_placeholder = False
    in_unpromoted = False
    in_refinement = False
    in_refinement_subnote = False
    reported_orphan = False

    def flush_cur():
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
                    "product log chapter 3 has malformed item heading %r; expected '%s <ID>: <Title>'" % (htext, expected_prefix)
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


def _unescape_gfm_table_cell(cell):
    """Unescape GFM table cell `\\|` and `\\\\` outside inline code spans while preserving literal `\\` inside backticks (`R-04`)."""
    out = []
    last = 0
    for m in INLINE_CODE_SPAN_RE.finditer(cell):
        if m.start() > last:
            out.append(re.sub(r"\\([|\\])", r"\1", cell[last:m.start()]))
        out.append(m.group(0).replace(r"\|", "|"))
        last = m.end()
    if last < len(cell):
        out.append(re.sub(r"\\([|\\])", r"\1", cell[last:]))
    return "".join(out).strip()


def split_gfm_table_row(line):
    """Split a GFM table row respecting even/odd backslash escapes (`\\\\|` splits; `\\|` escapes)."""
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if TRAILING_OUTER_PIPE_RE.search(s):
        s = s[:-1]
    cells = []
    last = 0
    for m in CELL_PIPE_RE.finditer(s):
        pipe_idx = m.end() - 1
        cells.append(s[last:pipe_idx])
        last = m.end()
    cells.append(s[last:])
    return [_unescape_gfm_table_cell(c) for c in cells]


def _has_single_unescaped_pipe(stripped):
    outside_code = INLINE_CODE_SPAN_RE.sub("", stripped)
    scrubbed = re.sub(r"(?<!\\)(?:\\\\)*\\\|", "", outside_code)
    return bool(re.search(r"(?<!\|)\|(?!\|)", scrubbed))


def _looks_like_how_table_line(stripped, in_table=False, in_list_item=False):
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


def extract_how_table_blocks(text):
    unfenced = list(iter_unfenced(text))
    start_idx = None
    for i, line in enumerate(unfenced):
        if line is not None and re.match(r"^##\s*3\.", line):
            start_idx = i + 1
            break
    if start_idx is None:
        return []

    tables = []
    cur = []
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


def _how_slices_with_lines(text, ident="", gate_how_signed=False):
    """Extract 3-column `| Done | Slice | Actionable Plan |` slices with 1-indexed source line numbers (`R-02`).
    Returns `([(n, title, done_bool, row_ln), ...], format_errors, warnings)`."""
    prefix = ("sprint %s: " % ident) if ident else ""
    tables = extract_how_table_blocks(text)
    errors = []
    warns = []
    parsed_slices = None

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

        out = []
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
        warns.append(
            "%sGate (How -> Increment) is signed but ## 3. How contains 0 extracted slices" % prefix
        )
    return out_slices, errors, warns


def how_slices(text, ident="", gate_how_signed=False):
    """Extract 3-column `| Done | Slice | Actionable Plan |` slices inside `## 3. How` with zero silent fallback.
    Returns `([(n, title, done_bool), ...], format_errors, warnings)`."""
    raw_slices, errors, warns = _how_slices_with_lines(text, ident=ident, gate_how_signed=gate_how_signed)
    return [(n, title, done_bool) for (n, title, done_bool, _ln) in raw_slices], errors, warns


def attribute_slices_to_pbis(blocks, selected_pbis, known_pbi_ids=None, ident=""):
    """Attribute slices using authoritative known-ID + prefix-family matching and `_`-aware boundaries (`scrum-board-template.html:339`)."""
    prefix = ("sprint %s: " % ident) if ident else ""
    per = {pid: {"t": 0, "d": 0} for pid in selected_pbis}
    errors = []
    warnings = []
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

    prefixes = set()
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

    cand_parts = []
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

        mentioned = []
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


def work_item_table(text):
    """Backward-compatible wrapper returning the 3-column `## 3. How` slices list."""
    slices, _, _ = how_slices(text)
    return slices


def map_labels(text, heading_re):
    """The node labels of the first Mermaid block under the heading: text right after [ ( or { and a quotation mark."""
    lines = text.split("\n")
    fch, flen = "", 0
    in_section = False
    in_mermaid = False
    block = []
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


def squash(s):
    s = re.sub(r"<br\s*/?>", " ", s)
    s = re.sub(r"[①②③④⑤⑥⑦⑧⑨⑩]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def read_project(root):
    root = pathlib.Path(root)
    sec_errors = []
    fmt_errors = []
    P = {"product": None, "sprints": {}, "ideos": {}, "security_errors": sec_errors, "format_errors": fmt_errors}
    text, product_source, product_commit = find_product_log(root, security_errors=sec_errors)
    if text is None:
        discover(root, security_errors=sec_errors)
        return P
    c = commitments(text)
    items, item_errs = parse_product_items(text)
    fmt_errors.extend(item_errs)
    P["product"] = {"statement": c.get("product", ""), "goal": c.get("product_goal", ""), "items": items,
                    "map_labels": map_labels(text, r"^#{2,3}\s*2\.2\b"), "source": product_source}
    known_pbi_ids = {i[0] for i in items}
    found = discover(root, security_errors=sec_errors)
    for (kind, ident) in sorted(found):
        if kind != "sprint":
            continue
        info = found[(kind, ident)]
        body = read_log(root, info["path"], info["source"], info.get("commit", ""))
        if body is None:
            continue
        shdr = sprint_header(body)
        sh_warns = ["sprint %s: %s" % (ident, w) for w in shdr["warnings"]]
        sel_items, sp_warns = sprint_selected_items(body, ident)
        gates = sprint_gates(body)
        gate_how_signed = any(g["id"] == "how-increment" and g["signed"] for g in gates)
        raw_blocks, how_errs, how_warns = _how_slices_with_lines(body, ident, gate_how_signed=gate_how_signed)
        blocks = [(n, title, done_bool) for (n, title, done_bool, _ln) in raw_blocks]
        attr_errs, attr_warns = [], []
        if (raw_blocks or sel_items) and not how_errs:
            _, attr_errs, attr_warns = attribute_slices_to_pbis(raw_blocks, sel_items, known_pbi_ids, ident=ident)
        fmt_errors.extend(how_errs)
        fmt_errors.extend(attr_errs)
        P["sprints"][ident] = {
            "source": info["source"], "goal": commitments(body).get("sprint_goal", ""), "now": shdr["now"],
            "waiting": shdr["waiting"], "gates": gates,
            "items": sel_items, "blocks": blocks, "warnings": sh_warns + how_warns + attr_warns + sp_warns}
    open_sprint_ids = set(P["sprints"])
    for (kind, ident) in sorted(found):
        if kind != "ideo":
            continue
        info = found[(kind, ident)]
        body = read_log(root, info["path"], info["source"], info.get("commit", ""))
        if body is None:
            continue
        hdr = ideo_header(body)
        h_warns = ["ideo %s: %s" % (ident, w) for w in hdr["warnings"]]
        target, t_warns = resolve_ideo_target(ident, hdr["for"], open_sprint_ids)
        all_warns = h_warns + t_warns
        if not hdr["question"]:
            all_warns.append("ideo %s: header Question is empty or missing" % ident)
        P["ideos"][ident] = {
            "source": info["source"], "question": hdr["question"], "for": hdr["for"],
            "now": hdr["now"], "waiting": hdr["waiting"], "gates": ideo_gates(body),
            "target": target, "warnings": all_warns}
    return P


# ---------------------------------------------------------------- the page

def split_page(page):
    m = BLOCK_RE.search(page)
    return (None, None) if not m else (m.group(2), BLOCK_RE.sub(lambda x: x.group(1) + "@@DATA@@" + x.group(3), page, count=1))


def check_page(page, project, template_text=None):
    errors, warnings = [], []
    raw, shell = split_page(norm_nl(page))
    if raw is None:
        return ["no data block: <script type=\"application/json\" id=\"board-data\"> is missing"], warnings
    if PLACEHOLDER in raw:
        return ["the data block still holds the template placeholder"], warnings
    if re.search(r"</script|<!--", raw, re.I):
        errors.append("the data block holds a raw </script or <!--; every < must be written as backslash-u003c")
    elif "<" in raw:
        warnings.append("the data block holds a raw <; artifacts/stateless-board.md asks for backslash-u003c")
    try:
        D = json.loads(raw, parse_constant=_reject_json_constant)
    except ValueError as e:
        return errors + ["the data block is not valid JSON: %s" % e], warnings
    if not isinstance(template_text, str) or not template_text:
        errors.append("missing board template")
    else:
        _, tshell = split_page(norm_nl(template_text))
        if tshell is None:
            errors.append("invalid board template: no board-data block")
        elif tshell != shell:
            errors.append("the page differs from the template outside the data block (a character was lost or changed)")
    P = read_project(project)
    if P.get("security_errors"):
        errors.extend(P["security_errors"])
    if P.get("format_errors"):
        errors.extend(P["format_errors"])
        return errors, warnings
    if P["product"] is None:
        return errors + ["no scrum/ProductBacklog.md in the project"], warnings
    check_data(D, P, errors, warnings)
    return errors, warnings


def eq(errors, label, got, want):
    if got != want:
        errors.append("%s: the page has %r, the log has %r" % (label, got, want))


def expected_item_group(ident, status, in_sprint_ids):
    if ident in in_sprint_ids:
        return "sprint"
    if LATER_STATUS_RE.search(status or ""):
        return "later"
    return "next"


def in_map(text, labels):
    flat = [squash(x) for x in labels]
    whole = squash(text)
    if any(whole in f for f in flat):
        return True
    parts = [p.strip() for p in whole.split("→") if p.strip()]
    return bool(parts) and all(any(p in f for f in flat) for p in parts)


def stop_warnings(text):
    """A map stop is a few words from the board rules: flag a label copied whole."""
    out = []
    if len(text) > 30:
        out.append("is %d characters long; cut it to a few words" % len(text))
    if re.search(r"[①②③④⑤⑥⑦⑧⑨⑩]", text):
        out.append("still has the step number")
    if re.search(r"[（(]", text):
        out.append("still has a bracket")
    return out


def check_data(D, P, errors, warnings):
    if not isinstance(D, dict):
        errors.append("the data is not an object")
        return
    if D.get("lang") not in ("zh", "en"):
        errors.append("lang must be zh or en, not %r" % D.get("lang"))
    gen = D.get("generated")
    if not isinstance(gen, str) or not re.match(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$", gen):
        errors.append("generated must be YYYY-MM-DD HH:MM, not %r" % gen)
    for key in ("items", "sprints", "ideos"):
        if not isinstance(D.get(key), list):
            errors.append("%s must be a list" % key)
            return
    prod, pp = D.get("product"), P["product"]
    if not isinstance(prod, dict):
        errors.append("product must be an object")
        return
    eq(errors, "product.statement", prod.get("statement"), pp["statement"])
    eq(errors, "product.goal", prod.get("goal"), pp["goal"])
    pname = prod.get("name")
    if not isinstance(pname, str) or not pname.strip() or pname not in pp["statement"]:
        errors.append("product.name %r is not found in the Product commitment" % pname)
    elif PRODUCT_NAME_SPLIT_RE.search(pp["statement"]) and PRODUCT_NAME_SPLIT_RE.search(pname):
        errors.append("product.name %r was not split at the product statement delimiter" % pname)
    eq(errors, "product.source", prod.get("source"), pp["source"])
    if "closed" in prod:
        closed_val = prod.get("closed")
        if isinstance(closed_val, bool) or not isinstance(closed_val, int) or closed_val != 0:
            errors.append("product.closed is retired (no Sprint archive index); omit product.closed, got %r" % closed_val)

    # items: unique IDs in log and page, strict string fields, exact rows/order, and full sprint/later/next group rules
    seen_log_ids = set()
    for i in pp["items"]:
        if i[0] in seen_log_ids:
            errors.append("product log chapter 3 has duplicate item id %r" % i[0])
        seen_log_ids.add(i[0])
    want = [{"id": i[0], "title": i[1], "status": i[2], "size": i[3]} for i in pp["items"]]
    got = []
    seen_page_ids = set()
    for idx, it in enumerate(D["items"]):
        if not isinstance(it, dict):
            errors.append("items contains a non-object entry at index %d" % idx)
            continue
        for fk in ("id", "title", "status", "size", "group"):
            if not isinstance(it.get(fk), str):
                errors.append("items[%d].%s must be a string, got %r" % (idx, fk, it.get(fk)))
        ident = it.get("id")
        if isinstance(ident, str):
            if ident in seen_page_ids:
                errors.append("items: duplicate id %r" % ident)
            seen_page_ids.add(ident)
        got.append({k: it.get(k) for k in ("id", "title", "status", "size")})
    if got != want:
        gid, wid = [g["id"] for g in got], [w["id"] for w in want]
        if gid != wid:
            errors.append("items: the page lists %s, the log lists %s" % (gid, wid))
        for g, w in zip(got, want):
            if g["id"] == w["id"] and g != w:
                errors.append("items %s: the page has %r, the log has %r" % (w["id"], g, w))
    in_sprint = set()
    for s in D["sprints"]:
        if isinstance(s, dict) and isinstance(s.get("items"), list):
            for elem in s["items"]:
                if isinstance(elem, str):
                    in_sprint.add(elem)
    log_status_by_id = {i[0]: i[2] for i in pp["items"]}
    for it in D["items"]:
        if not isinstance(it, dict):
            continue
        g, ident = it.get("group"), it.get("id")
        if not isinstance(ident, str):
            continue
        if g not in GROUPS:
            errors.append("item %s: group %r is not one of %s" % (ident, g, "/".join(GROUPS)))
        else:
            status_text = log_status_by_id.get(ident, it.get("status") if isinstance(it.get("status"), str) else "")
            want_g = expected_item_group(ident, status_text, in_sprint)
            if g != want_g:
                if g == "sprint" or want_g == "sprint":
                    errors.append("item %s: group %r does not match the Sprints (in a Sprint's items: %s)" % (ident, g, ident in in_sprint))
                else:
                    errors.append("item %s: group is %r, expected %r for status %r" % (ident, g, want_g, status_text))

    # the map of the product
    stops = prod.get("map") if isinstance(prod.get("map"), list) else []
    if not isinstance(prod.get("map"), list):
        errors.append("product.map must be a list")
    if stops and not 2 <= len(stops) <= 10:
        warnings.append("product.map has %d stops; five to eight is meant" % len(stops))
    ids = {s.get("id") for s in D["sprints"] if isinstance(s, dict) and isinstance(s.get("id"), str)}
    for i, stop in enumerate(stops):
        if not isinstance(stop, dict) or not isinstance(stop.get("text"), str) or not stop["text"].strip():
            errors.append("product.map[%d] needs a text" % i)
            continue
        if not in_map(stop["text"], pp["map_labels"]):
            errors.append("product.map[%d] %r is not found in the product log's map" % (i, stop["text"]))
        for w in stop_warnings(stop["text"]):
            warnings.append("product.map[%d] %s" % (i, w))
        note_val = stop.get("note")
        if note_val is not None and not isinstance(note_val, str):
            errors.append("product.map[%d].note must be a string, got %r" % (i, note_val))
        else:
            for num in re.findall(r"\d+", note_val or ""):
                if not any(num in l for l in pp["map_labels"]):
                    errors.append("product.map[%d] note %r: %s is not in the map" % (i, note_val, num))
        if "branch" in stop and stop["branch"] is not None and not isinstance(stop["branch"], bool):
            errors.append("product.map[%d].branch must be a boolean, got %r" % (i, stop["branch"]))
        here_val = stop.get("here")
        if here_val is not None:
            if not isinstance(here_val, list) or not all(isinstance(h, str) for h in here_val):
                errors.append("product.map[%d].here must be a list of strings, got %r" % (i, here_val))
            else:
                for h in here_val:
                    if h not in ids:
                        errors.append("product.map[%d] here %r is not an open Sprint" % (i, h))

    # Sprints
    sdata = {}
    for s in D["sprints"]:
        if not isinstance(s, dict):
            errors.append("sprints contains a non-object entry")
            continue
        sid = s.get("id")
        if not is_safe_folder_id(sid, "sprint-"):
            errors.append("sprints: invalid folder id %r" % sid)
            continue
        if sid in sdata:
            errors.append("sprints: duplicate id %r" % sid)
        sdata[sid] = s
    if set(sdata) != set(P["sprints"]):
        errors.append("sprints: the page has %s, the open Sprint logs are %s" % (sorted(sdata), sorted(P["sprints"])))
    for ident in sorted(P["sprints"]):
        warnings.extend(P["sprints"][ident].get("warnings", []))
    for ident, s in sdata.items():
        s_items = s.get("items")
        items_ok = isinstance(s_items, list) and all(isinstance(x, str) for x in s_items)
        if not items_ok:
            errors.append("sprint %s items must be a list of strings, got %r" % (ident, s_items))
        raw_blocks = s.get("blocks")
        blocks = []
        blocks_ok = isinstance(raw_blocks, list)
        if not blocks_ok:
            errors.append("sprint %s blocks must be a list, got %r" % (ident, raw_blocks))
        else:
            for bi, b in enumerate(raw_blocks):
                if (not isinstance(b, dict)
                        or not isinstance(b.get("n"), str)
                        or not isinstance(b.get("title"), str)
                        or not isinstance(b.get("done"), bool)):
                    errors.append("sprint %s blocks[%d] must have string n/title and boolean done, got %r" % (ident, bi, b))
                    blocks_ok = False
                else:
                    blocks.append((b["n"], b["title"], b["done"]))
        w = P["sprints"].get(ident)
        if not w:
            continue
        eq(errors, "sprint %s goal" % ident, s.get("goal"), w["goal"])
        eq(errors, "sprint %s now" % ident, s.get("now"), w["now"])
        if not isinstance(s.get("waiting"), str):
            errors.append("sprint %s waiting must be a string, got %r" % (ident, s.get("waiting")))
        else:
            eq(errors, "sprint %s waiting" % ident, s.get("waiting"), w["waiting"])
        raw_gates = s.get("gates")
        gates_ok = isinstance(raw_gates, list)
        if not gates_ok:
            errors.append("sprint %s gates must be a list, got %r" % (ident, raw_gates))
        else:
            got_gates = []
            for gi, g in enumerate(raw_gates):
                if (not isinstance(g, dict)
                        or not isinstance(g.get("id"), str)
                        or not isinstance(g.get("signed"), bool)
                        or not isinstance(g.get("text"), str)):
                    errors.append("sprint %s gates[%d] must have string id/text and boolean signed, got %r" % (ident, gi, g))
                    gates_ok = False
                else:
                    got_gates.append({"id": g["id"], "signed": g["signed"], "text": g["text"]})
            if gates_ok:
                eq(errors, "sprint %s gates" % ident, got_gates, w["gates"])
        if items_ok:
            eq(errors, "sprint %s items" % ident, s_items, w["items"])
        eq(errors, "sprint %s source" % ident, s.get("source"), w["source"])
        if blocks_ok:
            eq(errors, "sprint %s blocks" % ident, blocks, w["blocks"])
        known = {i[0] for i in pp["items"]}
        if items_ok:
            for i in s_items:
                if i not in known:
                    warnings.append("sprint %s: item %s is not an item that is not done" % (ident, i))

    # IDEO discovery logs
    idata = {}
    for x in D["ideos"]:
        if not isinstance(x, dict):
            errors.append("ideos contains a non-object entry")
            continue
        iid = x.get("id")
        if not is_safe_ideo_id(iid):
            errors.append("ideos: invalid folder id %r" % iid)
            continue
        if iid in idata:
            errors.append("ideos: duplicate id %r" % iid)
        idata[iid] = x
        for fk in ("question", "for", "now", "waiting", "target", "source"):
            if not isinstance(x.get(fk), str):
                errors.append("ideo %s %s must be a string, got %r" % (iid, fk, x.get(fk)))
    if set(idata) != set(P["ideos"]):
        errors.append("ideos: the page has %s, the open IDEO logs are %s" % (sorted(idata), sorted(P["ideos"])))
    for ident in sorted(P["ideos"]):
        warnings.extend(P["ideos"][ident]["warnings"])
    for ident, x in idata.items():
        w = P["ideos"].get(ident)
        if not w:
            continue
        eq(errors, "ideo %s question" % ident, x.get("question"), w["question"])
        eq(errors, "ideo %s for" % ident, x.get("for"), w["for"])
        eq(errors, "ideo %s now" % ident, x.get("now"), w["now"])
        if isinstance(x.get("waiting"), str):
            eq(errors, "ideo %s waiting" % ident, x.get("waiting"), w["waiting"])
        raw_igates = x.get("gates")
        igates_ok = isinstance(raw_igates, list)
        if not igates_ok:
            errors.append("ideo %s gates must be a list, got %r" % (ident, raw_igates))
        else:
            got_igates = []
            for gi, g in enumerate(raw_igates):
                if (not isinstance(g, dict)
                        or not isinstance(g.get("mode"), str)
                        or not isinstance(g.get("signed"), bool)
                        or not isinstance(g.get("next"), str)
                        or not isinstance(g.get("text"), str)):
                    errors.append("ideo %s gates[%d] must have string mode/next/text and boolean signed, got %r" % (ident, gi, g))
                    igates_ok = False
                else:
                    got_igates.append({"mode": g["mode"], "signed": g["signed"], "next": g["next"], "text": g["text"]})
            if igates_ok:
                eq(errors, "ideo %s gates" % ident, got_igates, w["gates"])
        eq(errors, "ideo %s target" % ident, x.get("target"), w["target"])
        eq(errors, "ideo %s source" % ident, x.get("source"), w["source"])


def render_counts(page_path):
    found = [b for b in BROWSERS if os.path.isfile(b)]
    if not found:
        return None
    dom = ""
    for exe in found:
        try:
            r = subprocess.run([exe, "--headless", "--disable-gpu", "--virtual-time-budget=5000",
                                "--dump-dom", pathlib.Path(page_path).resolve().as_uri()],
                               capture_output=True, timeout=120)
            cand = r.stdout.decode("utf-8", "replace")
            if cand.strip():
                dom = cand
                break
        except (OSError, subprocess.SubprocessError):
            continue
    return {"pbi": len(re.findall(r'class="pbi[ "]', dom)),
            "nodes": len(re.findall(r'class="node sprint[ "]', dom)),
            "ideo_pills": len(re.findall(r'class="ideo-pill[ "]', dom)),
            "fail": re.search(r'id="app"[^>]*>\s*<div class="fail"', dom) is not None,
            "cards": len(re.findall(r'class="card"', dom))}


# ---------------------------------------------------------------- a perfect writer, and the self-test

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


def selftest():
    _live_ref = globals()["reference_data"]

    def reference_data(r, s, generated="2026-12-13 18:00"):
        return _live_ref(r, s, generated=generated)

    tpl = TEMPLATE.read_text(encoding="utf-8")
    tmp = tempfile.mkdtemp(prefix="board-selftest-")
    failures, cases = [], 0

    def check(label, data=None, page=None, project=None, want_ok=True, expect="", expect_warning="", forbid_warning=False):
        nonlocal cases
        cases += 1
        p = page if page is not None else make_page(data, tpl)
        errs, warns = check_page(p, project, tpl)
        ok = not errs
        if ok != want_ok:
            failures.append("%s: expected ok=%s, got ok=%s (errors=%s)" % (label, want_ok, ok, errs))
        elif expect and not any(expect in e for e in errs):
            failures.append("%s: expected error containing %r, got %s" % (label, expect, errs))
        elif expect_warning and not any(expect_warning in w for w in warns):
            failures.append("%s: expected warning containing %r, got %s" % (label, expect_warning, warns))
        elif forbid_warning and warns:
            failures.append("%s: expected 0 warnings, got %s" % (label, warns))

    def card_data(data, ident):
        return next(c for c in data["sprints"] if c["id"] == ident)

    def ideo_data(data, ident):
        return next(c for c in data["ideos"] if c["id"] == ident)

    try:
        # Case 1 (also covers regression ①: Sprint-attached IDEO with 0 warnings)
        acme = build_fixture("acme", pathlib.Path(tmp) / "acme")
        ref = reference_data(acme, ACME_SUMM)
        check("acme reference passes (with Sprint-attached IDEO)", ref, project=acme, forbid_warning=True)
        cases += 1
        if len(ref["ideos"]) != 1 or ref["ideos"][0]["target"] != "sprint-01-alpha":
            failures.append("acme Sprint-attached IDEO target mismatch: %r" % ref["ideos"])

        # Regression ⑤: Zero-IDEO blank project + 0 IDEO DOM elements
        blank = build_fixture("blank", pathlib.Path(tmp) / "blank")
        blank_ref = reference_data(blank, {})
        check("blank project passes (zero IDEO)", blank_ref, project=blank, forbid_warning=True)
        cases += 1
        b_dom, _ = run_node_dom(tpl, blank_ref)
        if b_dom["prodIdeosCount"] or b_dom["sprintIdeosCount"] or b_dom["ideoPills"] or b_dom["ideoRows"]:
            failures.append("zero-IDEO blank rendered unexpected IDEO DOM elements: %r" % b_dom)

        # Updated legacy/archive discovery test: design-* silently ignored, active ideo-* discovered, legacy archive folders excluded.
        legacy = build_fixture("acme", pathlib.Path(tmp) / "legacy")
        (legacy / "scrum/design-old").mkdir(parents=True)
        (legacy / "scrum/design-old/DesignBacklog.md").write_text(
            "# Design Backlog — old\n\n### 1.2 Design goal\n\n| 承诺 | 旧设计目标 |\n| --- | --- |\n", encoding="utf-8")
        (legacy / "scrum/ideo-notes").mkdir(parents=True)
        (legacy / "scrum/ideo-notes/IdeoBacklog.md").write_text(
            "# IDEO Backlog — notes\n\n> Question: 店员如何一眼区分加急单？\n> For: ../sprint-01-alpha/SprintBacklog.md\n> Now: Empathize\n",
            encoding="utf-8")
        (legacy / LEGACY_SPRINT_ARCHIVE_DIR).mkdir(parents=True, exist_ok=True)
        (legacy / LEGACY_SPRINT_ARCHIVE_DIR / "sprint-98-archived.md").write_text("# Archived Sprint 98\n", encoding="utf-8")
        (legacy / LEGACY_SPRINT_ARCHIVE_DIR / "sprint-98-dir").mkdir(parents=True, exist_ok=True)
        shutil.copy(legacy / "scrum/sprint-01-alpha/SprintBacklog.md", legacy / LEGACY_SPRINT_ARCHIVE_DIR / "sprint-98-dir/SprintBacklog.md")
        legacy_docs = legacy / "scrum" / LEGACY_DOCS_DIR
        (legacy_docs / "ideo").mkdir(parents=True)
        (legacy_docs / "ideo/ideo-archived.md").write_text("# Archived IDEO\n", encoding="utf-8")
        (legacy_docs / "ideo-99-old").mkdir(parents=True)
        (legacy_docs / "ideo-99-old/IdeoBacklog.md").write_text(
            "# Archived IDEO folder\n\n> Question: old\n> For: ../ProductBacklog.md\n> Now: Closed\n", encoding="utf-8")
        archived = legacy_docs / "sprint-99-old"
        archived.mkdir(parents=True)
        shutil.copy(legacy / "scrum/sprint-01-alpha/SprintBacklog.md", archived / "SprintBacklog.md")
        l_disc = discover(legacy)
        lref = reference_data(legacy, ACME_SUMM)
        cases += 2
        if any(k == "design" or "design" in ident for k, ident in l_disc):
            failures.append("legacy design-* was not ignored: %r" % list(l_disc))
        if ("ideo", "ideo-notes") not in l_disc or any("98" in ident or "99" in ident or "archived" in ident for _, ident in l_disc):
            failures.append("IDEO / legacy archive discovery mismatch: %r" % list(l_disc))
        check("legacy design-* and legacy archive folders silently ignored while active ideo-* passes", lref, project=legacy, forbid_warning=True)

        # Sprint 36 (PBI-126): §2.1 pure Map (zero HMW table) + §2.2 Forecast PBI table OR free-form Selected PBIs: line.
        s36_proj = build_fixture("acme", pathlib.Path(tmp) / "pbi126what")
        (s36_proj / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
            "# Sprint Backlog — Sprint 01 (alpha)\n\n"
            "> Started: 2026-12-12 | Branch: sprint-01-alpha | PO: SeaPawn | SM: Master | Dev: Dev\n"
            "> Now: Increment\n"
            "> Waiting for PO: None\n\n"
            "## 1. Why\n\n### 1.1 Sprint Goal\n\n| 承诺 | 订单一眼看清：列表上直接看到每笔订单的状态。 |\n| --- | --- |\n\n"
            "Gate (Why → What): 2026-12-12 — PO\n\n"
            "## 2. What\n\n### 2.1 Map\n\n```mermaid\nflowchart TD\n    A[\"Actor\"] --> B[\"Outcome (PBI-1)\"]\n```\n\n"
            "### 2.2 Refinement\n\n#### Forecast\n\n"
            "| PBI | Theme | Size | Acceptance Criteria |\n"
            "| --- | --- | --- | --- |\n"
            "| `PBI-1` | 列表展示 | S | AC-1 |\n"
            "| `PBI-3` | 导出报表 | M | AC-3 |\n\n"
            "Gate (What → How): 2026-12-12 — PO\n\n"
            "## 3. How\n\n轻量方案，无固定 4 列表。\n\nGate (How → Increment): 2026-12-12 — PO (local commit)\n\n"
            "## 4. Increment\n\nGate (Increment → Test): Pending\n\n## 5. Test\n\nGate (Test → Close): Pending\n",
            encoding="utf-8",
        )
        (s36_proj / "scrum/sprint-02-beta/SprintBacklog.md").write_text(
            "# Sprint Backlog — Sprint 02 (beta)\n\n"
            "> Started: 2026-12-12 | Branch: sprint-02-beta | PO: SeaPawn | SM: Master | Dev: Dev\n"
            "> Now: What\n"
            "> Waiting for PO: None\n\n"
            "## 1. Why\n\n### 1.1 Sprint Goal\n\n| 承诺 | 发货单自动同步。 |\n| --- | --- |\n\n"
            "## 2. What\n\n### 2.1 Map\n\n无图。\n\n### 2.2 Refinement\n\n"
            "- **选中条目**：`PBI-2`（Size M）、`PBI-4` 与 —；NEW\n"
            "- 范围红线：不改数据库。\n\n"
            "## 3. How\n\n## 4. Increment\n\n## 5. Test\n",
            encoding="utf-8",
        )
        s36_ref = reference_data(s36_proj, ACME_SUMM)
        cases += 2
        if card_data(s36_ref, "sprint-01-alpha")["items"] != ["PBI-1", "PBI-3"] or card_data(s36_ref, "sprint-01-alpha")["blocks"] != []:
            failures.append("PBI-126 §2.2 Forecast table extraction failed: %r" % card_data(s36_ref, "sprint-01-alpha"))
        if card_data(s36_ref, "sprint-02-beta")["items"] != ["PBI-2", "PBI-4"]:
            failures.append("PBI-126 §2.2 free-form 选中条目 line extraction failed: %r" % card_data(s36_ref, "sprint-02-beta"))
        check("PBI-126 §2.2 Forecast table and free-form Selected PBIs line pass (with NEW warning)",
              s36_ref, project=s36_proj, want_ok=True, expect_warning="unregistered placeholder")

        # B2 regressions on sprint_selected_items:
        # 1) no outer `## 2.` heading + `### 2.1` / `### 2.2` + `#### Forecast` subheading before PBI table;
        # 2) bold colon-inside `- **Selected PBIs:**` / `**选中条目：**` without emitting fake `**` token;
        # 3) prose `- **Forecast**: Sprint 38 builds PBI-109...` must not split English words into fake PBI tokens.
        b2_h4_items, b2_h4_warns = sprint_selected_items(
            "### 2.1 Map\n\nNo map.\n\n### 2.2 Refinement\n\n#### Forecast\n\n"
            "| PBI | Title |\n| --- | --- |\n| `PBI-1` | One |\n| `PBI-3` | Three |\n\n### 3. How\n",
            "sprint-b2-h4",
        )
        b2_bold_items, b2_bold_warns = sprint_selected_items(
            "## 2. What\n\n### 2.2 Refinement\n\n"
            "- **Forecast**: Sprint 38 builds PBI-109 and PBI-111 for cutover.\n"
            "- **Selected PBIs:** `PBI-1`, **PBI-2**\n"
            "**选中条目：** `PBI-2`、`PBI-4`、**—**\n\n## 3. How\n",
            "sprint-b2-bold",
        )
        b2_prose_only_items, _ = sprint_selected_items(
            "## 2. What\n\n### 2.2 Refinement\n\n"
            "- **Forecast**: Sprint 38 builds PBI-109 and PBI-111 for cutover.\n\n## 3. How\n",
            "sprint-b2-prose",
        )
        cases += 3
        if b2_h4_items != ["PBI-1", "PBI-3"] or b2_h4_warns:
            failures.append("B2 #### Forecast subheading without outer ## 2. failed: %r / %r" % (b2_h4_items, b2_h4_warns))
        if b2_bold_items != ["PBI-1", "PBI-2", "PBI-4"] or b2_bold_warns:
            failures.append("B2 bold colon-inside Selected PBIs / Forecast prose coexistence failed: %r / %r" % (b2_bold_items, b2_bold_warns))
        if b2_prose_only_items != []:
            failures.append("B2 Forecast prose without explicit Selected PBIs leaked fake tokens: %r" % (b2_prose_only_items,))

        # Regression ② & ③ & table_after code-fence guard:
        # Product-attached (with trailing `| Branch: ...` and backticked For), inline backtick pipe in Question,
        # orphan For -> closed Sprint, missing For (with body-only `> For:`), and fenced pipe inside 2.1 Map.
        hdr_proj = build_fixture("acme", pathlib.Path(tmp) / "hdrcase")
        # Add pipe inside 2.1 mermaid fence in sprint-01-alpha to test table_after fence skipping
        hs1 = hdr_proj / "scrum/sprint-01-alpha/SprintBacklog.md"
        hs1.write_text(
            hs1.read_text(encoding="utf-8").replace(
                "flowchart TD\n",
                "flowchart TD\n    %% | fake | fenced | row |\n",
                1,
            ),
            encoding="utf-8",
        )
        (hdr_proj / "scrum/ideo-prod").mkdir(parents=True)
        (hdr_proj / "scrum/ideo-prod/IdeoBacklog.md").write_text(
            "# IDEO — Prod\n\n"
            "> Opened: 2026-11-15 | For: `../ProductBacklog.md` | Branch: ideo-prod | Product Owner: SeaPawn\n"
            "> Question: 比较 `a | For: ../sprint-02-beta/SprintBacklog.md` 语法是否干扰头部解析？\n"
            "> Now: Define：结论已收束，待归档\n\n"
            "## 1. Empathize\n\n> For: ../sprint-02-beta/SprintBacklog.md\n> Question: 正文引用不应覆盖头部\n",
            encoding="utf-8",
        )
        (hdr_proj / "scrum/ideo-orphan").mkdir(parents=True)
        (hdr_proj / "scrum/ideo-orphan/IdeoBacklog.md").write_text(
            "# IDEO — Orphan\n\n"
            "> Question: 指向已关闭冲刺的遗留探索如何显示？ | For: ../sprint-99-closed/SprintBacklog.md\n"
            "> Now: Test：已完成验证\n",
            encoding="utf-8",
        )
        (hdr_proj / "scrum/ideo-bodyonly").mkdir(parents=True)
        (hdr_proj / "scrum/ideo-bodyonly/IdeoBacklog.md").write_text(
            "# IDEO — Missing header For\n\n"
            "> Question: 头部未填 For 时如何回退？\n"
            "> Now: Empathize：访谈中\n\n"
            "## 1. Empathize\n\n> For: ../ProductBacklog.md\n",
            encoding="utf-8",
        )
        hdr_ref = reference_data(hdr_proj, ACME_SUMM)
        cases += 4
        if card_data(hdr_ref, "sprint-01-alpha")["items"] != ["PBI-1"]:
            failures.append("table_after code-fence guard failed: %r" % card_data(hdr_ref, "sprint-01-alpha")["items"])
        iprod = ideo_data(hdr_ref, "ideo-prod")
        if (iprod["target"] != "product"
                or iprod["for"] != "`../ProductBacklog.md`"
                or iprod["question"] != "比较 `a | For: ../sprint-02-beta/SprintBacklog.md` 语法是否干扰头部解析？"):
            failures.append("Product-attached / inline-backtick IDEO header parse failed: %r" % iprod)
        iorphan = ideo_data(hdr_ref, "ideo-orphan")
        if iorphan["target"] != "unattached":
            failures.append("orphan IDEO expected unattached, got %r" % iorphan)
        ibody = ideo_data(hdr_ref, "ideo-bodyonly")
        if ibody["for"] != "" or ibody["target"] != "unattached":
            failures.append("body-only For leaked into IDEO header: %r" % ibody)
        check("orphan For emits warning while page passes", hdr_ref, project=hdr_proj, expect_warning="not an open Sprint")

        # M1 regressions: ① unquoted Chinese `| 方案二：...` / `| 备选 B：...` in Question/Now is NOT truncated;
        # ② misused full-width `Question：` / `| For：` emits explicit full-width colon warning.
        m1_ok_proj = build_fixture("acme", pathlib.Path(tmp) / "m1cnpipe")
        (m1_ok_proj / "scrum/ideo-cn-pipe").mkdir(parents=True)
        (m1_ok_proj / "scrum/ideo-cn-pipe/IdeoBacklog.md").write_text(
            "# IDEO — CN Pipe\n\n"
            "> Opened: 2026-11-16 | For: ../ProductBacklog.md | Product Owner: SeaPawn\n"
            "> Question: 结账入口选哪种：方案一：顶栏常驻 | 方案二：底栏浮动 | 备选 B：侧边抽屉？\n"
            "> Now: Prototype：对比草图 | 备选 B：店员反馈更顺手\n",
            encoding="utf-8",
        )
        m1_ok_ref = reference_data(m1_ok_proj, ACME_SUMM)
        icn = ideo_data(m1_ok_ref, "ideo-cn-pipe")
        cases += 1
        if (icn["question"] != "结账入口选哪种：方案一：顶栏常驻 | 方案二：底栏浮动 | 备选 B：侧边抽屉？"
                or icn["now"] != "Prototype：对比草图 | 备选 B：店员反馈更顺手"
                or icn["target"] != "product"):
            failures.append("M1 unquoted Chinese pipe/colon truncated Question or Now: %r" % icn)
        check("M1 unquoted Chinese pipe/colon passes with 0 warnings", m1_ok_ref, project=m1_ok_proj, forbid_warning=True)

        m1_fw_proj = build_fixture("acme", pathlib.Path(tmp) / "m1fwcolon")
        (m1_fw_proj / "scrum/ideo-fw-q").mkdir(parents=True)
        (m1_fw_proj / "scrum/ideo-fw-q/IdeoBacklog.md").write_text(
            "# IDEO — FW Question\n\n"
            "> Question：误用全角冒号的问题\n"
            "> For: ../ProductBacklog.md\n"
            "> Now: Empathize\n",
            encoding="utf-8",
        )
        (m1_fw_proj / "scrum/ideo-fw-for").mkdir(parents=True)
        (m1_fw_proj / "scrum/ideo-fw-for/IdeoBacklog.md").write_text(
            "# IDEO — FW For\n\n"
            "> Question: 正常半角问题 | For：../ProductBacklog.md\n"
            "> Now: Define\n",
            encoding="utf-8",
        )
        m1_fw_ref = reference_data(m1_fw_proj, ACME_SUMM)
        ifwq = ideo_data(m1_fw_ref, "ideo-fw-q")
        ifwf = ideo_data(m1_fw_ref, "ideo-fw-for")
        cases += 2
        if ifwq["question"] != "" or ifwq["target"] != "product":
            failures.append("M1 full-width Question： parsed unexpectedly: %r" % ifwq)
        if ifwf["question"] != "正常半角问题" or ifwf["for"] != "" or ifwf["target"] != "unattached":
            failures.append("M1 pipe full-width For： parsed unexpectedly: %r" % ifwf)
        check("M1 full-width Question： emits explicit warning", m1_fw_ref, project=m1_fw_proj,
              expect_warning="ideo ideo-fw-q: header uses full-width colon 'Question：'; use ASCII 'Question:'")
        check("M1 full-width For： emits explicit warning", m1_fw_ref, project=m1_fw_proj,
              expect_warning="ideo ideo-fw-for: header uses full-width colon 'For：'; use ASCII 'For:'")

        # Regression ④: Multi-branch IDEO newest-commit dedup, equal-timestamp lexicographical tie-break, and working-copy override.
        ibr_proj = build_fixture("acme", pathlib.Path(tmp) / "ideobranch")
        shutil.rmtree(ibr_proj / "scrum/ideo-checkout-flow")

        def git_ibr(*a, env=None):
            subprocess.run(["git", "-C", str(ibr_proj), *a], check=True, capture_output=True, env=env)

        git_ibr("init", "-q", "-b", "main")
        git_ibr("config", "user.email", "t@t")
        git_ibr("config", "user.name", "t")
        git_ibr("add", ".")
        git_ibr("commit", "-qm", "base")
        for bname, stamp, qtext in [
            ("ideo-b-old", "2026-11-15T10:00:00Z", "旧分支问题"),
            ("ideo-c-newer", "2026-11-15T12:00:00Z", "较新分支问题"),
            ("ideo-a-tie", "2026-11-15T12:00:00Z", "同时间戳字典序优先问题"),
        ]:
            git_ibr("checkout", "-qb", bname, "main")
            idir = ibr_proj / "scrum/ideo-shared"
            idir.mkdir(parents=True, exist_ok=True)
            (idir / "IdeoBacklog.md").write_text(
                "# IDEO\n\n> Question: %s\n> For: ../ProductBacklog.md\n> Now: Ideate\n" % qtext,
                encoding="utf-8",
            )
            git_ibr("add", ".")
            env = {**os.environ, "GIT_AUTHOR_DATE": stamp, "GIT_COMMITTER_DATE": stamp}
            git_ibr("commit", "-qm", bname, env=env)
        git_ibr("checkout", "-q", "main")
        ibr_ref = reference_data(ibr_proj, ACME_SUMM)
        cases += 2
        ishared = ideo_data(ibr_ref, "ideo-shared")
        if not ishared["source"].startswith("branch ideo-a-tie @ ") or ishared["question"] != "同时间戳字典序优先问题":
            failures.append("multi-branch IDEO dedup/tie-break failed: %r" % ishared)
        check("multi-branch IDEO reference passes", ibr_ref, project=ibr_proj, forbid_warning=True)
        # Working-copy override over branches
        (ibr_proj / "scrum/ideo-shared").mkdir(parents=True, exist_ok=True)
        (ibr_proj / "scrum/ideo-shared/IdeoBacklog.md").write_text(
            "# IDEO\n\n> Question: 工作区覆盖问题\n> For: ../ProductBacklog.md\n> Now: Prototype\n",
            encoding="utf-8",
        )
        ibr_wc_ref = reference_data(ibr_proj, ACME_SUMM)
        ishared_wc = ideo_data(ibr_wc_ref, "ideo-shared")
        if ishared_wc["source"] != "working copy" or ishared_wc["question"] != "工作区覆盖问题":
            failures.append("working-copy override for IDEO failed: %r" % ishared_wc)
        check("working-copy IDEO overrides branch copy", ibr_wc_ref, project=ibr_proj, forbid_warning=True)

        # PBI-106 / PBI-131: Chapter 3 with a solution comparison table BEFORE the 2-column Slice table, and Chapter 3 without a Slice table.
        how_proj = build_fixture("acme", pathlib.Path(tmp) / "howcase")
        s1_path = how_proj / "scrum/sprint-01-alpha/SprintBacklog.md"
        s1_text = s1_path.read_text(encoding="utf-8")
        comparison_tbl = (
            "## 3. How\n\n"
            "**方案对比**\n\n"
            "| 方案 | 优点 | 缺点 |\n"
            "| --- | --- | --- |\n"
            "| A 方案 | 简单 | 扩展弱 |\n"
            "| B 方案 | 灵活 | 略重 |\n\n"
        )
        s1_path.write_text(s1_text.replace("## 3. How\n", comparison_tbl, 1), encoding="utf-8")
        s2_path = how_proj / "scrum/sprint-02-beta/SprintBacklog.md"
        s2_path.write_text(re.sub(
            r"## 3\. How[\s\S]*?(?=## 4\.)",
            "## 3. How\n\n方案对比仅用正文写清，不设切片表。\n\n| Option | Pros | Cons |\n| --- | --- | --- |\n| X | fast | rough |\n\nGate (How → Increment): 2026-11-24 — Approved\n\n",
            s2_path.read_text(encoding="utf-8"),
        ), encoding="utf-8")
        href = reference_data(how_proj, ACME_SUMM)
        cases += 1
        s1_blocks = card_data(href, "sprint-01-alpha")["blocks"]
        s2_blocks = card_data(href, "sprint-02-beta")["blocks"]
        if len(s1_blocks) != 3 or s1_blocks[0]["n"] != "1" or not s1_blocks[0]["done"] or s1_blocks[1]["done"]:
            failures.append("PBI-106/131 2-col Slice table after comparison table failed: %r" % s1_blocks)
        if s2_blocks != []:
            failures.append("PBI-106/131 chapter 3 without Slice table expected [], got %r" % s2_blocks)
        check("PBI-106/131 solution tables in How pass", href, project=how_proj)

        # PBI-131 / PBI-148: 3-column `| Done | Slice | Actionable Plan |` table with 0 done slices degrades gracefully (checkmarks in Actionable Plan never trigger false done).
        slice_proj = build_fixture("acme", pathlib.Path(tmp) / "slicecase")
        sl1_path = slice_proj / "scrum/sprint-01-alpha/SprintBacklog.md"
        sl1_path.write_text(re.sub(
            r"## 3\. How[\s\S]*?(?=## 4\.)",
            "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | L0 template (PBI-1) | Update product-backlog-template.md |\n| | Board regression (PBI-1) | Verify ✓ cells in plan stay ignored |\n\nGate (How → Increment): 2026-12-13 — Approved\n\n",
            sl1_path.read_text(encoding="utf-8"),
        ), encoding="utf-8")
        slref = reference_data(slice_proj, ACME_SUMM)
        cases += 2
        sl1_blocks = card_data(slref, "sprint-01-alpha")["blocks"]
        want_sl1 = [
            {"n": "1", "title": "L0 template (PBI-1)", "done": False},
            {"n": "2", "title": "Board regression (PBI-1)", "done": False},
        ]
        if sl1_blocks != want_sl1:
            failures.append("PBI-131/148 3-column Done | Slice | Actionable Plan table mismatch: got %r, want %r" % (sl1_blocks, want_sl1))
        sl_dom, _ = run_node_dom(tpl, slref)
        sp1_node = sl_dom["spNodes"][0]
        sp1_steps = sl_dom["stepsLists"][0] if sl_dom["stepsLists"] else []
        if ("计划 2 项" not in sp1_node["metaText"]
                or any(ch["full"] for ch in sp1_node["chips"])
                or len(sp1_steps) != 2 or any(st["ok"] for st in sp1_steps)):
            failures.append("PBI-131 0-done graceful degradation failed: node=%r steps=%r" % (sp1_node, sp1_steps))
        check("PBI-131/148 3-column Done | Slice | Actionable Plan table (0 done) passes", slref, project=slice_proj)

        # Codex review regressions: pipes in chunked ProductBacklog title, escaped pipe \| in 3-col Slice cells, bilingual 完成/切片/行动计划, and ### 3. subheading interference.
        edge_proj = build_fixture("acme", pathlib.Path(tmp) / "edgecase")
        ep_path = edge_proj / "scrum/ProductBacklog.md"
        ep_text = ep_path.read_text(encoding="utf-8")
        ep_path.write_text(ep_text.replace("## PBI-1: 订单列表", "## PBI-1: A | B 订单列表", 1), encoding="utf-8")
        es1_path = edge_proj / "scrum/sprint-01-alpha/SprintBacklog.md"
        es1_text = es1_path.read_text(encoding="utf-8")
        distractor_sub = (
            "### 3. 备忘干扰项\n\n"
            "| 完成 | 切片 | 行动计划 |\n"
            "| :---: | --- | --- |\n"
            "| ✓ | 误命中子标题 | bad |\n\n"
            "## 3. How\n\n"
            "| 完成 | 切片 | 行动计划 |\n"
            "| :---: | --- | --- |\n"
            "| ✓ | 改 `a \\| b` 逻辑 (PBI-1) | 更新 `x \\| y` 并验证 ✓ 忽略 |\n"
            "| | 补测用例 (PBI-1) | 脚本验证 |\n\n"
            "Gate (How → Increment): 2026-12-13 — Approved\n\n"
        )
        es1_path.write_text(
            re.sub(r"## 3\. How[\s\S]*?(?=## 4\.)", distractor_sub, es1_text),
            encoding="utf-8",
        )
        eref = reference_data(edge_proj, ACME_SUMM)
        cases += 3
        epbi1 = next((it for it in eref["items"] if it["id"] == "PBI-1"), None)
        if not epbi1 or "A | B " not in epbi1["title"] or epbi1["group"] != "sprint":
            failures.append("pipe in chunked ProductBacklog title failed: %r" % epbi1)
        eblocks = card_data(eref, "sprint-01-alpha")["blocks"]
        want_eblocks = [
            {"n": "1", "title": "改 `a | b` 逻辑 (PBI-1)", "done": True},
            {"n": "2", "title": "补测用例 (PBI-1)", "done": False},
        ]
        if eblocks != want_eblocks:
            failures.append("escaped pipe / bilingual 切片 / ### 3. guard failed: got %r, want %r" % (eblocks, want_eblocks))
        if any("误命中子标题" in b["title"] for b in eblocks):
            failures.append("### 3. subheading interference leaked into how_slices: %r" % eblocks)
        check("escaped pipe, bilingual 切片 header, and ### 3. guard pass", eref, project=edge_proj)

        # Branch discovery
        br_dir = pathlib.Path(tmp) / "branchcase"
        br_dir.mkdir()
        branch = build_fixture("acme", br_dir, branch=True)
        bref = reference_data(branch, ACME_SUMM)
        check("branch case reference passes", bref, project=branch)
        sp2 = card_data(bref, "sprint-02-beta")
        cases += 1
        if not sp2["source"].startswith("branch "):
            failures.append("branch case: sprint-02 was not found on its branch (%s)" % sp2["source"])

        def mutate(label, fn, expect, base=ref, project=acme):
            d = copy.deepcopy(base)
            fn(d)
            check(label, d, project=project, want_ok=False, expect=expect)

        mutate("a branch source for a product log in working copy",
               lambda d: d["product"].update(source="branch main @ 1234567"), "product.source")

        # Product log only on branches
        pb_dir = pathlib.Path(tmp) / "productbranch"
        pb_dir.mkdir()
        pb = build_fixture("acme", pb_dir, product_branches=("product-old", "product-new"))

        def tip(branch_name):
            return subprocess.run(["git", "-C", str(pb), "rev-parse", branch_name], capture_output=True, text=True,
                                  check=True).stdout.strip()

        pbref = reference_data(pb, ACME_SUMM)
        want_source = "branch product-new @ " + tip("product-new")[:7]
        cases += 1
        if pbref["product"]["source"] != want_source:
            failures.append("product branch case: expected %r, got %r" % (want_source, pbref["product"]["source"]))
        check("product log only on a branch passes", pbref, project=pb)
        mutate("product log only on a branch says working copy",
               lambda d: d["product"].update(source="working copy"), "product.source", base=pbref, project=pb)
        mutate("product log on older branch",
               lambda d: d["product"].update(source="branch product-old @ " + tip("product-old")[:7]), "product.source",
               base=pbref, project=pb)
        mutate("product log wrong commit",
               lambda d: d["product"].update(source="branch product-new @ 1234567"), "product.source",
               base=pbref, project=pb)

        mutate("a character of the Product changed", lambda d: d["product"].update(statement=d["product"]["statement"] + "。"), "product.statement")
        mutate("a character of the Product Goal changed", lambda d: d["product"].update(goal=d["product"]["goal"].rstrip("）")), "product.goal")
        mutate("a wrong product name", lambda d: d["product"].update(name="Other"), "product.name")
        mutate("a wrong closed count", lambda d: d["product"].update(closed=99), "product.closed")
        mutate("an item omitted", lambda d: d["items"].pop(), "items:")
        mutate("an item reworded", lambda d: d["items"][0].update(title="列表"), "items PBI-1")
        mutate("an item in the wrong group", lambda d: d["items"][0].update(group="next"), "group")
        mutate("an obsolete design group rejected", lambda d: d["items"][2].update(group="design"), "not one of sprint/next/later")
        mutate("an invented map stop", lambda d: d["product"]["map"].append({"text": "不存在的站"}), "not found in the product log")
        mutate("an invented map note", lambda d: d["product"]["map"][0].update(note="999"), "not in the map")
        mutate("an invented here id", lambda d: d["product"]["map"][0].update(here=["sprint-99-nope"]), "not an open Sprint")
        mutate("a Sprint omitted", lambda d: d["sprints"].pop(), "sprints:")
        mutate("a Sprint Goal changed", lambda d: card_data(d, "sprint-01-alpha").update(goal="改写"), "sprint sprint-01-alpha goal")
        mutate("a Sprint Now changed", lambda d: card_data(d, "sprint-01-alpha").update(now="改写"), "sprint sprint-01-alpha now")
        mutate("a Sprint item changed", lambda d: card_data(d, "sprint-01-alpha").update(items=["PBI-2"]), "sprint sprint-01-alpha items")
        mutate("a Sprint source changed", lambda d: card_data(d, "sprint-01-alpha").update(source="branch x @ 1234567"), "sprint sprint-01-alpha source")
        mutate("a Sprint block done flipped", lambda d: card_data(d, "sprint-01-alpha")["blocks"][0].update(done=False), "sprint sprint-01-alpha blocks")
        mutate("a bad time", lambda d: d.update(generated="today"), "generated")
        mutate("a bad lang", lambda d: d.update(lang="fr"), "lang")

        # Regression ⑥: IDEO ★ field mutations, omission, duplicate id, invalid folder id, missing ideos list
        mutate("ideos missing or not a list", lambda d: d.update(ideos=None), "ideos must be a list")
        mutate("an open IDEO log omitted", lambda d: d["ideos"].pop(), "ideos:")
        mutate("duplicate IDEO id", lambda d: d["ideos"].append(copy.deepcopy(d["ideos"][0])), "duplicate id")
        mutate("unsafe IDEO folder id", lambda d: d["ideos"].append({"id": "ideo-../bad"}), "invalid folder id")
        mutate("IDEO Question changed", lambda d: ideo_data(d, "ideo-checkout-flow").update(question="改一字"), "ideo ideo-checkout-flow question")
        mutate("IDEO For changed", lambda d: ideo_data(d, "ideo-checkout-flow").update(**{"for": "../ProductBacklog.md"}), "ideo ideo-checkout-flow for")
        mutate("IDEO Now changed", lambda d: ideo_data(d, "ideo-checkout-flow").update(now="改一字"), "ideo ideo-checkout-flow now")
        mutate("IDEO target wrong", lambda d: ideo_data(d, "ideo-checkout-flow").update(target="product"), "ideo ideo-checkout-flow target")
        mutate("IDEO source wrong", lambda d: ideo_data(d, "ideo-checkout-flow").update(source="branch x @ 1234567"), "ideo ideo-checkout-flow source")

        good = make_page(ref, tpl)
        check("a character lost from the template", page=good.replace("flex-wrap:wrap", "flex-wrp:wrap", 1), project=acme, want_ok=False, expect="template")
        check("a raw </script in a text", page=good.replace('"下单"', '"下</script>单"', 1), project=acme, want_ok=False, expect="</script")
        check("the placeholder left in", page=tpl, project=acme, want_ok=False, expect="placeholder")
        check("no data block", page="<html></html>", project=acme, want_ok=False, expect="no data block")
        check("invalid JSON", page=good.replace('"lang": "zh"', '"lang": zh', 1), project=acme, want_ok=False, expect="JSON")

        # PBI-110 & PBI-113/114 + Regressions ⑦ & ⑧: DoD heading guard + Node DOM sandbox (truncation, Chinese IDEO folder,
        # dual-attachment pills, ideo._t fallback, 4-item IDEO card, and <script> escaping via textContent).
        cases += 1
        dod_collision = commitments("### 1.3 产品DoD底线\n| 护栏 | 标准 |\n| --- | --- |\n## 3. Product Backlog Items\n| Commitment | Ignore |\n")
        if dod_collision != {}:
            failures.append("commitments() leaked DoD or Product Backlog heading into commitments: %r" % dod_collision)
        cases += 2
        if not re.search(r"\.panel\s*\{[^}]*\bmin-width\s*:\s*0\b", tpl):
            failures.append("PBI-110: .panel must set min-width:0 to prevent narrow-screen grid overflow")
        if "innerHTML" in tpl:
            failures.append("scrum-board-template.html must not use innerHTML")

        zh_proj = build_fixture("acme", pathlib.Path(tmp) / "zhideocase")
        (zh_proj / "scrum/ideo-看板调研").mkdir(parents=True)
        (zh_proj / "scrum/ideo-看板调研/IdeoBacklog.md").write_text(
            "# IDEO — 看板调研\n\n"
            "> Question: 中文目录与 <script>alert(1)</script> 标签能否安全渲染？\n"
            "> For: ../ProductBacklog.md\n"
            "> Now: Test：已完成双端核对\n",
            encoding="utf-8",
        )
        zh_ref = reference_data(zh_proj, ACME_SUMM)
        check("Chinese IDEO folder & <script> escaping pass check_page", zh_ref, project=zh_proj, forbid_warning=True)

        dom_data = copy.deepcopy(zh_ref)
        dom_data["items"] = [
            {"id": "PBI-1", "title": "调研：Stakeholder 自动登记与 --strict 校验", "status": "进行中", "size": "S", "group": "sprint"},
            {"id": "PBI-2", "title": "DSH: thin-shell adapter & config", "status": "进行中", "size": "M", "group": "sprint"},
            {"id": "PBI-3", "title": "方法论分享——公开系列：文章与视频", "status": "以后", "size": "L", "group": "later"},
            {"id": "PBI-4", "title": "Methodology sharing — public series: articles", "status": "待选", "size": "M", "group": "next"},
        ]
        dom_data["sprints"] = [{
            "id": "sprint-01-alpha",
            "goal": "底线可见、规约可控：补齐承诺注入与看板截短。",
            "now": "施工中",
            "items": ["PBI-1", "PBI-2"],
            "blocks": [{"n": "1", "title": "1-a 实现逻辑", "done": True}],
            "source": "working copy",
        }]
        # Include a stale Sprint target to verify template `x._t` defensive fallback to unattached
        dom_data["ideos"].append({
            "id": "ideo-stale-target",
            "question": "指向不存在冲刺时前端兜底是否不丢卡？",
            "for": "../sprint-99-closed/SprintBacklog.md",
            "target": "sprint-99-closed",
            "now": "Empathize",
            "source": "branch ideo-stale @ 1234567",
        })
        zh_hash = "#ideo-%E7%9C%8B%E6%9D%BF%E8%B0%83%E7%A0%94"
        dom_res, raw_json = run_node_dom(tpl, dom_data, next_hash=zh_hash)
        cases += 8
        if "<script>" in raw_json or (chr(92) + "u003cscript>") not in raw_json:
            failures.append("make_page did not escape < as backslash-u003c in raw JSON")
        ov_map = {x["id"]: x["short"] for x in dom_res["ovPbis"]}
        rt_map = {x["id"]: x["short"] for x in dom_res["routeItems"]}
        want_ov = {
            "PBI-1": "调研：Stakeholder 自动登记与 --strict 校验",
            "PBI-2": "DSH: thin-shell adapter & config",
            "PBI-3": "方法论分享",
            "PBI-4": "Methodology sharing",
        }
        if ov_map != want_ov:
            failures.append("PBI-110 overview shortOf mismatch: got %r, want %r" % (ov_map, want_ov))
        if rt_map != {"PBI-1": want_ov["PBI-1"], "PBI-2": want_ov["PBI-2"]}:
            failures.append("PBI-110 sprint route shortOf mismatch: got %r" % rt_map)
        sp_goals = dom_res["spNodes"][0]["goals"] if dom_res["spNodes"] else []
        if not sp_goals or sp_goals[0] != "底线可见、规约可控":
            failures.append("PBI-110 goalShort colon truncation regressed: got %r" % sp_goals)
        if dom_res["prodIdeosCount"] != 1 or dom_res["sprintIdeosCount"] != 1 or len(dom_res["ideoPills"]) != 3:
            failures.append("dual-attachment + x._t fallback pill counts mismatch: %r" % dom_res)
        zh_pill = next((p for p in dom_res["ideoPills"] if p["name"] == "看板调研"), None)
        if not zh_pill or zh_pill["href"] != zh_hash:
            failures.append("Chinese IDEO pill hash encoding failed: %r" % zh_pill)
        zh_data = copy.deepcopy(dom_data)
        zh_data["ideos"] = [{
            "id": "sprint-01-alpha/ideo-cropped", "question": "裁剪模式",
            "for": "../SprintBacklog.md", "target": "sprint-01-alpha", "now": "Define",
            "gates": [{"mode": "Empathize", "signed": True, "next": "Define", "text": "Signed"}],
            "source": "working copy", "stale": False,
        }]
        zh_nested, _ = run_node_dom(tpl, zh_data, next_hash="#sprint-01-alpha%2Fideo-cropped")
        nested_card = next((c for c in zh_nested["cards"] if not c["hidden"] and "裁剪模式" in c["text"]), None)
        if not nested_card or not any(l["href"] == "sprint-01-alpha/ideo-cropped/IdeoBacklog.md" for l in nested_card["links"]):
            failures.append("nested IDEO card link must include both validated path segments: %r" % nested_card)
        if dom_res["view"] != "card":
            failures.append("hashchange routing to Chinese IDEO card failed: view=%r" % dom_res["view"])
        visible_cards = [c for c in dom_res["cards"] if not c["hidden"]]
        if len(visible_cards) != 1 or "看板调研" not in visible_cards[0]["typ"]:
            failures.append("Chinese IDEO card did not become uniquely visible: %r" % visible_cards)
        else:
            vc = visible_cards[0]
            want_rel = "ideo-%E7%9C%8B%E6%9D%BF%E8%B0%83%E7%A0%94/IdeoBacklog.md"
            if ("<script>alert(1)</script>" not in vc["text"]
                    or "无独立承诺" in vc["text"]
                    or not any(l["href"] == "#product" for l in vc["links"])
                    or not any(l["href"] == want_rel for l in vc["links"])):
                failures.append("Chinese IDEO card content / retired " + "ideo" + "NoGate / 5-mode Gate / link mismatch: %r" % vc)

        # Sprint 33 (PBI-118 M7-M12 & L6-L8) regressions:
        # 1. M7: URLs separated by `|`, English `Option B:`, equal-length ``... | For: ...`` backticks, and escaped `\|`.
        m7_proj = build_fixture("acme", pathlib.Path(tmp) / "m7case")
        (m7_proj / "scrum/ideo-m7").mkdir(parents=True)
        want_m7_q = (
            r"Compare https://a.example/x | https://b.example/y | Option B: bottom drawer | "
            r"``a | b ` c | For: ../sprint-01-alpha/SprintBacklog.md`` | Escaped \| For: ../fake"
        )
        (m7_proj / "scrum/ideo-m7/IdeoBacklog.md").write_text(
            "# IDEO — M7\n\n"
            "> Question: %s | For: ../ProductBacklog.md | Branch: ideo-m7\n"
            "> Now: Ideate | Variant B: card view\n" % want_m7_q,
            encoding="utf-8",
        )
        m7_ref = reference_data(m7_proj, ACME_SUMM)
        im7 = ideo_data(m7_ref, "ideo-m7")
        cases += 1
        if im7["question"] != want_m7_q or im7["now"] != "Ideate | Variant B: card view" or im7["target"] != "product":
            failures.append("M7 header splitting failed: %r" % im7)
        check("M7 URL/Option B/double-backtick/escaped-pipe header passes", m7_ref, project=m7_proj, forbid_warning=True)

        # 2. M8: `~~~` & 4-backtick fences, empty `> Now:` before `> Waiting for PO:`, `Slice count` / missing separator & real 2-col Slice table.
        m8_proj = build_fixture("acme", pathlib.Path(tmp) / "m8case")
        m8_s1 = m8_proj / "scrum/sprint-01-alpha/SprintBacklog.md"
        m8_s1.write_text(
            "# Sprint Backlog — Sprint 01 (alpha)\n\n"
            "> Started: 2026-11-13 | Branch: sprint-01-alpha\n"
            "> Now:\n"
            "> Waiting for PO: 选择结账配色\n\n"
            "~~~markdown\n"
            "> Now: fenced-tilde-now\n"
            "### 1.1 Sprint Goal\n"
            "| 承诺 | 围栏里的假目标 |\n"
            "| --- | --- |\n"
            "Gate (Why → What): 2026-11-13 — 围栏假放行\n"
            "### 2.1 Map\n"
            "| HMW | PBI |\n"
            "| --- | --- |\n"
            "| 围栏假问题 | PBI-99 |\n"
            "## 3. How\n"
            "| Slice | Actionable Plan |\n"
            "| --- | --- |\n"
            "| ✓ 围栏假切片 | 假 |\n"
            "~~~\n\n"
            "## 1. Why\n\n### 1.1 Sprint Goal\n\n| 承诺 | 订单一眼看清：列表上直接看到每笔订单的状态。 |\n| --- | --- |\n\n"
            "Gate (Why → What): Pending\n\n"
            "## 2. What\n\n### 2.1 Map\n\n"
            "| 步骤 | 说明 |\n| --- | --- |\n| 1 | 非 PBI 列干扰表应被跳过 |\n\n"
            "| HMW | PBI |\n"
            "| --- | --- |\n"
            "| 探索但无直接条目 | — |\n"
            "| 双破折号也跳过 | —— |\n"
            "| 模板占位也跳过 | `<PBI-xxx>` |\n"
            "| 单列残行不崩溃 |\n"
            "| 同格多号切分与保序去重 | `PBI-1`, PBI-3；PBI-1 / PBI-5<br/>— |\n"
            "| 再次出现不重复 | PBI-3 |\n\n"
            "## 3. How\n\n"
            "| Done count | Slice count | Actionable Plan details |\n"
            "| --- | --- | --- |\n"
            "| ✓ | 列名子串干扰表 | 无 |\n\n"
            "| Done | Slice | Actionable Plan |\n"
            "| :---: | --- | --- |\n"
            "| ✓ | (PBI-1, PBI-3, PBI-5) 真切片 | 页面可打开 |\n\n"
            "## 4. Increment\n\n> Now: 第四章引用不应被当作头部 Now\n",
            encoding="utf-8",
        )
        m8_ref = reference_data(m8_proj, ACME_SUMM)
        m8_sp1 = card_data(m8_ref, "sprint-01-alpha")
        cases += 1
        if (m8_sp1["now"] != ""
                or m8_sp1["waiting"] != "选择结账配色"
                or m8_sp1["gates"][0]["signed"]
                or m8_sp1["goal"] != "订单一眼看清：列表上直接看到每笔订单的状态。"
                or m8_sp1["items"] != ["PBI-1", "PBI-3", "PBI-5"]
                or m8_sp1["blocks"] != [{"n": "1", "title": "(PBI-1, PBI-3, PBI-5) 真切片", "done": True}]):
            failures.append("M8 tilde-fence / empty Now / waiting / §2.1 PBI multi-ID & 3-col Slice failed: %r" % m8_sp1)
        check("M8 tilde-fence, empty Now, waiting, §2.1 PBI multi-ID dedup, and exact 3-col Slice headers pass", m8_ref, project=m8_proj, forbid_warning=True)

        # 2b. PBI-122: unregistered `NEW` / `NEW-2` in §2.1 PBI column omitted from items with non-blocking warning.
        new_proj = build_fixture("acme", pathlib.Path(tmp) / "pbi122newcase")
        (new_proj / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
            "# Sprint Backlog — Sprint 01 (alpha)\n\n"
            "> Started: 2026-11-13 | Branch: sprint-01-alpha | PO: SeaPawn | SM: Master | Dev: Dev\n"
            "> Now: What\n"
            "> Waiting for PO: None\n\n"
            "## 1. Why\n\n### 1.1 Sprint Goal\n\n| 承诺 | 订单一眼看清：列表上直接看到每笔订单的状态。 |\n| --- | --- |\n\n"
            "## 2. What\n\n### 2.1 Map\n\n| HMW | PBI |\n| --- | --- |\n"
            "| 既有与新发现并列 | PBI-1, NEW, NEW-2, new |\n\n"
            "## 3. How\n\nGo-ahead: 尚未放行。\n\n## 4. Increment\n\n## 5. Test\n",
            encoding="utf-8",
        )
        new_ref = reference_data(new_proj, ACME_SUMM)
        new_sp1 = card_data(new_ref, "sprint-01-alpha")
        cases += 1
        if new_sp1["items"] != ["PBI-1"]:
            failures.append("PBI-122 NEW placeholder must be omitted from sprint items, got %r" % new_sp1["items"])
        check("PBI-122 unregistered NEW omitted from items and emits warning", new_ref, project=new_proj, want_ok=True, expect_warning="unregistered placeholder")

        # 3. M9: Non-ASCII / Chinese log path present ONLY on another git branch (`git ls-tree -z` + 40-char SHA).
        m9_proj = build_fixture("acme", pathlib.Path(tmp) / "m9zhbranch")

        def git_m9(*a):
            subprocess.run(["git", "-C", str(m9_proj), *a], check=True, capture_output=True)

        git_m9("init", "-q", "-b", "main")
        git_m9("config", "user.email", "t@t")
        git_m9("config", "user.name", "t")
        git_m9("config", "core.quotepath", "true")
        git_m9("add", ".")
        git_m9("commit", "-qm", "base")
        git_m9("checkout", "-qb", "ideo-zh-branch", "main")
        (m9_proj / "scrum/ideo-调研").mkdir(parents=True)
        (m9_proj / "scrum/ideo-调研/IdeoBacklog.md").write_text(
            "# IDEO — 调研\n\n> Question: 非当前分支的中文目录能否被 git ls-tree -z 正常收录？\n> For: ../ProductBacklog.md\n> Now: Empathize\n",
            encoding="utf-8",
        )
        git_m9("add", ".")
        git_m9("commit", "-qm", "add chinese ideo on branch")
        zh_branch_sha = subprocess.run(["git", "-C", str(m9_proj), "rev-parse", "refs/heads/ideo-zh-branch"],
                                       check=True, capture_output=True, text=True).stdout.strip()
        git_m9("checkout", "-q", "main")
        # RM5: create a tag with the exact same short name pointing to main (which lacks scrum/ideo-调研),
        # verifying full %(refname) + %(objectname) avoids `heads/ideo-zh-branch` ambiguity.
        git_m9("tag", "ideo-zh-branch", "main")
        m9_ref = reference_data(m9_proj, ACME_SUMM)
        cases += 1
        izh_br = next((x for x in m9_ref["ideos"] if x["id"] == "ideo-调研"), None)
        if (not izh_br
                or izh_br["source"] != "branch ideo-zh-branch @ " + zh_branch_sha[:7]
                or "git ls-tree -z" not in izh_br["question"]):
            failures.append("M9/RM5 Chinese branch + same-named tag discovery/read failed: %r" % izh_br)
        check("M9/RM5 Chinese branch IDEO path with same-named tag passes check_page", m9_ref, project=m9_proj, forbid_warning=True)

        # 4. M10 + nit-4: Symlink / NTFS junction rejection before reading, without false-flagging cloud reparse tags.
        class _FakeStat:
            def __init__(self, mode, tag=0):
                self.st_mode = mode
                self.st_reparse_tag = tag

        cases += 1
        if (not _is_link_or_junction("x", _FakeStat(stat.S_IFLNK | 0o777, 0))
                or not _is_link_or_junction("x", _FakeStat(stat.S_IFDIR | 0o755, 0xA000000C))
                or not _is_link_or_junction("x", _FakeStat(stat.S_IFDIR | 0o755, 0xA0000003))
                or _is_link_or_junction("x", _FakeStat(stat.S_IFREG | 0o644, 0x9000601A))):
            failures.append("M10/nit-4 _is_link_or_junction tag classification mismatch")

        ext_dir = pathlib.Path(tmp) / "outside-secret-dir"
        ext_dir.mkdir(parents=True)
        (ext_dir / "IdeoBacklog.md").write_text(
            "# SECRET\n\n> Question: OUTSIDE_SECRET_LEAK\n> For: ../ProductBacklog.md\n> Now: Leak\n",
            encoding="utf-8",
        )
        m10_proj = build_fixture("acme", pathlib.Path(tmp) / "m10link")
        link_path = m10_proj / "scrum/ideo-outside"
        linked_ok = False
        if os.name == "nt":
            jr = subprocess.run(["cmd", "/c", "mklink", "/J", str(link_path), str(ext_dir)], capture_output=True)
            linked_ok = jr.returncode == 0
        if not linked_ok:
            try:
                os.symlink(str(ext_dir), str(link_path), target_is_directory=True)
                linked_ok = True
            except OSError:
                linked_ok = False
        cases += 1
        if not linked_ok:
            failures.append("M10 selftest could not create junction or symlink for verification")
        else:
            P_m10 = read_project(m10_proj)
            if "ideo-outside" in P_m10["ideos"] or not any("unsafe symlink or junction" in e for e in P_m10["security_errors"]):
                failures.append("M10 outside link/junction was not blocked: %r" % P_m10)
            check("M10 outside link/junction rejected by check_page", ref, project=m10_proj,
                  want_ok=False, expect="unsafe symlink or junction")

        # 5. M11: Missing template rejected, no `--allow-file-access-from-files`, and `--render` skipped when check_page has errors.
        cases += 3
        errs_notpl, _ = check_page(good, acme, None)
        if not any("missing board template" in e for e in errs_notpl):
            failures.append("M11 missing template_text was not rejected: %r" % errs_notpl)
        tampered_path = pathlib.Path(tmp) / "tampered-board.html"
        tampered_path.write_text(good.replace("flex-wrap:wrap", "flex-wrp:wrap", 1), encoding="utf-8")
        cli_r = subprocess.run(
            [sys.executable, "-X", "utf8", "-I", str(pathlib.Path(__file__).resolve()),
             "check", "--project", str(acme), "--page", str(tampered_path), "--render"],
            capture_output=True, text=True, encoding="utf-8",
        )
        cli_json = json.loads(cli_r.stdout)
        if cli_r.returncode == 0 or cli_json.get("ok") is not False or cli_json.get("render") is not None:
            failures.append("M11 --render did not skip browser on tampered shell: rc=%r out=%r" % (cli_r.returncode, cli_json))
        cli_notpl = subprocess.run(
            [sys.executable, "-X", "utf8", "-I", str(pathlib.Path(__file__).resolve()),
             "check", "--project", str(acme), "--page", str(tampered_path),
             "--template", str(pathlib.Path(tmp) / "no-such-tpl.html"), "--render"],
            capture_output=True, text=True, encoding="utf-8",
        )
        if cli_notpl.returncode == 0 or "no template" not in cli_notpl.stdout:
            failures.append("M11 missing --template CLI check did not fail closed: %r" % cli_notpl.stdout)

        # 6. M12: Reject NaN/Infinity, malformed field types (no uncaught TypeError), duplicate PBI IDs, and later/next misgrouping.
        check("M12 NaN in JSON rejected", page=good.replace('"done": true', '"done": NaN', 1),
              project=acme, want_ok=False, expect="not valid JSON")
        check("M12 Infinity in JSON rejected", page=good.replace('"done": true', '"done": Infinity', 1),
              project=acme, want_ok=False, expect="not valid JSON")
        mutate("M12 boolean closed rejected", lambda d: d["product"].update(closed=True), "product.closed")
        legacy_zero = copy.deepcopy(ref)
        legacy_zero["product"]["closed"] = 0
        check("M12 legacy closed=0 passes", legacy_zero, project=acme, forbid_warning=True)
        mutate("M12 dict inside sprints[0].items rejected cleanly",
               lambda d: d["sprints"][0].update(items=[{"bad": 1}]), "items must be a list of strings")
        mutate("M12 int done in sprint block rejected",
               lambda d: d["sprints"][0]["blocks"][0].update(done=1), "boolean done")
        mutate("M12 string here in product.map rejected",
               lambda d: d["product"]["map"][0].update(here="sprint-01-alpha"), "here must be a list of strings")
        mutate("M12 duplicate PBI ID in page items rejected",
               lambda d: d["items"].append(copy.deepcopy(d["items"][0])), "duplicate id")
        mutate("M12 later item mislabeled next rejected",
               lambda d: next(x for x in d["items"] if x["id"] == "PBI-4").update(group="next"),
               "expected 'later'")
        mutate("M12 next item mislabeled later rejected",
               lambda d: next(x for x in d["items"] if x["id"] == "PBI-3").update(group="later"),
               "expected 'next'")
        dup_log_proj = build_fixture("acme", pathlib.Path(tmp) / "m12duplog")
        dlp = dup_log_proj / "scrum/ProductBacklog.md"
        dlp.write_text(
            dlp.read_text(encoding="utf-8") + "\n## PBI-1: 重复项\n\n- **状态**: 待选\n- **规模**: S\n",
            encoding="utf-8",
        )
        check("M12 duplicate PBI ID in ProductBacklog chapter 3 rejected", ref, project=dup_log_proj,
              want_ok=False, expect="duplicate item id")

        # 7. L6, L7, L8 (+ nit-5): Prototype-key safety (#toString / constructor), long IDEO wrapping & title, PBI-1 vs PBI-10/ISSUE-1/AC-118-1/5-Gate.
        cases += 2
        if not re.search(r"\.ideo-pill\s*\{[^}]*flex-wrap\s*:\s*wrap", tpl) or not re.search(r"\.ideo-row\s*\{[^}]*flex-wrap\s*:\s*wrap", tpl):
            failures.append("L7: .ideo-pill and .ideo-row must allow flex-wrap:wrap")
        if not re.search(r"\.ideo-pill b\s*\{[^}]*overflow-wrap\s*:\s*anywhere", tpl) or not re.search(r"\.ideo-row b\s*\{[^}]*overflow-wrap\s*:\s*anywhere", tpl):
            failures.append("L7: .ideo-pill b and .ideo-row b must set overflow-wrap:anywhere")

        l68_data = copy.deepcopy(zh_ref)
        l68_data["items"] = [
            {"id": "PBI-1", "title": "订单列表徽章", "status": "在 Sprint 01", "size": "S", "group": "sprint"},
            {"id": "PBI-5", "title": "批量重试", "status": "在 Sprint 01", "size": "M", "group": "sprint"},
            {"id": "PBI-10", "title": "订单分页导出", "status": "在 Sprint 01", "size": "M", "group": "sprint"},
        ]
        l68_data["sprints"] = [{
            "id": "sprint-01-alpha",
            "goal": "精确归属：PBI-1、PBI-5 与 PBI-10 不串计数。",
            "now": "施工中",
            "waiting": "None（等待 Developer 提交）",
            "gates": [
                {"id": "why-what", "signed": True, "text": "2026-12-13 — PO"},
                {"id": "what-how", "signed": True, "text": "2026-12-13 — PO"},
                {"id": "how-increment", "signed": False, "text": "Pending"},
                {"id": "increment-test", "signed": False, "text": "Pending"},
                {"id": "test-close", "signed": False, "text": "Pending"},
            ],
            "items": ["PBI-1", "PBI-5", "PBI-10"],
            "blocks": [
                {"n": "1", "title": "完成 PBI-10 导出与 AC-118-1 核验", "done": True},
                {"n": "2", "title": "整理 ISSUE-1 / PBI-1x / PBI-1-2 / OTHER-PBI-1 / x1y / 1-2 / 5-Gate 干扰项", "done": True},
                {"n": "3", "title": "实现PBI-1功能", "done": True},
                {"n": "4", "title": "补 PBI-1：列表徽章", "done": False},
            ],
            "source": "working copy",
        }]
        l68_data["ideos"] = [{
            "id": "ideo-very-long-unbroken-exploration-slug-for-narrow-screen-check",
            "question": "原型键 constructor 与超长短名是否安全？",
            "for": "constructor",
            "target": "constructor",
            "now": "Prototype：验证中",
            "waiting": "",
            "gates": [{"mode": m, "signed": False, "next": "", "text": ""} for m in IDEO_MODES],
            "source": "working copy",
        }]
        l68_dom, _ = run_node_dom(tpl, l68_data, initial_hash="#toString", next_hash="#constructor")
        cases += 6
        vis_l68 = [c for c in l68_dom["cards"] if not c["hidden"]]
        if l68_dom["view"] != "ov" or len(vis_l68) != 1 or "Sprint 01" not in vis_l68[0]["typ"]:
            failures.append("L6 #toString / #constructor hash did not fall back to default card: view=%r cards=%r" % (l68_dom["view"], vis_l68))
        if (len(l68_dom["ideoPills"]) != 1
                or "未挂靠" not in l68_dom["ideoPills"][0]["tag"]
                or not l68_dom["ideoRows"]
                or not l68_dom["ideoRows"][0]["title"].startswith("very-long-unbroken-exploration-slug-for-narrow-screen-check · ")):
            failures.append("L6/L7 constructor target fallback or .ideo-row title failed: pills=%r rows=%r" % (l68_dom["ideoPills"], l68_dom["ideoRows"]))
        rt_prog = {x["id"]: (x["progress"], x["fillWidth"], x["done"]) for x in l68_dom["routeItems"]}
        sp_chips = {x["num"]: x["full"] for x in l68_dom["spNodes"][0]["chips"]}
        if rt_prog.get("PBI-10") != ("✓ 1 / 1 切片", "100%", True) or rt_prog.get("PBI-1") != ("✓ 1 / 2 切片", "50%", False):
            failures.append("L8/RL5 route per-item counts mismatch on PBI-1x/PBI-1-2/OTHER-PBI-1/x1y/Chinese adjacency: %r" % rt_prog)
        if rt_prog.get("PBI-5") != ("", "", False):
            failures.append("Sprint 40 bare-number guard failed: PBI-5 falsely matched 5-Gate: %r" % rt_prog)
        if sp_chips != {"1": False, "5": False, "10": True}:
            failures.append("L8/nit-5 overview chip completion mismatch: %r" % sp_chips)
        if l68_dom["waitBoxes"]:
            failures.append("Non-waiting 'None（等待...）' falsely rendered .wait alert: %r" % l68_dom["waitBoxes"])
        if l68_dom["closedText"] != "":
            failures.append("Retired .closed badge should not render: got %r" % l68_dom["closedText"])

        # 8. Sprint 40/41 (PBI-129, PBI-131, PBI-132): chunked ProductBacklog, retired archive index, legacy migration errors, 5-Gate, IDEO 5-mode loop, Waiting, em-dash name, single-PBI rollup.
        # 8a. Unfilled product-backlog-template.md skips placeholder block cleanly (items=[], no closed key, 0 errors).
        utpl_proj = pathlib.Path(tmp) / "unfilledtpl"
        (utpl_proj / "scrum").mkdir(parents=True)
        (utpl_proj / "scrum/ProductBacklog.md").write_text(
            (REPO / "plugins/ideo-scrum/template/product-backlog-template.md").read_text(encoding="utf-8")
            .replace("<product statement>", "DemoApp — a lean CLI tool.")
            .replace("<Product Goal>", "Ship v1 cleanly."),
            encoding="utf-8",
        )
        utpl_ref = reference_data(utpl_proj, {})
        cases += 2
        if utpl_ref["items"] != [] or "closed" in utpl_ref["product"] or utpl_ref["product"]["name"] != "DemoApp":
            failures.append("Sprint 40/41 unfilled template / em-dash split failed: %r" % utpl_ref)
        check("Sprint 40/41 unfilled product-backlog-template.md passes without closed", utpl_ref, project=utpl_proj, forbid_warning=True)
        utpl_dom, _ = run_node_dom(tpl, utpl_ref)
        cases += 1
        if utpl_dom["closedText"] != "":
            failures.append("No .closed badge should render: %r" % utpl_dom["closedText"])

        # 8b. Full-width Chinese colons & bold-inside colons in flattened chapter 3 + Chinese em-dash product.name + single-PBI rollup + Waiting alert.
        s40_proj = pathlib.Path(tmp) / "s40zh"
        (s40_proj / "scrum/sprint-01-core").mkdir(parents=True)
        (s40_proj / "scrum/ideo-loop").mkdir(parents=True)
        (s40_proj / "scrum/ProductBacklog.md").write_text(
            "# Product Backlog — IDEO-Scrum\n\n"
            "## 1. 产品\n\n### 1.1 Product\n\n| 承诺 | IDEO-Scrum——面向单人与 AI 协同的方法论插件。 |\n| --- | --- |\n\n"
            "### 1.2 Product Goal\n\n| 承诺 | 轻薄产品日志与忠实看板。 |\n| --- | --- |\n\n"
            "## 3. Product Backlog Items\n\n"
            "### PBI-9：全角冒号标题\n\n"
            "- **状态**：在冲刺中\n"
            "- **规模：** M\n"
            "- **位置**：核心模块\n"
            "- **用户故事**：作为用户……\n"
            "- **精化**：支持中文全角冒号与加粗内置冒号。\n\n"
            "### PBI-10: 无估算待选条目\n\n"
            "- **Status**: next\n"
            "- **Size**:\n",
            encoding="utf-8",
        )
        (s40_proj / "scrum/sprint-01-core/SprintBacklog.md").write_text(
            "# Sprint Backlog — Sprint 01 (core)\n\n"
            "> Started: 2026-12-13 | Branch: sprint-01-core\n"
            "> Now: Increment\n"
            "> Waiting for PO: 请确认微决策 A/B\n\n"
            "## 1. Why\n\n### 1.1 Sprint Goal\n\n| 承诺 | 端到端闭环：全部切片完成。 |\n| --- | --- |\n\n"
            "Gate (Why → What): 2026-12-13T17:00:00+08:00 — Approved via timed-waiting\n\n"
            "## 2. What\n\n### 2.2 Refinement\n\n选中条目：PBI-9\n\n"
            "Gate (What → How): 2026-12-13T17:30:00+08:00 — PO 放行（git push 等待收官，节点 <= 6,144 B -> ok）\n\n"
            "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n"
            "| ✓ | 切片一 | 未标 PBI 号的单条目冲刺自动归因 |\n"
            "| ✓ | 切片二 | 全部完成点亮条目 |\n\n"
            "Gate (How → Increment): 2026-12-13T18:00:00+08:00 — Rejected by PO\n"
            "Gate (How → Increment): 2026-12-13T18:05:00+08:00 — PO 批准修订后放行\n\n"
            "## 4. Increment\n\nGate (Increment → Test): 2026-12-13T18:30:00+08:00 — 驳回返工\n\n"
            "## 5. Test\n\nGate (Test → Close): <Pending, or timestamp — decision>\n",
            encoding="utf-8",
        )
        (s40_proj / "scrum/ideo-loop/IdeoBacklog.md").write_text(
            "# IDEO Backlog — loop\n\n"
            "> Opened: 2026-12-13 | Question: 非线性回环门禁末次生效？ | For: ../sprint-01-core/SprintBacklog.md\n"
            "> Now: Prototype 第二轮\n"
            "> Waiting for PO: 选定原型方案\n\n"
            "## 1. Empathize\nGate (Empathize → Define): 2026-12-13 — Done\n"
            "## 2. Define\nGate (Define → Prototype): 2026-12-13 — Skipped Ideate\n"
            "## 4. Prototype\nGate (Prototype → Test): 2026-12-13T10:00:00+08:00 — Round 1\n"
            "Gate (Prototype → Test): Pending\n"
            "## 5. Test\nGate (Test → <Next mode or Close>): Pending\n",
            encoding="utf-8",
        )
        s40_ref = reference_data(s40_proj, {})
        cases += 8
        if s40_ref["product"]["name"] != "IDEO-Scrum" or "closed" in s40_ref["product"]:
            failures.append("Sprint 40/41 product.name em-dash or retired closed key failed: %r" % s40_ref["product"])
        if len(s40_ref["items"]) != 2 or s40_ref["items"][0]["size"] != "M" or s40_ref["items"][1]["size"] != "":
            failures.append("Sprint 40 full-width / bold-inside / blank size parse failed: %r" % s40_ref["items"])
        sp_g = s40_ref["sprints"][0]["gates"]
        if [g["signed"] for g in sp_g] != [True, True, True, False, False]:
            failures.append("Sprint 40 5-Gate timed-waiting/last-match-wins/refusal parse failed: %r" % sp_g)
        id_g = s40_ref["ideos"][0]["gates"]
        if ([(g["mode"], g["signed"], g["next"]) for g in id_g]
                != [("Empathize", True, "Define"), ("Define", True, "Prototype"),
                    ("Prototype", False, "Test"), ("Test", False, "")]):
            failures.append("Sprint 40 IDEO cropped-mode Gate last-match-wins failed: %r" % id_g)
        check("Sprint 40 full zh/en chunked log + 5-Gate + IDEO loop passes", s40_ref, project=s40_proj, forbid_warning=True)
        mutate("Sprint 40 unsplit em-dash product.name rejected",
               lambda d: d["product"].update(name="IDEO-Scrum——面向单人与 AI 协同的方法论插件。"),
               "not split at the product statement delimiter", base=s40_ref, project=s40_proj)
        mutate("Sprint 40 sprint gate signed flip rejected",
               lambda d: d["sprints"][0]["gates"][0].update(signed=False),
               "sprint sprint-01-core gates", base=s40_ref, project=s40_proj)
        mutate("Sprint 40 sprint waiting tampered rejected",
               lambda d: d["sprints"][0].update(waiting="None"),
               "sprint sprint-01-core waiting", base=s40_ref, project=s40_proj)
        mutate("Sprint 40 IDEO gate tampered rejected",
               lambda d: d["ideos"][0]["gates"][0].update(next="Ideate"),
               "ideo ideo-loop gates", base=s40_ref, project=s40_proj)
        s40_dom, _ = run_node_dom(tpl, s40_ref)
        if (len(s40_dom["waitBoxes"]) != 2
                or "请确认微决策 A/B" not in s40_dom["waitBoxes"][0]
                or "选定原型方案" not in s40_dom["waitBoxes"][1]):
            failures.append("Sprint 40 Waiting for PO banners missing: %r" % s40_dom["waitBoxes"])
        if not s40_dom["routeItems"] or not s40_dom["routeItems"][0]["done"] or s40_dom["routeItems"][0]["progress"] != "✓ 2 / 2 切片":
            failures.append("Sprint 40 single-PBI rollup + .pn.done failed: %r" % s40_dom["routeItems"])
        if not s40_dom["spNodes"][0]["chips"][0]["full"] or "Gate 3/5" not in s40_dom["spNodes"][0]["metaText"]:
            failures.append("Sprint 40 overview single-PBI chip / Gate 3/5 badge failed: %r" % s40_dom["spNodes"][0])
        if len(s40_dom["gateStrips"]) != 2 or len(s40_dom["gateStrips"][0]) != 5 or len(s40_dom["gateStrips"][1]) != 4:
            failures.append("Sprint 40 Sprint/IDEO cropped-mode DOM strips count mismatch: %r" % s40_dom["gateStrips"])

        # 8c. Legacy unmigrated format hard errors (7-col directly under ## 3, inline 3.2, legacy 3.1, unpromoted ####, unnumbered subheads, 4-col How, 3-col Slice).
        leg7 = build_fixture("acme", pathlib.Path(tmp) / "leg7")
        (leg7 / "scrum/ProductBacklog.md").write_text(
            "## 1.1 Product\n| Commitment | X: y |\n| --- | --- |\n## 1.2 Product Goal\n| Commitment | G |\n| --- | --- |\n"
            "## 3. Product Backlog Items\n| # | Title | User story | Place | Status | Size | Refinement |\n| --- | --- | --- | --- | --- | --- | --- |\n| PBI-1 | Old | s | p | next | S | r |\n",
            encoding="utf-8",
        )
        check("Sprint 40/42 legacy 7-column table directly under ## 3 rejected with migration hint", ref, project=leg7,
              want_ok=False, expect="legacy table format")

        for tag_31, body_31 in (
            ("under_h2_en", "## 3. Product Backlog Items\n### 3.1 Current items\n#### PBI-1: Old\n- **Status**: next\n"),
            ("under_h2_zh", "## 3. Product Backlog Items\n### 3.1 当前的 PBI\n#### PBI-1: 旧项\n- **状态**: 待选\n"),
            ("standalone_h3", "### 3.1 Current items\n#### PBI-1: Old\n- **Status**: next\n"),
            ("standalone_h2", "## 3.1 Current items\n### PBI-1: Old\n- **Status**: next\n"),
        ):
            p31 = build_fixture("acme", pathlib.Path(tmp) / ("leg31_" + tag_31))
            (p31 / "scrum/ProductBacklog.md").write_text(
                "## 1.1 Product\n| Commitment | X: y |\n| --- | --- |\n## 1.2 Product Goal\n| Commitment | G |\n| --- | --- |\n" + body_31,
                encoding="utf-8",
            )
            check("Sprint 42 legacy 3.1 (%s) rejected with migration hint" % tag_31, ref, project=p31,
                  want_ok=False, expect="legacy section 3.1")

        for tag_sub, h_sub in (
            ("en_cur", "### Current items"),
            ("en_done", "### Done and closed"),
            ("zh_cur", "### 当前的 PBI"),
            ("zh_cur_items", "### 当前条目"),
            ("zh_existing", "### 现有条目"),
        ):
            psub = build_fixture("acme", pathlib.Path(tmp) / ("legsub_" + tag_sub))
            (psub / "scrum/ProductBacklog.md").write_text(
                "## 1.1 Product\n| Commitment | X: y |\n| --- | --- |\n## 1.2 Product Goal\n| Commitment | G |\n| --- | --- |\n"
                "## 3. Product Backlog Items\n" + h_sub + "\n#### PBI-1: Old\n- **Status**: next\n",
                encoding="utf-8",
            )
            check("Sprint 42 residual unnumbered subheading (%s) rejected" % tag_sub, ref, project=psub,
                  want_ok=False, expect="legacy subsection heading")

        ph4_only = build_fixture("acme", pathlib.Path(tmp) / "leg_h4_only")
        (ph4_only / "scrum/ProductBacklog.md").write_text(
            "## 1.1 Product\n| Commitment | X: y |\n| --- | --- |\n## 1.2 Product Goal\n| Commitment | G |\n| --- | --- |\n"
            "## 3. Product Backlog Items\n#### PBI-1: Unpromoted card\n- **Status**: next\n",
            encoding="utf-8",
        )
        check("Sprint 42 standalone unpromoted #### PBI card rejected", ref, project=ph4_only,
              want_ok=False, expect="unpromoted item heading")

        ph4_mix = build_fixture("acme", pathlib.Path(tmp) / "leg_h4_mix")
        (ph4_mix / "scrum/ProductBacklog.md").write_text(
            "## 1.1 Product\n| Commitment | X: y |\n| --- | --- |\n## 1.2 Product Goal\n| Commitment | G |\n| --- | --- |\n"
            "## 3. Product Backlog Items\n"
            "### PBI-1: Valid\n- **Status**: next\n"
            "#### PBI-2：漏升标题\n- **状态**：待选\n",
            encoding="utf-8",
        )
        check("Sprint 42 mixed ### PBI-1 + unpromoted #### PBI-2 rejected", ref, project=ph4_mix,
              want_ok=False, expect="unpromoted item heading")

        # R3: verify short-circuit suppresses secondary "the log lists []" noise and uses self-contained template reference
        r3_errs, _ = check_page(make_page(ref, tpl), ph4_only, template_text=tpl)
        cases += 1
        if any("the log lists []" in e for e in r3_errs) or not any("ideo-scrum's product-backlog-template.md" in e for e in r3_errs):
            failures.append("R3 format_errors short-circuit or self-contained template hint failed: %r" % r3_errs)

        # R3: Refinement #### 1：备选 / #### FB-014： / non-bold - 位置： stay valid; #### PBI-2 / bold Status rejected
        ref_ok = build_fixture("acme", pathlib.Path(tmp) / "r3_ref_ok")
        (ref_ok / "scrum/ProductBacklog.md").write_text(
            "# Product Backlog\n\n## 1.1 Product\n| Commitment | Bolt: fast widget |\n| --- | --- |\n"
            "## 1.2 Product Goal\n| Commitment | Ship clean |\n| --- | --- |\n"
            "## 3. Product Backlog Items\n"
            "### PBI-1: Alpha item\n"
            "- **状态**：在冲刺中\n- **规模**：S\n- **位置**：核心\n- **用户故事**：故事\n"
            "- **精化**：说明\n"
            "#### 1：备选路线\n- 位置：模块 A（非粗体）\n"
            "#### FB-014：用户反馈原文\n- 记录内容\n",
            encoding="utf-8",
        )
        (ref_ok / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
            "# Sprint 01\n> Now: Build | Waiting for PO: None\n\n"
            "### 1.1 Sprint Goal\n| Commitment | Fast delivery |\n| --- | --- |\n"
            "Gate (Why → What): 2026-12-22 — PO approved\n\n"
            "## 2. What\nSelected PBIs: PBI-1\n\n"
            "## 3. How\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | Step one (PBI-1) | done |\n",
            encoding="utf-8",
        )
        shutil.rmtree(ref_ok / "scrum/sprint-02-beta")
        shutil.rmtree(ref_ok / "scrum/ideo-checkout-flow")
        ref_ok_data = reference_data(ref_ok, {}, generated="2026-12-22 13:40")
        check("R3 Refinement #### 1：/#### FB-014：/non-bold - 位置： allowed", ref_ok_data, project=ref_ok, forbid_warning=True)

        ref_bad_pbi = build_fixture("acme", pathlib.Path(tmp) / "r3_ref_bad_pbi")
        (ref_bad_pbi / "scrum/ProductBacklog.md").write_text(
            (ref_ok / "scrum/ProductBacklog.md").read_text("utf-8") + "\n#### PBI-2：漏升标题\n",
            encoding="utf-8",
        )
        check("R3 Refinement #### PBI-2： without fields still rejected", ref_ok_data, project=ref_bad_pbi,
              want_ok=False, expect="unpromoted item heading")

        ref_bad_status = build_fixture("acme", pathlib.Path(tmp) / "r3_ref_bad_status")
        (ref_bad_status / "scrum/ProductBacklog.md").write_text(
            (ref_ok / "scrum/ProductBacklog.md").read_text("utf-8") + "\n#### CardX: 漏升卡片\n- **状态**：待选\n",
            encoding="utf-8",
        )
        check("R3 Refinement #### with bold Status rejected", ref_ok_data, project=ref_bad_status,
              want_ok=False, expect="unpromoted item heading")

        leg32 = build_fixture("acme", pathlib.Path(tmp) / "leg32")
        (leg32 / "scrum/ProductBacklog.md").write_text(
            (leg32 / "scrum/ProductBacklog.md").read_text(encoding="utf-8")
            + "\n## 3.2 Done and closed\n\n| # | Title | Result | Source |\n| --- | --- | --- | --- |\n",
            encoding="utf-8",
        )
        check("Sprint 40 legacy inline §3.2 rejected with migration hint", ref, project=leg32,
              want_ok=False, expect="legacy section 3.2")

        leg4h = build_fixture("acme", pathlib.Path(tmp) / "leg4h")
        (leg4h / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
            re.sub(
                r"## 3\. How[\s\S]*?(?=## 4\.)",
                "## 3. How\n\n| # | Work item | Output | Done when |\n| --- | --- | --- | --- |\n| 1 | Old | out | ✓ ok |\n\n",
                (leg4h / "scrum/sprint-01-alpha/SprintBacklog.md").read_text(encoding="utf-8"),
            ),
            encoding="utf-8",
        )
        check("Sprint 40 legacy 4-column How table rejected with migration hint", ref, project=leg4h,
              want_ok=False, expect="legacy 4-column Work item")

        bad3s = build_fixture("acme", pathlib.Path(tmp) / "bad3s")
        (bad3s / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
            re.sub(
                r"## 3\. How[\s\S]*?(?=## 4\.)",
                "## 3. How\n\n| Slice | Actionable Plan | Status |\n| --- | --- | --- |\n| A | plan | done |\n\n",
                (bad3s / "scrum/sprint-01-alpha/SprintBacklog.md").read_text(encoding="utf-8"),
            ),
            encoding="utf-8",
        )
        check("Sprint 40/49 invalid 3-column Slice | Actionable Plan | Status schema rejected", ref, project=bad3s,
              want_ok=False, expect="invalid Slice table schema")

        # 8d. Sprint 41 (PBI-132): even if a legacy uncleaned archive directory exists, board ignores it cleanly and template never renders .closed.
        s41_legacy = build_fixture("acme", pathlib.Path(tmp) / "s41_legacy_ign")
        (s41_legacy / LEGACY_SPRINT_ARCHIVE_DIR).mkdir(parents=True, exist_ok=True)
        (s41_legacy / LEGACY_SPRINT_ARCHIVE_DIR / "README.md").write_text("# Legacy free prose\n", encoding="utf-8")
        s41_ref = reference_data(s41_legacy, ACME_SUMM, generated="2026-12-14 21:00")
        cases += 2
        if "closed" in s41_ref["product"]:
            failures.append("Sprint 41 should not emit product.closed: %r" % s41_ref["product"])
        check("Sprint 41 ignores leftover legacy archive README cleanly", s41_ref, project=s41_legacy, forbid_warning=True)
        s41_dom_in = copy.deepcopy(s41_ref)
        s41_dom_in["product"]["closed"] = 5
        s41_dom, _ = run_node_dom(tpl, s41_dom_in)
        if s41_dom["closedText"] != "":
            failures.append("Sprint 41 template must not render .closed even with legacy closed field: %r" % s41_dom["closedText"])

        # 8f. R3: Role-prefixed & CJK/EN Gate refusals stay unsigned; signed PO approvals with 等待/timed-waiting stay signed.
        r3_unsigned = [
            "2026-12-13 — PO 驳回返工",
            "2026-12-13 — PO: 退回返工",
            "2026-12-13 — 退回返工",
            "2026-12-13 — 未通过",
            "2026-12-13 — 否决",
            "2026-12-13 — PO rejected",
            "2026-12-13 — Master returned for rework",
            "2026-12-13 — SM: rework needed",
            "2026-12-13 — PO驳回：缺测试",
        ]
        r3_signed = [
            "2026-12-13 — PO 放行（git push 等待收官）",
            "2026-12-13 — timed-waiting expired, Master advanced default",
            "2026-12-13 — 限时等待超时自动推进默认方案",
            "2026-12-13 — PO 批准（含 <= 6,144 B 与 ->）",
        ]
        cases += 1
        bad_r3 = [s for s in r3_unsigned if is_gate_signed(s)] + [s for s in r3_signed if not is_gate_signed(s)]
        if bad_r3:
            failures.append("R3 is_gate_signed misclassified: %r" % bad_r3)

        # 8g. R7: Paired-bold fields & Gates, ## 3 strict item_lvls (#### inside Refinement safe), optional Size, orphan field error,
        # numeric IDs with explicit delimiter, product.name colon check, Sprint full-width colon warning, and **None** waiting.
        r7_proj = build_fixture("acme", pathlib.Path(tmp) / "r7_ok")
        (r7_proj / "scrum/ProductBacklog.md").write_text(
            "# Product Backlog\n\n## 1.1 Product\n| Commitment | Bolt: fast widget |\n| --- | --- |\n"
            "## 1.2 Product Goal\n| Commitment | Ship clean |\n| --- | --- |\n"
            "## 3. Product Backlog Items\n\n"
            "### #1: Alpha item\n"
            "- **Status**: **next**\n"
            "- **Place**: Core\n"
            "- **Refinement**: notes\n"
            "#### Sub-note inside Refinement\n"
            "- bullet under sub-note\n\n"
            "### 2 — Beta item\n"
            "- **状态**：**在冲刺中**\n"
            "- **规模**：S\n",
            encoding="utf-8",
        )
        (r7_proj / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
            "# Sprint 01\n> Now: Build | Waiting for PO: **None**（施工中）\n\n"
            "### 1.1 Sprint Goal\n| Commitment | Fast delivery |\n| --- | --- |\n"
            "**Gate (Why → What)**: **2026-12-13 — PO approved**\n\n"
            "## 2. What\nSelected PBIs: 2\n\n"
            "## 3. How\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | Step one (2) | done |\n| | Step two | todo |\n",
            encoding="utf-8",
        )
        shutil.rmtree(r7_proj / "scrum/sprint-02-beta")
        shutil.rmtree(r7_proj / "scrum/ideo-checkout-flow")
        r7_ref = reference_data(r7_proj, {}, generated="2026-12-13 18:00")
        cases += 1
        r7_items = [(it["id"], it["status"], it["size"]) for it in r7_ref["items"]]
        if (r7_items != [("#1", "**next**", ""), ("2", "**在冲刺中**", "S")]
                or r7_ref["sprints"][0]["gates"][0]["text"] != "**2026-12-13 — PO approved**"
                or not r7_ref["sprints"][0]["gates"][0]["signed"]):
            failures.append("R7 paired-bold / strict item_lvls / optional Size / numeric ID failed: items=%r gates=%r" % (r7_items, r7_ref["sprints"][0]["gates"]))
        check("R7 paired-bold, strict H2->H3 item_lvls, optional Size, numeric IDs pass", r7_ref, project=r7_proj, forbid_warning=True)
        # Sprint 42 code-fence immunity: legacy 3.1 and #### PBI-99 inside fenced markdown block are ignored.
        cf_proj = build_fixture("acme", pathlib.Path(tmp) / "s42_fence")
        (cf_proj / "scrum/ProductBacklog.md").write_text(
            "# Product Backlog\n\n## 1.1 Product\n| Commitment | Bolt: fast widget |\n| --- | --- |\n"
            "## 1.2 Product Goal\n| Commitment | Ship clean |\n| --- | --- |\n"
            "## 2. Context\n```markdown\n### 3.1 Current items\n#### PBI-99: Example\n```\n"
            "## 3. Product Backlog Items\n"
            "### #1: Alpha item\n- **Status**: **next**\n- **Place**: Core\n"
            "- **Refinement**:\n```markdown\n### 3.1 Old\n#### PBI-99: Sample\n```\n"
            "#### Sub-note inside Refinement\n- bullet under sub-note\n\n"
            "### 2 — Beta item\n- **状态**：**在冲刺中**\n- **规模**：S\n",
            encoding="utf-8",
        )
        shutil.copytree(r7_proj / "scrum/sprint-01-alpha", cf_proj / "scrum/sprint-01-alpha", dirs_exist_ok=True)
        shutil.rmtree(cf_proj / "scrum/sprint-02-beta")
        shutil.rmtree(cf_proj / "scrum/ideo-checkout-flow")
        cf_ref = reference_data(cf_proj, {}, generated="2026-12-22 13:00")
        check("Sprint 42 fenced legacy 3.1 and #### PBI-99 ignored cleanly", cf_ref, project=cf_proj, forbid_warning=True)
        # R7: **None** waiting stays hidden in DOM; single-PBI mixed 1/2 slices NOT marked 100% done!
        r7_dom, _ = run_node_dom(tpl, r7_ref)
        cases += 1
        if r7_dom["waitBoxes"] or r7_dom["routeItems"][0]["done"] or r7_dom["routeItems"][0]["progress"] != "✓ 1 / 2":
            failures.append("R7/R8 **None** waiting or single-PBI mixed slice attribution failed: wait=%r route=%r" % (r7_dom["waitBoxes"], r7_dom["routeItems"]))

        # R7 negative: product.name containing colon delimiter rejected
        r7_bad_name = copy.deepcopy(r7_ref)
        r7_bad_name["product"]["name"] = "Bolt: fast widget"
        check("R7 product.name unsplit at colon rejected", r7_bad_name, project=r7_proj, want_ok=False, expect="was not split")

        # R7 negative: orphan field outside any item heading rejected; plain numeric space heading rejected
        r7_orphan = build_fixture("acme", pathlib.Path(tmp) / "r7_orphan")
        (r7_orphan / "scrum/ProductBacklog.md").write_text(
            "## 1.1 Product\n| Commitment | Bolt: x |\n| --- | --- |\n## 1.2 Product Goal\n| Commitment | G |\n| --- | --- |\n"
            "## 3. Product Backlog Items\n- **Status**: next\n",
            encoding="utf-8",
        )
        check("R7 orphan PBI field outside heading rejected", r7_ref, project=r7_orphan, want_ok=False, expect="orphan field")

        r7_bad_num = build_fixture("acme", pathlib.Path(tmp) / "r7_badnum")
        (r7_bad_num / "scrum/ProductBacklog.md").write_text(
            "## 1.1 Product\n| Commitment | Bolt: x |\n| --- | --- |\n## 1.2 Product Goal\n| Commitment | G |\n| --- | --- |\n"
            "## 3. Product Backlog Items\n### 2026 sprint notes\n- **Status**: next\n",
            encoding="utf-8",
        )
        check("R7 space-only numeric heading rejected as malformed", r7_ref, project=r7_bad_num, want_ok=False, expect="malformed item heading")

        # R7 Sprint header full-width colon warning + PBI-148 strict col-2 tick rejection
        r7_fw = build_fixture("acme", pathlib.Path(tmp) / "r7_fw")
        (r7_fw / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
            "# Sprint 01\n> Now：开发中 | Waiting for PO：选择方案\n\n"
            "### 1.1 Sprint Goal\n| 承诺 | 目标 |\n| --- | --- |\n"
            "## 2. What\n选中条目：PBI-1\n\n"
            "## 3. How\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | 正常切片 (PBI-1) | 计划 |\n",
            encoding="utf-8",
        )
        r7_fw_ref = reference_data(r7_fw, ACME_SUMM, generated="2026-12-13 18:00")
        check("R7 Sprint full-width header colon emits warning", r7_fw_ref, project=r7_fw, expect_warning="full-width colon")

        r8_col2_tick = build_fixture("acme", pathlib.Path(tmp) / "r8_col2_tick")
        (r8_col2_tick / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
            "# Sprint 01\n> Now: 开发中 | Waiting for PO: None\n\n"
            "### 1.1 Sprint Goal\n| 承诺 | 目标 |\n| --- | --- |\n"
            "## 2. What\n选中条目：PBI-1\n\n"
            "## 3. How\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | ✔ 近似勾号 (PBI-1) | 计划 |\n| | ✓无空格 (PBI-1) | 计划 |\n",
            encoding="utf-8",
        )
        check("PBI-148 near-miss/glued tick in Slice column rejected as format error", r7_fw_ref, project=r8_col2_tick,
              want_ok=False, expect="completion mark found in Slice title")

        # 8h. R8: .metro li.br.here emits combined class "br here" and default reference_data() stamps current UTC+8 time.
        br_data = copy.deepcopy(ref)
        br_data["product"]["map"] = [
            {"text": "下单", "here": ["sprint-01-alpha"]},
            {"text": "发货", "branch": True, "here": ["sprint-02-beta"]},
        ]
        br_dom, _ = run_node_dom(tpl, br_data)
        cases += 1
        if not any(m["cls"] == "br here" and "发货" in m["text"] for m in br_dom["metroStops"]):
            failures.append("R8 branch map stop with here missing combined 'br here' class: %r" % br_dom["metroStops"])
        live_gen = _live_ref(acme, ACME_SUMM)["generated"]
        cases += 1
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", live_gen):
            failures.append("R8 default reference_data() generated timestamp malformed: %r" % live_gen)

        # 8i. PBI-138: standalone scrum/ideo-*/ holding offloaded sibling subfolders (sketches/, prototype/) parses IdeoBacklog.md cleanly without noise.
        sub_ideo = build_fixture("acme", pathlib.Path(tmp) / "pbi138_sub_ideo")
        (sub_ideo / "scrum/ideo-summary-ext/sketches").mkdir(parents=True)
        (sub_ideo / "scrum/ideo-summary-ext/prototype").mkdir(parents=True)
        (sub_ideo / "scrum/ideo-summary-ext/IdeoBacklog.md").write_text(
            "# IDEO Backlog — Summary Only\n\n"
            "> Opened: 2026-12-22 | Question: 如何精简主日志并外置发散材料？ | For: ../ProductBacklog.md | Owner: SeaPawn | Now: Prototype 测试中 | Waiting for PO: None\n\n"
            "## 1. Empathize\n精简共情摘要（详稿见 `sketches/scan-cards.md`）。\n\n"
            "Gate (Empathize → Define): 2026-12-22 — PO 放行\n\n"
            "## 2. Define\n\n### 2.1 Point of View\n| User | Need | Insight |\n| --- | --- | --- |\n| PO | 一眼读清主日志 | 原始发散池淹没决策 |\n\n"
            "### 2.2 How Might We\n| # | How Might We |\n| --- | --- |\n| HMW-1 | 如何把候选方案全文外置同夹子目录？ |\n\n"
            "Gate (Define → Ideate): 2026-12-22 — PO 放行\n\n"
            "## 3. Ideate\n选定方向 A 进原型（候选全文见 `sketches/candidates.md`）。\n\n"
            "Gate (Ideate → Prototype): 2026-12-22 — PO 放行\n\n"
            "## 4. Prototype\n外置脚本见 `prototype/mock.py`。\n\n"
            "Gate (Prototype → Test): Pending\n\n"
            "## 5. Test\n\nGate (Test → Close): Pending\n",
            encoding="utf-8",
        )
        (sub_ideo / "scrum/ideo-summary-ext/sketches/scan-cards.md").write_text(
            "# Cross-Domain Reference Scan\n> Question: 子目录卡片不应覆盖主日志 Question | For: ../wrong\n",
            encoding="utf-8",
        )
        (sub_ideo / "scrum/ideo-summary-ext/sketches/candidates.md").write_text(
            "# Full Candidate Sketches\nGate (Prototype → Close): 2026-12-22 — 子目录伪造门禁不应被读取\n",
            encoding="utf-8",
        )
        (sub_ideo / "scrum/ideo-summary-ext/prototype/mock.py").write_text("print('disposable prototype')\n", encoding="utf-8")
        sub_ideo_ref = reference_data(sub_ideo, ACME_SUMM, generated="2026-12-22 16:45")
        sub_entry = ideo_data(sub_ideo_ref, "ideo-summary-ext")
        cases += 1
        if (
            not sub_entry
            or sub_entry["question"] != "如何精简主日志并外置发散材料？"
            or sub_entry["gates"][3]["signed"] is not False
            or any("sketches" in x["id"] or "prototype" in x["id"] for x in sub_ideo_ref["ideos"])
        ):
            failures.append("PBI-138 subfolder IDEO isolation failed: %r" % sub_entry)
        check("PBI-138 scrum/ideo-*/ with sketches/ and prototype/ subfolders passes cleanly", sub_ideo_ref, project=sub_ideo, forbid_warning=True)

        # 8j. Sprint 48 (PBI-145): IdeoBacklog.md with ### Proposal / ### 方案 passes (and logs without ### Proposal remain backward-compatible);
        # closing by deleting IdeoBacklog.md + merged local ideo-<suffix> branch while retaining unapplied scrum/ideo-<suffix>/prototype/*
        # emits 0 errors, 0 warnings, and 0 ghost ideos capsules (whereas leaving the unmerged/uncleaned branch alive resurrects the capsule).
        prop_proj = build_fixture("acme", pathlib.Path(tmp) / "pbi145_proposal_and_retained_proto")
        shutil.rmtree(prop_proj / "scrum/ideo-checkout-flow")
        (prop_proj / "scrum/ideo-active-prop/prototype").mkdir(parents=True)
        (prop_proj / "scrum/ideo-active-prop/IdeoBacklog.md").write_text(
            "# IDEO Backlog — Inline Proposal\n\n"
            "> Opened: 2026-12-24 | Question: 内联 ### Proposal 与保留未应用原型是否兼容？ | For: ../ProductBacklog.md | Owner: SeaPawn | Now: Ideate 收口 | Waiting for PO: None\n\n"
            "## 1. Empathize\n内联记录关键用户故事。\n\nGate (Empathize → Define): 2026-12-24 — PO 放行\n\n"
            "## 2. Define\n\n### 2.1 Point of View\n| User | Need | Insight |\n| --- | --- | --- |\n| PO | 内联读完探索脉络 | 跨多文件翻阅破坏心流 |\n\n"
            "### 2.2 How Might We\n| # | How Might We |\n| --- | --- |\n| HMW-1 | 如何在主日志内联呈现独立方案卡？ |\n\n"
            "Gate (Define → Ideate): 2026-12-24 — PO 放行\n\n"
            "## 3. Ideate\n跨领域先例与隔离发散碰撞品味底线。\n\n### Proposal\n- **Lane A (Rational choice)**: 纯骨架 `### Proposal`。\n- **Lane B (Most likely to delight)**: 原型留存免幽灵胶囊。\n\n"
            "Gate (Ideate → Prototype): 2026-12-24 — PO 选定合流方案\n\n"
            "## 4. Prototype\n原型位于 `prototype/card.html`。\n\nGate (Prototype → Test): Pending\n\n"
            "## 5. Test\n\nGate (Test → Close): Pending\n",
            encoding="utf-8",
        )
        (prop_proj / "scrum/ideo-active-prop/prototype/card.html").write_text("<!doctype html><title>Prototype</title>\n", encoding="utf-8")
        prop_ref = reference_data(prop_proj, ACME_SUMM, generated="2026-12-24 10:40")
        check("Sprint 48 IdeoBacklog.md with unnumbered ### Proposal passes cleanly", prop_ref, project=prop_proj, forbid_warning=True)

        p145_home = pathlib.Path(tmp) / "p145_home"
        p145_home.mkdir(parents=True, exist_ok=True)
        p145_env = _clean_git_env(p145_home)

        def git_p145(*a):
            subprocess.run(["git", "-C", str(prop_proj), *a], check=True, capture_output=True, env=p145_env)

        git_p145("init", "-q", "-b", "main")
        git_p145("config", "user.email", "t@t")
        git_p145("config", "user.name", "t")
        shutil.rmtree(prop_proj / "scrum/ideo-active-prop")
        git_p145("add", ".")
        git_p145("commit", "-qm", "base main")

        # Open standalone IDEO discovery on branch ideo-retained-proto with both IdeoBacklog.md and prototype/*
        git_p145("checkout", "-qb", "ideo-retained-proto", "main")
        (prop_proj / "scrum/ideo-retained-proto/prototype").mkdir(parents=True)
        (prop_proj / "scrum/ideo-retained-proto/IdeoBacklog.md").write_text(
            "# IDEO Backlog — Retained Prototype\n\n"
            "> Opened: 2026-12-24 | Question: 收口删日志留原型会否冒出幽灵胶囊？ | For: ../ProductBacklog.md | Now: Close | Waiting for PO: None\n\n"
            "## 3. Ideate\n\n### 方案\n保留 `prototype/experiment.html` 供后续冲刺参考。\n\nGate (Ideate → Close): 2026-12-24 — PO 拍板收口留存原型\n",
            encoding="utf-8",
        )
        (prop_proj / "scrum/ideo-retained-proto/prototype/experiment.html").write_text(
            "<!-- > Question: DECOY_PROTOTYPE_QUESTION | For: ../ProductBacklog.md -->\n<h1>Unapplied Prototype</h1>\n",
            encoding="utf-8",
        )
        (prop_proj / "scrum/ideo-retained-proto/prototype/README.md").write_text(
            "# Prototype Notes\n> Question: DECOY_MD_IN_PROTOTYPE\nGate (Prototype → Close): 2026-12-24 — decoy\n",
            encoding="utf-8",
        )
        git_p145("add", ".")
        git_p145("commit", "-qm", "ideo discovery with prototype")

        # Closeout on main: merge branch, delete closed IdeoBacklog.md while keeping scrum/ideo-retained-proto/prototype/*
        git_p145("checkout", "-q", "main")
        git_p145("merge", "--ff-only", "ideo-retained-proto")
        (prop_proj / "scrum/ideo-retained-proto/IdeoBacklog.md").unlink()
        git_p145("add", "-A", "scrum/ideo-retained-proto")
        git_p145("commit", "-qm", "close ideo-retained-proto keeping unapplied prototype")

        # Negative control: BEFORE deleting local branch ideo-retained-proto, branch scan resurrects the closed log
        pre_branch_del_ref = reference_data(prop_proj, ACME_SUMM, generated="2026-12-24 10:41")
        cases += 1
        if not any(x["id"] == "ideo-retained-proto" and x["source"].startswith("branch ideo-retained-proto @ ") for x in pre_branch_del_ref["ideos"]):
            failures.append("Sprint 48 negative control expected leftover local ideo branch to surface before git branch -d: %r" % pre_branch_del_ref["ideos"])

        # Delete merged local branch ideo-retained-proto with -d (proving merged-branch precondition) -> retained prototype/* on main produces 0 ghost ideos capsules, 0 errors, 0 warnings!
        git_p145("branch", "-d", "ideo-retained-proto")
        prev_git_dir = os.environ.get("GIT_DIR")
        os.environ["GIT_DIR"] = str(pathlib.Path(tmp) / "poisoned_caller_git_dir")
        try:
            post_close_ref = reference_data(prop_proj, ACME_SUMM, generated="2026-12-24 10:42")
        finally:
            if prev_git_dir is None:
                os.environ.pop("GIT_DIR", None)
            else:
                os.environ["GIT_DIR"] = prev_git_dir
        cases += 1
        if post_close_ref["ideos"] != [] or not (prop_proj / "scrum/ideo-retained-proto/prototype/experiment.html").is_file():
            failures.append("Sprint 48 retained prototype-only ideo-*/ emitted ghost ideos capsule or lost prototype: %r" % post_close_ref["ideos"])
        check("Sprint 48 closed IdeoBacklog.md + deleted branch + retained scrum/ideo-*/prototype/* passes with 0 warnings", post_close_ref, project=prop_proj, forbid_warning=True)

        # 8k. Sprint 49 (PBI-148): Hardened 3-column `| Done | Slice | Actionable Plan |` extraction & known-ID attribution matrix
        # (1) Empty skeleton, placeholder row, read-only `-`/`—` pending cells, outer-pipeless GFM, inline ```foo``` before Ch 3, even `\\|` backslash, and below-table backticked `| Slice | Actionable Plan |` bullets
        b_empty, e_empty, w_empty = how_slices("## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n", gate_how_signed=False)
        b_ph, e_ph, w_gate0 = how_slices(
            "## 3. How\n\n| Done | Slice | Actionable Plan |\n| --- | --- | --- |\n| | <Slice> | <Plan> |\n",
            gate_how_signed=True,
        )
        b_url_slice, e_url_slice, _ = how_slices(
            "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n"
            r"| | <https://example.org> | Verify `\\server\share` and `a \| b` redirect C:\foo\\|" "\n",
            gate_how_signed=True,
        )
        cases += 3
        if b_empty != [] or e_empty != [] or w_empty != []:
            failures.append("Sprint 49 empty 3-col skeleton failed: b=%r e=%r w=%r" % (b_empty, e_empty, w_empty))
        if b_ph != [] or e_ph != [] or len(w_gate0) != 1 or "0 extracted slices" not in w_gate0[0]:
            failures.append("Sprint 49 placeholder skip / signed-Gate 0-slice warning failed: b=%r e=%r w=%r" % (b_ph, e_ph, w_gate0))
        if e_url_slice != [] or b_url_slice != [("1", "<https://example.org>", False)]:
            failures.append("Sprint 49 R-04 <https://example.org> non-placeholder extraction failed: b=%r e=%r" % (b_url_slice, e_url_slice))
        unc_cells = split_gfm_table_row(r"| ✓ | Sync `\\server\share` and `a \| b` | Clean C:\foo\\|")
        cases += 1
        if unc_cells != ["✓", r"Sync `\\server\share` and `a | b`", r"Clean C:\foo" + "\\"]:
            failures.append("Sprint 49 R-04 inline-code backslash preservation failed: %r" % (unc_cells,))

        s49_pos = build_fixture("acme", pathlib.Path(tmp) / "s49_pos")
        shutil.rmtree(s49_pos / "scrum/sprint-02-beta")
        shutil.rmtree(s49_pos / "scrum/ideo-checkout-flow")
        (s49_pos / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
            "# Sprint 49\n> Started: 2026-12-24 | Branch: sprint-01-alpha | PO: SeaPawn | SM: Master | Dev: Dev\n"
            "> Now: Increment\n> Waiting for PO: None\n\n"
            "## 1. Why\n### 1.1 Sprint Goal\n| 承诺 | 三列表精准提取。 |\n| --- | --- |\n"
            "Gate (Why → What): 2026-12-24 — PO\n\n"
            "## 2. What\n```foo``` 行内三反引号绝不吞后续章节。\n\n选中条目：PBI-1, PBI-3\n\n"
            "Gate (What → How): 2026-12-24 — PO\n\n"
            "## 3. How\n\n"
            "```markdown\n| " "Slice | Actionable Plan |\n| --- | --- |\n| ✓ 围栏旧表 | 忽略 |\n```\n\n"
            "| 完成 | 切片 | 可执行计划 |\n"
            "| :---: | --- | --- |\n"
            r"| ✓ | (PBI-1) 修复 UTF-8 BOM 与 Tier-2 沙盒 (fb-048, RAW-02) | 支持 `a \| b` 转义竖线并清理 C:\foo\\|" "\n"
            "| — | (PBI-3) 补测 test_PBI-2_lock 与打印入口 | 只读破折号兼容未完 |\n"
            "| | (PBI-1, PBI-3) 联调收口 | 校验一致 |\n\n"
            "- **微决策**：表外圆点与散文提及旧 `" "| Slice | Actionable Plan |" "` 或 `a || b` 绝不误触发伪无外框表。\n"
            "迁移说明：正文提及 `" "| Slice | Actionable Plan |" "` 同样豁免。\n\n"
            "Gate (How → Increment): 2026-12-24 — Approved\n\n"
            "## 4. Increment\n\nGate (Increment → Test): Pending\n\n## 5. Test\n\nGate (Test → Close): Pending\n",
            encoding="utf-8",
        )
        s49_summ = {"map": [{"text": "下单", "here": ["sprint-01-alpha"]}, {"text": "发货"}]}
        s49_ref = reference_data(s49_pos, s49_summ, generated="2026-12-24 16:40")
        s49_blocks = card_data(s49_ref, "sprint-01-alpha")["blocks"]
        cases += 1
        if len(s49_blocks) != 3 or not s49_blocks[0]["done"] or s49_blocks[1]["done"] or s49_blocks[2]["done"]:
            failures.append("Sprint 49 positive extraction / UTF-8 / Tier-2 / test_PBI-2_lock / `\\\\|` failed: %r" % s49_blocks)
        check("Sprint 49 hardened 3-col extraction & known-ID attribution positive case passes", s49_ref, project=s49_pos, forbid_warning=True)

        # (2) Outer-pipeless GFM table (incl. `- | - | -` separator, `- | Second | Verify` pending row, and below-table indented `||` list continuations) & pure numeric PBI IDs `(10, 11)` vs `DECIMAL(10,2)` / prose `PBI-10, 50% rollout`
        b_pipeless, e_pipeless, _ = how_slices(
            "## 3. How\n\n"
            "Done | Slice | Actionable Plan\n"
            "- | - | -\n"
            "✓ | 无外框表切片一 | 正常提取\n"
            "- | 无外框表末行待办 | 绝不误判为圆点列表\n\n"
            "- **校验命令**：\n"
            "  npm test || exit 1\n"
            "  git log --oneline | head -n 5\n"
            "独立散文兜底：pytest -q || exit 1\n"
        )
        per_num, ae_num, _ = attribute_slices_to_pbis(
            [
                ("1", "(10) 列表骨架 Support DECIMAL(10,2) (含 5 项字段)", True, 5),
                ("2", "(10, 11) 联调", False, 6),
            ],
            ["10", "11", "2"],
            known_pbi_ids={"10", "11", "2", "99"},
        )
        per_prose_comma, ae_prose_comma, _ = attribute_slices_to_pbis(
            [
                ("1", "PBI-10, 50% rollout and (PBI-11, 2 files)", True, 8),
            ],
            ["PBI-10", "PBI-11"],
            known_pbi_ids={"PBI-10", "PBI-11"},
        )
        _, ae_auth_known, _ = attribute_slices_to_pbis(
            [("1", "(PBI-99) 伪造选中自证", True, 9)],
            ["PBI-1", "PBI-99"],
            known_pbi_ids={"PBI-1", "PBI-3"},
        )
        cases += 4
        if e_pipeless != [] or b_pipeless != [("1", "无外框表切片一", True), ("2", "无外框表末行待办", False)]:
            failures.append("Sprint 49 R-01 outer-pipeless `- | ...` & below-table `||` failed: b=%r e=%r" % (b_pipeless, e_pipeless))
        if ae_num != [] or per_num != {"10": {"t": 2, "d": 1}, "11": {"t": 1, "d": 0}, "2": {"t": 0, "d": 0}}:
            failures.append("Sprint 49 R-03 pure numeric PBI ID vs DECIMAL(10,2) failed: per=%r ae=%r" % (per_num, ae_num))
        if ae_prose_comma != [] or per_prose_comma != {"PBI-10": {"t": 1, "d": 1}, "PBI-11": {"t": 1, "d": 1}}:
            failures.append("Sprint 49 R-03 prose `PBI-10, 50% rollout` false-positive failed: per=%r ae=%r" % (per_prose_comma, ae_prose_comma))
        if len(ae_auth_known) < 2 or not any("do not exist in ProductBacklog.md ## 3" in e for e in ae_auth_known) or not any("line 9: slice #1" in e and "unknown PBI(s)" in e for e in ae_auth_known):
            failures.append("Sprint 49 R-02 authoritative known_pbi_ids / line NN: attribution error failed: %r" % (ae_auth_known,))

        # (3) Uncovered selected PBI on multi-PBI Sprint emits warning
        s49_uncov = build_fixture("acme", pathlib.Path(tmp) / "s49_uncov")
        shutil.rmtree(s49_uncov / "scrum/sprint-02-beta")
        shutil.rmtree(s49_uncov / "scrum/ideo-checkout-flow")
        (s49_uncov / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
            "# Sprint 49\n> Now: How | Waiting for PO: None\n\n"
            "### 1.1 Sprint Goal\n| 承诺 | 目标 |\n| --- | --- |\n"
            "## 2. What\n选中条目：PBI-1, PBI-3\n\n"
            "## 3. How\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | (PBI-1) 仅覆盖一 | 计划 |\n",
            encoding="utf-8",
        )
        s49_uncov_ref = reference_data(s49_uncov, s49_summ, generated="2026-12-24 16:40")
        check("Sprint 49 multi-PBI 0-slice uncovered PBI emits warning", s49_uncov_ref, project=s49_uncov, expect_warning="0 attributed slices")

        # (4) Full negative matrix through check_page: legacy 2-col, invalid col-1 tokens, col-2 post-tag tick, empty col-2, `< 3` trailing `\`, `> 3` unescaped `|`, mid-table split, missing separator, duplicate table, shorthand ranges, out-of-Sprint PBI, missing multi-PBI tag
        s49_neg_cases = [
            ("legacy_2col", "## 3. How\n\n| " "Slice | Actionable Plan |\n| --- | --- |\n| ✓ 旧两列 (PBI-1) | 计划 |\n", "legacy 2-column"),
            ("bad_done_checkbox_x", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| [x] | (PBI-1, PBI-3) 切片 | 计划 |\n", "invalid Done cell '[x]'"),
            ("bad_done_checkbox_blank", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| [ ] | (PBI-1, PBI-3) 切片 | 计划 |\n", "invalid Done cell '[ ]'"),
            ("bad_done_yes", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| Yes | (PBI-1, PBI-3) 切片 | 计划 |\n", "invalid Done cell 'Yes'"),
            ("bad_done_word", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| Done | (PBI-1, PBI-3) 切片 | 计划 |\n", "invalid Done cell 'Done'"),
            ("bad_done_emoji", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✅ | (PBI-1, PBI-3) 切片 | 计划 |\n", "invalid Done cell '✅'"),
            ("bad_done_heavy_check", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✔ | (PBI-1, PBI-3) 切片 | 计划 |\n", "invalid Done cell '✔'"),
            ("bad_done_triple_dash", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| --- | (PBI-1, PBI-3) 切片 | 计划 |\n", "invalid Done cell '---'"),
            ("bad_done_double_emdash", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| —— | (PBI-1, PBI-3) 切片 | 计划 |\n", "invalid Done cell '——'"),
            ("bad_done_endash", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| – | (PBI-1, PBI-3) 切片 | 计划 |\n", "invalid Done cell '–'"),
            ("bad_done_mixed_dash", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| -— | (PBI-1, PBI-3) 切片 | 计划 |\n", "invalid Done cell '-—'"),
            ("col2_post_tag_tick", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | (PBI-1, PBI-3) ✓ 标签后打勾 | 计划 |\n", "completion mark found in Slice title"),
            ("col2_multi_tag_tick", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | (PBI-1) (PBI-3) ✓ 多组标签后打勾 | Run checks |\n", "completion mark found in Slice title"),
            ("col2_empty_title", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | | 计划 |\n", "Slice title (column 2) must not be empty"),
            ("gt3_unescaped_pipe", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | (PBI-1, PBI-3) 筛选 | 用 `a || b` |\n", "escape literal '|'"),
            ("lt3_trailing_backslash", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n" + r"| ✓ | (PBI-1, PBI-3) 清理 C:\foo\| 删夹 |" + "\n", "trailing '\\'"),
            ("mid_table_blank_split", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | (PBI-1) 第一片 | 计划 |\n\n| | (PBI-3) 断表孤儿行 | 计划 |\n", "orphaned table rows"),
            ("missing_separator", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| ✓ | (PBI-1, PBI-3) 缺分隔行 | 计划 |\n", "malformed or missing separator row"),
            ("duplicate_how_table", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| --- | --- | --- |\n| ✓ | (PBI-1) 表一 | 计划 |\n\n| Done | Slice | Actionable Plan |\n| --- | --- | --- |\n| | (PBI-3) 表二 | 计划 |\n", "duplicate '| Done | Slice | Actionable Plan |' table"),
            ("shorthand_dots", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | (PBI-1..3) 区间简写 | 计划 |\n", "line 14: slice #1"),
            ("shorthand_full_id_range_dots", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | (PBI-1..PBI-3) 完整ID区间简写 | 计划 |\n", "uses PBI shorthand 'PBI-1..PBI-3'"),
            ("shorthand_full_id_range_endash", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | PBI-1–PBI-3 完整ID短横区间 | 计划 |\n", "uses PBI shorthand 'PBI-1–PBI-3'"),
            ("shorthand_full_id_range_emdash", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | PBI-1—PBI-3 完整ID长横区间 | 计划 |\n", "uses PBI shorthand 'PBI-1—PBI-3'"),
            ("shorthand_slash", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | (PBI-1/3) 斜杠简写 | 计划 |\n", "uses PBI shorthand"),
            ("shorthand_comma_digit", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | (PBI-1, 3) 省略前缀简写 | 计划 |\n", "uses PBI shorthand"),
            ("shorthand_endash", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | (PBI-1–3) 短横线简写 | 计划 |\n", "uses PBI shorthand"),
            ("out_of_sprint_pbi", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | (PBI-1, PBI-4) 引用未入选条目 | 计划 |\n", "line 14: slice #1"),
            ("unknown_pbi_99", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | (PBI-1, PBI-99) 引用未知条目 | 计划 |\n", "not in Sprint selected PBIs"),
            ("multi_pbi_missing_tag", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | 多条目漏写归属标签 | 计划 |\n", "line 14: slice #1"),
        ]
        for neg_id, how_block, expect_msg in s49_neg_cases:
            neg_proj = build_fixture("acme", pathlib.Path(tmp) / ("s49_neg_" + neg_id))
            shutil.rmtree(neg_proj / "scrum/sprint-02-beta")
            shutil.rmtree(neg_proj / "scrum/ideo-checkout-flow")
            (neg_proj / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
                "# Sprint 49\n> Now: How | Waiting for PO: None\n\n"
                "### 1.1 Sprint Goal\n| 承诺 | 目标 |\n| --- | --- |\n"
                "## 2. What\n选中条目：PBI-1, PBI-3\n\n"
                + how_block,
                encoding="utf-8",
            )
            check("Sprint 49 negative guard " + neg_id, s49_ref, project=neg_proj, want_ok=False, expect=expect_msg)

        # 8l. Sprint 50 (PBI-149): Dual-mode template offline zero-fetch purity, multi-track coupled pulse bar, track switching, and scrum-board-server.py integration
        server_py = REPO / "plugins/ideo-scrum/board/scrum-board-server.py"
        srv_st = subprocess.run(
            [sys.executable, "-X", "utf8", "-I", "-B", str(server_py), "--selftest"],
            capture_output=True, text=True, encoding="utf-8", env=_clean_git_env(),
        )
        cases += 1
        if srv_st.returncode != 0:
            failures.append("Sprint 50 scrum-board-server.py --selftest failed: rc=%d out=%r err=%r" % (srv_st.returncode, srv_st.stdout, srv_st.stderr))

        # Static --write-static output on acme fixture must pass check_page with 0 errors & 0 warnings
        s50_static_html = pathlib.Path(tmp) / "s50_static_acme.html"
        srv_ws = subprocess.run(
            [sys.executable, "-X", "utf8", "-I", "-B", str(server_py), "--project", str(acme), "--write-static", str(s50_static_html)],
            capture_output=True, text=True, encoding="utf-8", env=_clean_git_env(),
        )
        cases += 2
        if srv_ws.returncode != 0 or not s50_static_html.is_file():
            failures.append("Sprint 50 --write-static failed: rc=%d out=%r err=%r" % (srv_ws.returncode, srv_ws.stdout, srv_ws.stderr))
        else:
            ws_errs, ws_warns = check_page(s50_static_html.read_text(encoding="utf-8"), acme, tpl)
            if ws_errs or ws_warns:
                failures.append("Sprint 50 --write-static page failed check_page: errs=%r warns=%r" % (ws_errs, ws_warns))

        # Offline file:// zero-network & zero-timer purity (even if live: true is present on file://) and zero multi-track bar on single-root '.'
        s50_file_live = copy.deepcopy(zh_ref)
        s50_file_live["live"] = True
        s50_file_live["fingerprint"] = "deadbeef12345678"
        s50_file_live["tracks"] = [{
            "track": ".",
            "lang": zh_ref["lang"],
            "generated": zh_ref["generated"],
            "product": copy.deepcopy(zh_ref["product"]),
            "items": copy.deepcopy(zh_ref["items"]),
            "sprints": copy.deepcopy(zh_ref["sprints"]),
            "ideos": copy.deepcopy(zh_ref["ideos"]),
            "stale": False,
            "staleReason": "",
        }]
        dom_file_live, _ = run_node_dom(tpl, s50_file_live, protocol="file:")
        dom_http_static, _ = run_node_dom(tpl, zh_ref, protocol="http:")
        dom_http_live, _ = run_node_dom(tpl, s50_file_live, protocol="http:")
        cases += 3
        if dom_file_live["fetchCalls"] != 0 or dom_file_live["timerCalls"] != 0 or dom_file_live["trackBtns"] != []:
            failures.append("Sprint 50 file:// must trigger 0 fetch/timers and 0 trackBtns on single-root: %r" % dom_file_live)
        if dom_http_static["fetchCalls"] != 0 or dom_http_static["timerCalls"] != 0:
            failures.append("Sprint 50 static page without live:true over http: must trigger 0 fetch/timers: %r" % dom_http_static)
        if dom_http_live["timerCalls"] != 1 or dom_http_live["fetchCalls"] != 0 or dom_http_live["trackBtns"] != []:
            failures.append("Sprint 50 live single-root over http: must schedule 1 poll timer and 0 trackBtns: %r" % dom_http_live)

        # Multi-track coupled pulse bar, stale badge, unpolluted card/pbi/node counts, and click_track switching
        s50_multi = {
            "live": True,
            "fingerprint": "cafe1234beef5678",
            "generated": "2026-12-24 18:30",
            "defaultTrack": "apps/web",
            "lang": "zh",
            "product": {"name": "WebApp", "statement": "WebApp——前端控制台", "goal": "流畅交互", "source": "working copy", "map": []},
            "items": [{"id": "PBI-1", "title": "前端看板", "status": "进行中", "size": "M", "group": "sprint"}],
            "sprints": [{
                "id": "sprint-01-web",
                "goal": "前端目标：自适应排版",
                "now": "施工中",
                "waiting": "None",
                "gates": [
                    {"id": "why-what", "signed": True, "text": "2026-12-24"},
                    {"id": "what-how", "signed": True, "text": "2026-12-24"},
                    {"id": "how-increment", "signed": True, "text": "2026-12-24"},
                    {"id": "increment-test", "signed": False, "text": "Pending"},
                    {"id": "test-close", "signed": False, "text": "Pending"},
                ],
                "items": ["PBI-1"],
                "blocks": [{"n": "1", "title": "前端切片 (PBI-1)", "done": True}, {"n": "2", "title": "收口 (PBI-1)", "done": False}],
                "source": "working copy",
            }],
            "ideos": [],
            "tracks": [
                {
                    "track": "apps/web",
                    "lang": "zh",
                    "generated": "2026-12-24 18:30",
                    "product": {"name": "WebApp", "statement": "WebApp——前端控制台", "goal": "流畅交互", "source": "working copy", "map": []},
                    "items": [{"id": "PBI-1", "title": "前端看板", "status": "进行中", "size": "M", "group": "sprint"}],
                    "sprints": [{
                        "id": "sprint-01-web",
                        "goal": "前端目标：自适应排版",
                        "now": "施工中",
                        "waiting": "None",
                        "gates": [
                            {"id": "why-what", "signed": True, "text": "2026-12-24"},
                            {"id": "what-how", "signed": True, "text": "2026-12-24"},
                            {"id": "how-increment", "signed": True, "text": "2026-12-24"},
                            {"id": "increment-test", "signed": False, "text": "Pending"},
                            {"id": "test-close", "signed": False, "text": "Pending"},
                        ],
                        "items": ["PBI-1"],
                        "blocks": [{"n": "1", "title": "前端切片 (PBI-1)", "done": True}, {"n": "2", "title": "收口 (PBI-1)", "done": False}],
                        "source": "working copy",
                    }],
                    "ideos": [],
                    "stale": False,
                    "staleReason": "",
                },
                {
                    "track": "services/api",
                    "lang": "zh",
                    "generated": "2026-12-24 18:30",
                    "product": {"name": "ApiCore", "statement": "ApiCore——核心网关", "goal": "零越界只读", "source": "working copy", "map": []},
                    "items": [
                        {"id": "PBI-9", "title": "只读路由", "status": "进行中", "size": "S", "group": "sprint"},
                        {"id": "PBI-10", "title": "限流审计", "status": "待选", "size": "M", "group": "next"},
                    ],
                    "sprints": [{
                        "id": "sprint-04-api",
                        "goal": "网关只读安全：拒绝穿越",
                        "now": "自检中",
                        "waiting": "请 PO 确认端口策略",
                        "gates": [
                            {"id": "why-what", "signed": True, "text": "2026-12-24"},
                            {"id": "what-how", "signed": True, "text": "2026-12-24"},
                            {"id": "how-increment", "signed": True, "text": "2026-12-24"},
                            {"id": "increment-test", "signed": True, "text": "2026-12-24"},
                            {"id": "test-close", "signed": False, "text": "Pending"},
                        ],
                        "items": ["PBI-9"],
                        "blocks": [{"n": "1", "title": "路由白名单 (PBI-9)", "done": True}],
                        "source": "working copy",
                        "stale": True,
                        "staleReason": "transient empty file during non-atomic save",
                    }],
                    "ideos": [],
                    "stale": True,
                    "staleReason": "sprint-04-api: transient empty file during non-atomic save",
                },
            ],
        }
        dom_m1, _ = run_node_dom(tpl, s50_multi, protocol="http:")
        dom_m2, _ = run_node_dom(tpl, s50_multi, protocol="http:", click_track="services/api")
        cases += 3
        if (
            len(dom_m1["trackBtns"]) != 2
            or not dom_m1["trackBtns"][0]["cur"]
            or "Gate 3/5" not in dom_m1["trackBtns"][0]["text"]
            or "✓ 1 / 2" not in dom_m1["trackBtns"][0]["text"]
            or "Gate 4/5" not in dom_m1["trackBtns"][1]["text"]
            or "等 PO" not in dom_m1["trackBtns"][1]["text"]
            or "护快照" not in dom_m1["trackBtns"][1]["text"]
            or len(dom_m1["ovPbis"]) != 1
            or len(dom_m1["cards"]) != 2
        ):
            failures.append("Sprint 50 multi-track pulse bar or isolated track counts mismatch: %r" % dom_m1)
        api_links = [lnk["href"] for c in dom_m2["cards"] for lnk in c["links"]]
        if (
            not dom_m2["trackBtns"][1]["cur"]
            or [x["id"] for x in dom_m2["ovPbis"]] != ["PBI-9", "PBI-10"]
            or "/log?track=services%2Fapi&file=ProductBacklog.md" not in api_links
            or "/log?track=services%2Fapi&file=sprint-04-api%2FSprintBacklog.md" not in api_links
        ):
            failures.append("Sprint 50 track switching or live /log?track= link generation failed: %r" % dom_m2)

        # M10: file:// with live:true must render 0 LIVE badges and relative log links (never /log?track=...)
        file_live_links = [lnk["href"] for c in dom_file_live["cards"] for lnk in c["links"]]
        cases += 1
        if (
            dom_file_live["livePills"] != []
            or any(h.startswith("/log?") for h in file_live_links)
            or "ProductBacklog.md" not in file_live_links
            or dom_http_live["livePills"] != ["实时"]
        ):
            failures.append("Sprint 50 M10 file:// vs http: isHttpLive badge/link gating failed: file_pills=%r links=%r http_pills=%r" % (
                dom_file_live["livePills"], file_live_links, dom_http_live["livePills"]
            ))

        # M7: single-root board with discovery/manifest warnings surfaces .track-warn without showing multi-track bar or polluting cards
        s50_single_warn = copy.deepcopy(s50_file_live)
        s50_single_warn["scanComplete"] = False
        s50_single_warn["warnings"] = [".ideo-scrum-tracks skipped 1 invalid or missing track entry(ies)"]
        dom_m7, _ = run_node_dom(tpl, s50_single_warn, protocol="http:")
        cases += 1
        if (
            dom_m7["trackBtns"] != []
            or dom_m7["trackWarns"] != [".ideo-scrum-tracks skipped 1 invalid or missing track entry(ies)"]
            or len(dom_m7["cards"]) != len(dom_http_live["cards"])
        ):
            failures.append("Sprint 50 M7 single-root track-warn banner failed: %r" % dom_m7)

        # M9: template names() matches server attribution 1-to-1 for lowercase (pbi-1) and numeric parenthesized Run 10 checks (11)
        s50_m9 = {
            "lang": "en",
            "generated": "2026-12-24 19:00",
            "product": {"name": "AttrTest", "statement": "AttrTest: 1-to-1 attribution", "goal": "Parity", "source": "working copy", "map": []},
            "items": [
                {"id": "PBI-1", "title": "Prefixed item", "status": "In Sprint", "size": "S", "group": "sprint"},
                {"id": "10", "title": "Numeric ten", "status": "In Sprint", "size": "S", "group": "sprint"},
                {"id": "11", "title": "Numeric eleven", "status": "In Sprint", "size": "S", "group": "sprint"},
            ],
            "sprints": [{
                "id": "sprint-01-attr",
                "goal": "Attribution: parity",
                "now": "Build",
                "waiting": "None",
                "gates": [{"id": "why-what", "signed": True, "text": "2026-12-24"}],
                "items": ["PBI-1", "10", "11"],
                "blocks": [
                    {"n": "1", "title": "Implement (pbi-1)", "done": True},
                    {"n": "2", "title": "Run 10 checks (11)", "done": True},
                ],
                "source": "working copy",
            }],
            "ideos": [],
        }
        dom_m9, _ = run_node_dom(tpl, s50_m9)
        m9_prog = {r["id"]: (r["done"], r["progress"]) for r in dom_m9["routeItems"]}
        cases += 1
        if m9_prog != {"PBI-1": (True, "✓ 1 / 1"), "10": (False, ""), "11": (True, "✓ 1 / 1")}:
            failures.append("Sprint 50 M9 case-insensitive & parenthesized numeric attribution mismatch: %r" % m9_prog)

        # M8 & L3: executable poll callback test — changed fingerprint redraw preserves open Now <details>, #hash card view,
        # scroll position (sx, sy), and restores requestedTrackKey after temporary track disappearance!
        poll_step1_missing_api = copy.deepcopy(s50_multi)
        poll_step1_missing_api["fingerprint"] = "step1missing1111"
        poll_step1_missing_api["tracks"] = [copy.deepcopy(s50_multi["tracks"][0])]

        poll_step2_restored_api = copy.deepcopy(s50_multi)
        poll_step2_restored_api["fingerprint"] = "step2restored222"
        poll_step2_restored_api["tracks"][1]["stale"] = False
        poll_step2_restored_api["tracks"][1]["staleReason"] = ""
        poll_step2_restored_api["tracks"][1]["sprints"][0]["stale"] = False
        poll_step2_restored_api["tracks"][1]["sprints"][0]["blocks"].append(
            {"n": "2", "title": "限流回放回归 (PBI-9)", "done": True}
        )
        dom_l3_step, _ = run_node_dom(
            tpl,
            s50_multi,
            protocol="http:",
            click_track="services/api",
            next_hash="#sprint-04-api",
            open_details=True,
            scroll_pos=(18, 340),
            poll_responses=[copy.deepcopy(poll_step2_restored_api)],
        )
        vis_cards_l3 = [c for c in dom_l3_step["cards"] if not c["hidden"]]
        cases += 1
        if (
            dom_l3_step["fetchCalls"] != 1
            or "?since=cafe1234beef5678" not in dom_l3_step["lastFetchUrl"]
            or dom_l3_step["view"] != "card"
            or dom_l3_step["activeHash"] != "#sprint-04-api"
            or not dom_l3_step["trackBtns"][1]["cur"]
            or len(vis_cards_l3) != 1
            or vis_cards_l3[0]["openDetails"] != 1
            or "限流回放回归" not in vis_cards_l3[0]["text"]
            or (dom_l3_step["scrollX"], dom_l3_step["scrollY"]) != (18, 340)
        ):
            failures.append("Sprint 50 L3 live poll redraw UI preservation failed: %r" % dom_l3_step)

        dom_m8_restore, _ = run_node_dom(
            tpl,
            s50_multi,
            protocol="http:",
            click_track="services/api",
            poll_responses=[poll_step1_missing_api, poll_step2_restored_api],
        )
        cases += 1
        if (
            dom_m8_restore["fetchCalls"] != 2
            or len(dom_m8_restore["trackBtns"]) != 2
            or not dom_m8_restore["trackBtns"][1]["cur"]
            or [x["id"] for x in dom_m8_restore["ovPbis"]] != ["PBI-9", "PBI-10"]
        ):
            failures.append("Sprint 50 M8 requestedTrackKey restoration after temporary disappearance failed: %r" % dom_m8_restore)

        # 8m. Sprint 52 remediation (P1-03 & P2 #7): nested working-copy + branch-only IDEO check_page(),
        # nested For: resolution, Unicode live-link single-encoding, spaced folders, and IDEO stale/staleReason preservation.
        s52_proj = build_fixture("acme", pathlib.Path(tmp) / "s52_nested_ideo_e2e")
        shutil.rmtree(s52_proj / "scrum/ideo-checkout-flow")
        s52_home = pathlib.Path(tmp) / "s52_home"
        s52_home.mkdir(parents=True, exist_ok=True)
        s52_env = _clean_git_env(s52_home)

        def git_s52(*a):
            subprocess.run(["git", "-C", str(s52_proj), *a], check=True, capture_output=True, env=s52_env)

        git_s52("init", "-q", "-b", "main")
        git_s52("config", "user.email", "t@t")
        git_s52("config", "user.name", "t")
        git_s52("add", ".")
        git_s52("commit", "-qm", "base")

        # Branch-only nested IDEO pointing to sibling sprint-02-beta via ../../sprint-02-beta/SprintBacklog.md
        git_s52("checkout", "-qb", "ideo-nested-br", "main")
        br_nested_dir = s52_proj / "scrum/sprint-01-alpha/ideo-branch-only"
        br_nested_dir.mkdir(parents=True)
        (br_nested_dir / "IdeoBacklog.md").write_text(
            "# IDEO — Branch Nested\n\n"
            "> Opened: 2026-12-29 | Question: 分支嵌套探索 | For: ../../sprint-02-beta/SprintBacklog.md | Now: Define | Waiting for PO: None\n\n"
            "## 1. Empathize\nNotes.\n\nGate (Empathize → Define): 2026-12-29 — Signed\n\n"
            "## 2. Define\nNotes.\n\nGate (Define → Ideate): Pending\n",
            encoding="utf-8",
        )
        git_s52("add", ".")
        git_s52("commit", "-qm", "branch-only nested ideo")
        git_s52("checkout", "-q", "main")

        # Working-copy nested IDEO pointing to enclosing sprint-01-alpha via ../SprintBacklog.md
        wc_nested_dir = s52_proj / "scrum/sprint-01-alpha/ideo-wc-nested"
        wc_nested_dir.mkdir(parents=True)
        (wc_nested_dir / "IdeoBacklog.md").write_text(
            "# IDEO — WC Nested\n\n"
            "> Opened: 2026-12-29 | Question: 工作树嵌套探索 | For: ../SprintBacklog.md | Now: Ideate | Waiting for PO: None\n\n"
            "## 3. Ideate\n\n### Proposal\n精简嵌套探索。\n\nGate (Ideate → Close): Pending\n",
            encoding="utf-8",
        )
        s52_ref = reference_data(s52_proj, ACME_SUMM, generated="2026-12-29 22:00")
        s52_wc = ideo_data(s52_ref, "sprint-01-alpha/ideo-wc-nested")
        s52_br = ideo_data(s52_ref, "sprint-01-alpha/ideo-branch-only")
        cases += 3
        if not s52_wc or s52_wc["target"] != "sprint-01-alpha" or s52_wc["source"] != "working copy":
            failures.append("Sprint 52 P1-03 working-copy nested IDEO discovery mismatch: %r" % s52_wc)
        if not s52_br or s52_br["target"] != "sprint-02-beta" or not s52_br["source"].startswith("branch ideo-nested-br @ "):
            failures.append("Sprint 52 P1-03 branch-only nested IDEO discovery mismatch: %r" % s52_br)
        s52_errs, s52_warns = check_page(make_page(s52_ref, tpl), s52_proj, tpl)
        if s52_errs or s52_warns:
            failures.append("Sprint 52 P1-03 end-to-end check_page failed for nested working-copy + branch-only IDEOs: errs=%r warns=%r" % (s52_errs, s52_warns))

        # Nested relative For: rejection of ../ProductBacklog.md
        bad_for_t, bad_for_w = resolve_ideo_target("sprint-01-alpha/ideo-bad", "../ProductBacklog.md", {"sprint-01-alpha", "sprint-02-beta"})
        ok_prod_t, ok_prod_w = resolve_ideo_target("sprint-01-alpha/ideo-ok", "../../ProductBacklog.md", {"sprint-01-alpha", "sprint-02-beta"})
        cases += 1
        if bad_for_t != "unattached" or not bad_for_w or ok_prod_t != "product" or ok_prod_w:
            failures.append("Sprint 52 P2 #7f board_check nested For resolution failed: bad=%r ok=%r" % ((bad_for_t, bad_for_w), (ok_prod_t, ok_prod_w)))

        # Template live-mode single-encoding for Unicode, spaced folders, and stale/staleReason preservation on IDEO card
        s52_live_dom_data = copy.deepcopy(zh_ref)
        s52_live_dom_data["live"] = True
        s52_live_dom_data["fingerprint"] = "s52live123456789"
        s52_live_dom_data["ideos"] = [
            {
                "id": "ideo-调研",
                "question": "中文路径不双重编码",
                "for": "../ProductBacklog.md",
                "target": "product",
                "now": "Empathize",
                "waiting": "None",
                "gates": [{"mode": "Empathize", "signed": True, "next": "Define", "text": "Signed"}],
                "source": "working copy",
                "stale": True,
                "staleReason": "partial save in progress",
            },
            {
                "id": "sprint-01 demo/ideo-user flow",
                "question": "空格目录名对齐后端校验",
                "for": "../../ProductBacklog.md",
                "target": "product",
                "now": "Define",
                "waiting": "None",
                "gates": [{"mode": "Define", "signed": False, "next": "Ideate", "text": "Pending"}],
                "source": "working copy",
                "stale": False,
                "staleReason": "",
            },
        ]
        dom_s52_uni, _ = run_node_dom(tpl, s52_live_dom_data, protocol="http:", next_hash="#ideo-%E8%B0%83%E7%A0%94")
        dom_s52_sp, _ = run_node_dom(tpl, s52_live_dom_data, protocol="http:", next_hash="#sprint-01%20demo%2Fideo-user%20flow")
        uni_card = next((c for c in dom_s52_uni["cards"] if not c["hidden"]), None)
        sp_card = next((c for c in dom_s52_sp["cards"] if not c["hidden"]), None)
        cases += 3
        want_uni_href = "/log?track=.&file=ideo-%E8%B0%83%E7%A0%94%2FIdeoBacklog.md"
        want_sp_href = "/log?track=.&file=sprint-01%20demo%2Fideo-user%20flow%2FIdeoBacklog.md"
        if not uni_card or not any(l["href"] == want_uni_href for l in uni_card["links"]) or any("%25" in l["href"] for l in uni_card["links"]):
            failures.append("Sprint 52 P2 #7a Unicode live link double-encoded or missing: %r" % uni_card)
        if not uni_card or "partial save in progress" not in uni_card["text"]:
            failures.append("Sprint 52 P2 #7c mountBoard dropped IDEO stale/staleReason: %r" % uni_card)
        if not sp_card or not any(l["href"] == want_sp_href for l in sp_card["links"]):
            failures.append("Sprint 52 P2 #7b spaced folder live link rejected by frontend validation: %r" % sp_card)

        # Round-2 P2 #7: nested os.listdir OSError must surface an error instead of silently substituting an older branch copy
        orig_listdir_s52 = os.listdir
        s52_sp1_resolved = str((s52_proj / "scrum/sprint-01-alpha").resolve())
        try:
            def flaky_s52_listdir(p):
                if str(pathlib.Path(p).resolve()) == s52_sp1_resolved:
                    raise OSError("simulated nested directory read failure")
                return orig_listdir_s52(p)
            os.listdir = flaky_s52_listdir
            flaky_errs, _ = check_page(make_page(s52_ref, tpl), s52_proj, tpl)
        finally:
            os.listdir = orig_listdir_s52
        cases += 1
        if not any("unreadable workspace directory scrum/sprint-01-alpha" in e for e in flaky_errs):
            failures.append("Round-2 P2 #7 board_check failed to surface nested listdir OSError: %r" % flaky_errs)
    finally:
        if os.name == "nt":
            jpath = pathlib.Path(tmp) / "m10link/scrum/ideo-outside"
            if jpath.exists() or os.path.lexists(jpath):
                subprocess.run(["cmd", "/c", "rmdir", str(jpath)], capture_output=True)
        shutil.rmtree(tmp, ignore_errors=True)
    print(json.dumps({"selftest": "ok" if not failures else "FAILED", "cases": cases, "failures": failures}, ensure_ascii=False, indent=1))
    return 0 if not failures else 1


def main():
    if len(sys.argv) == 2 and sys.argv[1] == "--selftest":
        return selftest()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("--project", required=True)
    c.add_argument("--page")
    c.add_argument("--template", default=str(TEMPLATE))
    c.add_argument("--render", action="store_true")
    r = sub.add_parser("ref")
    r.add_argument("--project", required=True)
    r.add_argument("--summaries", required=True)
    r.add_argument("--out", required=True)
    sub.add_parser("selftest")
    a = ap.parse_args()
    if a.cmd == "selftest":
        return selftest()
    if a.cmd == "ref":
        summ = json.loads(pathlib.Path(a.summaries).read_text(encoding="utf-8"), parse_constant=_reject_json_constant)
        try:
            data = reference_data(a.project, summ)
        except ValueError as e:
            ap.error(str(e))
        pathlib.Path(a.out).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("wrote", a.out)
        return 0
    page = pathlib.Path(a.page) if a.page else pathlib.Path(a.project) / "scrum/ScrumBoard.html"
    if not page.is_file():
        print(json.dumps({"ok": False, "errors": ["no page at %s" % page]}))
        return 1
    tpl_path = pathlib.Path(a.template) if a.template else None
    if not tpl_path or not tpl_path.is_file():
        print(json.dumps({"ok": False, "errors": ["no template at %s" % a.template], "warnings": []}, ensure_ascii=False, indent=1))
        return 1
    tpl = tpl_path.read_text(encoding="utf-8")
    errors, warnings = check_page(page.read_text(encoding="utf-8"), a.project, tpl)
    out = {"ok": not errors, "errors": errors, "warnings": warnings}
    if a.render:
        if errors:
            out["render"] = None
        else:
            counts = render_counts(page)
            out["render"] = counts
            if counts is None:
                out["warnings"].append("no browser found, the page was not opened")
            elif counts["fail"] or not counts["cards"]:
                out["errors"].append("the page opened but shows a message instead of the board: %s" % counts)
                out["ok"] = False
            else:
                try:
                    raw, _ = split_page(norm_nl(page.read_text(encoding="utf-8")))
                    D = json.loads(raw, parse_constant=_reject_json_constant)
                    ideos_list = D.get("ideos") if isinstance(D.get("ideos"), list) else []
                    drawn = {"pbi": len(D["items"]), "nodes": len(D["sprints"]),
                             "ideo_pills": len(ideos_list),
                             "cards": 1 + len(D["sprints"]) + len(ideos_list)}
                    for key, want in drawn.items():
                        if counts[key] != want:
                            out["errors"].append("the page drew %r %s, the data has %r" % (counts[key], key, want))
                            out["ok"] = False
                except (ValueError, KeyError, TypeError):
                    pass  # the data errors are already reported above
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0 if out["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
