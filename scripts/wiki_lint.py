#!/usr/bin/env python3
"""Knowledge Wiki corpus preparation, Agent Knowledge graph linter, and mutation selftest.

Usage:
    python -X utf8 -I scripts/wiki_lint.py check [--repo-root <dir>]
    python -X utf8 -I scripts/wiki_lint.py --selftest
    python -X utf8 -I scripts/wiki_lint.py prepare-corpus --out-dir <external-dir> [--project-glob <pat>] [--primary-session-prefix <id>]
    python -X utf8 -I scripts/wiki_lint.py sanitize-transcripts --out-dir <external-dir> [--project-glob <pat>] [--primary-session-prefix <id>]
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_NODE_BYTES = 6144
DSH_DESC_MAX = 500
DSH_PRUNER_CP = 8192
BATCH_CHARS = 120_000
EXPECTED_SELFTEST_CASES = 33

ALLOWED_DOMAINS = {"roles", "artifacts", "workflows", "architecture", "concepts", "guides"}
ROOT_FILES = {"SKILL", "_index"}
SLUG_RULE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
WIKILINK_RE = re.compile(r"\[\[([^\[\]]+)\]\]")
FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
CODE_SPAN_RE = re.compile(r"`[^`\n]*`")
STUB_RE = re.compile(r"^\s*MOVED TO \[\[[^\]]+\]\]\s*$")
PROVENANCE_TAIL_RE = re.compile(r"\[source:\s*([^\]|]+?)\s*\|\s*as-of:\s*(\d{4}-\d{2}-\d{2})\s*\]\.?\s*$")
INLINE_PROVENANCE_RE = re.compile(r"\[source:\s*([^\]|]+?)\s*\|\s*as-of:\s*(\d{4}-\d{2}-\d{2})\s*\]")
PAREN_SPAN_RE = re.compile(r"\((?:[^()\n]|\([^()\n]*\))*\)")
TEMPORAL_WAS_CLAUSE_RE = re.compile(
    r"(?:(?<=\()|(?<=[;,]\s))was\b[^;\n]*?until \d{4}-\d{2}-\d{2}"
    r"(?:,?\s*\[source:\s*[^\]|]+?\s*\|\s*as-of:\s*\d{4}-\d{2}-\d{2}\s*\])?",
    re.I,
)
REL_PATH_RE = re.compile(
    r"(?:`|\]\()((?:\.\./)*(?:_index\.md|(?:roles|artifacts|workflows|architecture|concepts|guides|"
    + "det"
    + "ails"
    + r")/[A-Za-z0-9._/-]+\.md))(?:`|#|\))"
)
ESCAPE_LINK_RE = re.compile(r"(?:`|\]\()(\.\./[^`\s)#]+)")
LEGAL_SUFFIXES = {"inc", "inc.", "llc", "ltd", "ltd.", "corp", "corp.", "co", "co."}

WIN_BACKSLASH_PATH_RE = re.compile(r"(?<![A-Za-z0-9])[A-Za-z]:\\[A-Za-z0-9_.\-\\]+")
WIN_SLASH_PATH_RE = re.compile(r"(?<![A-Za-z0-9_.\-:/])[A-Za-z]:/(?!/)[A-Za-z0-9_.\-][A-Za-z0-9_.\-/]*")
POSIX_USER_PATH_RE = re.compile(
    r"(?<![A-Za-z0-9_.\-:/])/(?:(?:[A-Za-z]|mnt/[A-Za-z])/)?(?:Users|home)/[A-Za-z0-9_.\-]+(?:/[A-Za-z0-9_.\-]+)*"
)
MSYS_MOUNT_PATH_RE = re.compile(
    r"(?<![A-Za-z0-9_.\-:/])/[A-Za-z]/(?:Users|home|IDEO-Scrum)[A-Za-z0-9_.\-/]*",
    re.I,
)
FILE_URI_PATH_RE = re.compile(
    r"\bfile://(?:localhost)?/*(?:[A-Za-z]:[/\\][^\s\"'<>`|)\]]+|/(?!\.\.\./)[A-Za-z0-9_][A-Za-z0-9_.\-]*/[^\s\"'<>`|)\]]+)",
    re.I,
)

# Split retired tokens so this script never self-matches repo-wide stale-token greps.
TOK_DETAILS = "det" + "ails"
TOK_DOCS_OLD = "scrum/" + "docu" + "ments"
TOK_DESIGN_KERNEL = "design-" + "kernel"
TOK_DESIGN_SPRINT = "Design " + "Sprint"
TOK_CMD_DESIGNER = "commands/" + "designer"
TOK_MARK_DONE = "mark-" + "done"
TOK_RELAY_LIMITS = "relay-" + "limits"
TOK_MEM = "mem" + "ory"
TOK_WIKI = "wi" + "ki"
TOK_RULES_LAYER = "rules-" + "layer"

CANONICAL_SOURCES = {
    "SG2020": "The Scrum Guide (November 2020)",
    "SGEP-2026.1": "Scrum Guide Expansion Pack (2026.1)",
    "MiniGuide-2010": "Design Process Mini-Guide",
    "Bootleg-2018": "Design Thinking Bootleg",
}


def read_lf(path: Path) -> str:
    """Read UTF-8 text and normalize CRLF/CR to LF across Python 3.10+ versions."""
    return path.read_text(encoding="utf-8").replace("\r\n", "\n").replace("\r", "\n")


def write_lf(path: Path, content: str) -> None:
    """Write UTF-8 text with strict LF line endings across Python 3.10+ versions."""
    path.write_bytes(content.replace("\r\n", "\n").replace("\r", "\n").encode("utf-8"))


def strip_temporal_was(text: str) -> str:
    """Strip only `(was ... until YYYY-MM-DD [, [source: ...]])` clauses without swallowing `;` tails."""
    return PAREN_SPAN_RE.sub(lambda m: TEMPORAL_WAS_CLAUSE_RE.sub("", m.group(0)), text)


def has_local_path_leak(text: str) -> bool:
    return bool(
        WIN_BACKSLASH_PATH_RE.search(text)
        or WIN_SLASH_PATH_RE.search(text)
        or POSIX_USER_PATH_RE.search(text)
        or MSYS_MOUNT_PATH_RE.search(text)
        or FILE_URI_PATH_RE.search(text)
    )


def discover_private_tokens(extra_tokens: list[str] | None = None) -> list[str]:
    """Discover machine-local username and sibling project names without hardcoding private names."""
    found: set[str] = set(extra_tokens or [])
    try:
        uname = Path.home().name
        if len(uname) >= 4 and uname.lower() not in {"user", "users", "admin", "root", "runner", "test"}:
            found.add(uname)
    except Exception:
        pass
    candidates: list[Path] = []
    env_mem = os.environ.get("IDEO_SCRUM_MEMORY_ROOT")
    if env_mem:
        candidates.append(Path(env_mem))
    if os.name == "nt":
        for drv in ("S", "C", "D"):
            root_d = Path(f"{drv}:/")
            if root_d.exists():
                try:
                    for p in root_d.glob("*-Memory/memory"):
                        if p.is_dir():
                            candidates.append(p)
                except Exception:
                    pass
    for mem_root in candidates:
        try:
            for child in mem_root.iterdir():
                if child.is_dir() and child.name.lower() not in {"ideo-scrum", "memory", "dsh-superagent-prototype"}:
                    if len(child.name) >= 4:
                        found.add(child.name)
        except Exception:
            pass
    return sorted(found, key=len, reverse=True)


def git_common_root(repo_root: Path) -> Path | None:
    """Return the main git checkout root for a worktree or normal git checkout."""
    for extra_args in (["--path-format=absolute", "--git-common-dir"], ["--git-common-dir"]):
        try:
            res = subprocess.run(
                ["git", "-C", str(repo_root), "rev-parse", *extra_args],
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=False,
            )
            if res.returncode == 0 and res.stdout.strip():
                raw_out = Path(res.stdout.strip())
                gdir = (raw_out if raw_out.is_absolute() else (repo_root / raw_out)).resolve()
                return gdir.parent.resolve() if gdir.name == ".git" else gdir
        except Exception:
            continue
    return None


def derive_claude_project_slug(repo_root: Path) -> str:
    """Derive Claude Code's ~/.claude/projects/<slug> directory prefix from repo root."""
    canonical = git_common_root(repo_root) or repo_root.resolve()
    return re.sub(r"[:\\/]", "-", str(canonical))


def assert_external_out_dir(out_dir: Path, repo_root: Path) -> None:
    """Ensure destructive --out-dir is neither inside nor an ancestor of worktree or main repo root."""
    resolved_out = out_dir.resolve()
    roots = [repo_root.resolve()]
    common = git_common_root(repo_root)
    if common and common.resolve() not in roots:
        roots.append(common.resolve())
    for r in roots:
        if resolved_out == r or resolved_out.is_relative_to(r):
            raise ValueError(f"--out-dir '{resolved_out}' must be outside repository root '{r}'")
        if r.is_relative_to(resolved_out):
            raise ValueError(
                f"--out-dir '{resolved_out}' is an ancestor of repository root '{r}' (refusing destructive output path)"
            )


def strip_fences(text: str) -> list[tuple[int, str]]:
    """Return (1-based line_no, line) for lines outside fenced code blocks."""
    out: list[tuple[int, str]] = []
    in_fence = False
    fence_ch = ""
    fence_len = 0
    for idx, line in enumerate(text.split("\n"), 1):
        m = FENCE_RE.match(line)
        if m:
            tok = m.group(1)
            if not in_fence:
                in_fence, fence_ch, fence_len = True, tok[0], len(tok)
                continue
            if (
                tok[0] == fence_ch
                and len(tok) >= fence_len
                and re.match(rf"^ {{0,3}}{re.escape(fence_ch)}{{{fence_len},}}[ \t]*$", line)
            ):
                in_fence = False
                continue
        if not in_fence:
            out.append((idx, line))
    return out


def parse_inline_list(raw: str) -> tuple[list[str], bool]:
    """Parse YAML inline list `[a, b]` or `["a", "b"]`. Returns (items, all_quoted)."""
    s = raw.strip()
    if not (s.startswith("[") and s.endswith("]")):
        return [], False
    inner = s[1:-1].strip()
    if not inner:
        return [], True
    items: list[str] = []
    all_quoted = True
    cur = ""
    quote = ""
    esc = False
    for ch in inner:
        if quote:
            if esc:
                cur += ch
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == quote:
                cur += ch
                quote = ""
            else:
                cur += ch
        elif ch in ('"', "'"):
            quote = ch
            cur += ch
        elif ch == ",":
            items.append(cur.strip())
            cur = ""
        else:
            cur += ch
    if quote:
        return [], False
    if cur.strip():
        items.append(cur.strip())
    cleaned: list[str] = []
    for it in items:
        if len(it) >= 2 and it[0] == '"' and it[-1] == '"':
            cleaned.append(it[1:-1])
        else:
            all_quoted = False
            cleaned.append(it.strip("'"))
    return cleaned, all_quoted


def parse_frontmatter(text: str) -> tuple[dict[str, str] | None, str]:
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, text
    fm_block = text[4:end]
    body = text[end + 5:]
    data: dict[str, str] = {}
    cur_key: str | None = None
    list_acc: list[str] = []
    for line in fm_block.split("\n"):
        if re.match(r"^[ \t]+-[ \t]+", line) and cur_key:
            val = re.sub(r"^[ \t]+-[ \t]+", "", line).strip()
            list_acc.append(val if (val.startswith('"') and val.endswith('"')) else f'"{val.strip(chr(34))}"')
            data[cur_key] = "[" + ", ".join(list_acc) + "]"
            continue
        m = re.match(r"^([A-Za-z0-9_-]+):[ \t]*(.*)$", line)
        if not m:
            return None, text
        k, v = m.group(1), m.group(2).strip()
        if k in data:
            return None, text  # duplicate frontmatter key
        cur_key = k
        list_acc = []
        data[k] = v
    return data, body


def load_raw_registry(raws_dir: Path, errors: list[str]) -> dict[str, set[str]]:
    """Return mapping RAW-NN -> set of valid section numbers ('1', '1.1', ...)."""
    registry: dict[str, set[str]] = {}
    if not raws_dir.is_dir():
        errors.append(f"raws directory missing: {raws_dir}")
        return registry
    for p in sorted(raws_dir.glob("*.md")):
        raw_bytes = p.read_bytes()
        if raw_bytes.startswith(b"\xef\xbb\xbf"):
            errors.append(f"{p.as_posix()}: UTF-8 BOM forbidden")
        if p.name in {"_schema.md", "_log.md"} and b"\r" in raw_bytes:
            errors.append(f"{p.as_posix()}: CRLF forbidden")
        if p.name in {"README.md", "_schema.md", "_log.md"}:
            continue
        txt = raw_bytes.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
        fm, body = parse_frontmatter(txt)
        if not fm:
            errors.append(f"{p.as_posix()}: missing valid YAML frontmatter")
            continue
        rid = fm.get("id", "").strip("\"'")
        status = fm.get("status", "").strip("\"'")
        if not re.match(r"^RAW-\d{2}$", rid):
            errors.append(f"{p.as_posix()}: invalid raw id '{rid}'")
            continue
        if status != "immutable-raw":
            errors.append(f"{p.as_posix()}: status must be 'immutable-raw', got '{status}'")
        secs: set[str] = set()
        for _, line in strip_fences(body):
            hm = re.match(r"^#{2,4}\s+(\d+(?:\.\d+)*)\b", line)
            if hm:
                secs.add(hm.group(1))
        registry[rid] = secs
    if not (raws_dir / "_schema.md").is_file():
        errors.append("raws/_schema.md is missing")
    log_p = raws_dir / "_log.md"
    if not log_p.is_file():
        errors.append("raws/_log.md is missing")
    else:
        log_txt = read_lf(log_p)
        entries = re.findall(
            r"^## \[\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\+08:00\[Asia/Shanghai\]\] (?:ingest|compile|lint) \| .+$",
            log_txt,
            flags=re.M,
        )
        if not entries:
            errors.append("raws/_log.md: must contain at least one valid timestamped ingest|compile|lint entry")
    return registry


def verify_source_token(
    token: str,
    raw_registry: dict[str, set[str]],
    repo_root: Path,
    attrib_text: str,
) -> str | None:
    """Return None if token resolves, else an error message."""
    tok = token.strip()
    m_raw = re.match(r"^(RAW-\d{2})(?:(?:#|\s+§)(\d+(?:\.\d+)*))?$", tok)
    if m_raw:
        rid, sec = m_raw.group(1), m_raw.group(2)
        if rid not in raw_registry:
            return f"unknown raw source '{rid}'"
        if sec and sec not in raw_registry[rid]:
            return f"unknown section '{sec}' in {rid} (available: {sorted(raw_registry[rid])})"
        return None
    if tok in CANONICAL_SOURCES:
        needle = CANONICAL_SOURCES[tok]
        if needle not in attrib_text:
            return f"canonical source '{tok}' ('{needle}') missing from ATTRIBUTION.md"
        return None
    m_sp = re.match(r"^S(\d{2,})$", tok)
    if m_sp:
        nn = m_sp.group(1)
        if int(nn) < 28:
            return f"pre-v0.8 sprint source '{tok}' is retired; cite post-v0.8 S28+ archive or RAW-NN"
        matches = list((repo_root / "scrum" / "sprint").glob(f"sprint-{nn}-*.md"))
        if not matches:
            return f"sprint archive for '{tok}' not found under scrum/sprint/sprint-{nn}-*.md"
        return None
    return f"unrecognized provenance source ID '{tok}'"


def check_wiki_repo(repo_root: Path, extra_private_tokens: list[str] | None = None) -> dict:
    errors: list[str] = []
    wiki_dir = repo_root / "plugins" / "ideo-scrum-wiki" / "skills" / "wiki"
    raws_dir = repo_root / "raws"
    attrib_path = repo_root / "ATTRIBUTION.md"
    attrib_text = read_lf(attrib_path) if attrib_path.is_file() else ""

    raw_registry = load_raw_registry(raws_dir, errors)
    has_raw08 = "RAW-08" in raw_registry

    if not wiki_dir.is_dir():
        errors.append(f"wiki directory missing: {wiki_dir}")
        return {"ok": False, "errors": errors}

    # Forbidden legacy or temporary build directories inside shipped skills/wiki/
    if (wiki_dir / TOK_DETAILS).exists():
        errors.append(f"legacy directory skills/wiki/{TOK_DETAILS}/ must be removed in deep Knowledge Wiki layout")
    for temp_name in ("open_questions", "escalations.md", "_schema.md", "_log.md"):
        if (wiki_dir / temp_name).exists():
            errors.append(f"build/maintenance artifact skills/wiki/{temp_name} must not ship inside skills/wiki/")

    files: dict[str, str] = {}
    raw_sizes: dict[str, int] = {}
    domain_dirs_used: set[str] = set()

    for p in sorted(wiki_dir.rglob("*")):
        if p.is_dir():
            rel_d = p.relative_to(wiki_dir).as_posix()
            if "/" in rel_d or rel_d not in ALLOWED_DOMAINS:
                errors.append(f"skills/wiki/{rel_d}: unexpected subdirectory (allowed: {sorted(ALLOWED_DOMAINS)})")
            else:
                domain_dirs_used.add(rel_d)
            continue
        rel = p.relative_to(wiki_dir).as_posix()
        if p.suffix != ".md":
            errors.append(f"skills/wiki/{rel}: non-Markdown file forbidden in skills/wiki/")
            continue
        b = p.read_bytes()
        if b.startswith(b"\xef\xbb\xbf"):
            errors.append(f"skills/wiki/{rel}: UTF-8 BOM forbidden")
        if b"\r" in b:
            errors.append(f"skills/wiki/{rel}: CRLF line endings forbidden")
        files[rel] = b.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
        raw_sizes[rel] = len(b)

    if len(domain_dirs_used) < 3:
        errors.append(f"expected >= 3 semantic domain directories under skills/wiki/, got {sorted(domain_dirs_used)}")

    topic_files = {k: v for k, v in files.items() if "/" in k}
    if len(topic_files) < 15:
        errors.append(f"expected >= 15 atomic Knowledge Wiki topic nodes, got {len(topic_files)}")

    for root_f in [k for k in files if "/" not in k]:
        if Path(root_f).stem not in ROOT_FILES:
            errors.append(f"skills/wiki/{root_f}: unexpected root file (only SKILL.md and _index.md allowed)")

    # 1. SKILL.md cross-host contract
    if "SKILL.md" not in files:
        errors.append("skills/wiki/SKILL.md is missing")
    else:
        skill_txt = files["SKILL.md"]
        m_sk = re.match(r"^---\nname: wiki\ndescription: (\"[^\n]+\")\n---\n([\s\S]*)$", skill_txt)
        if not m_sk:
            errors.append("SKILL.md: must carry exact 2-key frontmatter (name: wiki + quoted description)")
        else:
            try:
                desc_val = json.loads(m_sk.group(1))
            except Exception as exc:
                errors.append(f"SKILL.md: description is not valid JSON string: {exc}")
                desc_val = ""
            norm_desc = re.sub(r"\s+", " ", desc_val).strip()
            if not (1 <= len(norm_desc) <= DSH_DESC_MAX):
                errors.append(f"SKILL.md: normalized description length {len(norm_desc)} must be 1..{DSH_DESC_MAX}")
            sk_body = m_sk.group(2).strip()
            if len(sk_body) <= DSH_PRUNER_CP:
                errors.append(
                    f"SKILL.md: body codepoint length {len(sk_body)} must exceed {DSH_PRUNER_CP} cp for DSH 2-chunk positive control"
                )

    # 2. _index.md Knowledge Wiki catalog contract
    if "_index.md" not in files:
        errors.append("skills/wiki/_index.md is missing")
    else:
        idx_txt = files["_index.md"]
        if raw_sizes["_index.md"] > MAX_NODE_BYTES:
            errors.append(f"_index.md: {raw_sizes['_index.md']} B exceeds {MAX_NODE_BYTES} B ceiling")
        m_wts = re.search(r"^## Where to start\n([\s\S]*?)(?=^## |\Z)", idx_txt, flags=re.M)
        if not m_wts:
            errors.append("_index.md: missing '## Where to start' opening section")
        else:
            wts_lines = [ln for ln in m_wts.group(1).strip().splitlines() if ln.strip()]
            if not (1 <= len(wts_lines) <= 40):
                errors.append(f"_index.md: '## Where to start' must be 1..40 non-empty lines, got {len(wts_lines)}")

    # 3. Knowledge Wiki 10 graph integrity checks
    stems: dict[str, list[str]] = {}
    for rel in files:
        stems.setdefault(Path(rel).stem, []).append(rel)
    for stem, paths in stems.items():
        if len(paths) > 1:
            errors.append(f"duplicate_slug '{stem}' across files: {paths}")

    findings: dict[str, list] = {
        k: []
        for k in (
            "dangling_links",
            "path_links",
            "bad_slugs",
            "name_mismatch",
            "split_aliases",
            "shared_aliases",
            "stubs",
            "not_indexed",
            "indexed_missing",
            "oversized",
        )
    }
    claimed_aliases: dict[str, list[str]] = {}

    idx_no_fence = "\n".join(ln for _, ln in strip_fences(files.get("_index.md", "")))
    idx_unquoted = CODE_SPAN_RE.sub("", idx_no_fence)
    index_targets = {t.strip() for t in WIKILINK_RE.findall(idx_unquoted)}
    skill_text = files.get("SKILL.md", "")

    private_tokens = discover_private_tokens(extra_private_tokens)
    private_re = (
        re.compile(r"\b(?:" + "|".join(re.escape(t) for t in private_tokens) + r")\b", re.I)
        if private_tokens
        else None
    )
    secret_re = re.compile(r"(?:sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|Bearer\s+[A-Za-z0-9._-]{16,})")
    email_re = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")

    # Retired patterns (evaluated on active text after stripping `(was ... until YYYY-MM-DD)` history clauses)
    retired_checks: list[tuple[str, re.Pattern[str]]] = [
        ("retired design-kernel", re.compile(re.escape(TOK_DESIGN_KERNEL), re.I)),
        ("retired designer command", re.compile(re.escape(TOK_CMD_DESIGNER), re.I)),
        ("retired Design Sprint workflow", re.compile(r"\b" + re.escape(TOK_DESIGN_SPRINT) + r"\b")),
        ("retired mark-done rule", re.compile(r"\b" + re.escape(TOK_MARK_DONE) + r"\b", re.I)),
        (
            "retired 4-column How table",
            re.compile(r"four-column work-item table\s+is\s+required|\|\s*Work item\s*\|\s*Done when\s*\|", re.I),
        ),
        (
            "retired Sprint standing HMW table",
            re.compile(r"\|\s*HMW\s*\|\s*PBI\s*\||standing HMW table in SprintBacklog", re.I),
        ),
        ("retired relay-limits rule", re.compile(r"\b" + re.escape(TOK_RELAY_LIMITS) + r"\b", re.I)),
        ("retired active scrum/documents path", re.compile(re.escape(TOK_DOCS_OLD))),
    ]
    if has_raw08:
        retired_checks.extend([
            (
                "superseded 4-Gate / no-gate-before-Test claim (RAW-08)",
                re.compile(
                    r"\bfour explicit (?:Sprint )?gates\b|\bfour Sprint gates\b|\bfour (?:non-linear |IDEO )?mode gates\b|"
                    r"\b4 mode `Gate`s\b|\bungated Increment-to-Test\b|\bungated `?4\. Increment -> 5\. Test`?|"
                    r"(?:no|having no) `?gate`? (?:sits )?between `?(?:## )?4\. Increment`? and `?(?:## )?5\. Test`?|"
                    r"no `?gate`? between `?4\. Prototype`? and `?5\. Test`?|"
                    r"`?4\. Prototype <-> 5\. Test`? ungated|flows(?: directly)? into `?5\. Test`? ungated|"
                    r"leaving `?4\. Prototype`? and `?5\. Test`? unseparated|"
                    r"no gate interrupting the `?Prototype`?",
                    re.I,
                ),
            ),
            (
                "superseded blanket Workflow ban on briefs (RAW-08)",
                re.compile(
                    r"forbid unrequested (?:multi-agent |multi-perspective )?`?Workflow`?(?: fan-out)?|"
                    r"forbid[s]? `?Workflow`? fan-out on locked-scope",
                    re.I,
                ),
            ),
        ])

    departures_found = False

    for rel, text in sorted(files.items()):
        stem = Path(rel).stem
        if STUB_RE.match(text):
            findings["stubs"].append(rel)
            continue

        is_root = "/" not in rel
        if not is_root and not SLUG_RULE.match(stem):
            findings["bad_slugs"].append(rel)

        if rel != "SKILL.md" and raw_sizes[rel] > MAX_NODE_BYTES:
            findings["oversized"].append((rel, raw_sizes[rel]))

        # Escape & concrete relative link checks
        no_fence_lines = strip_fences(text)
        no_fence_text = "\n".join(ln for _, ln in no_fence_lines)

        for esc_m in ESCAPE_LINK_RE.finditer(no_fence_text):
            errors.append(f"skills/wiki/{rel}: cross-plugin/parent '../' escape forbidden: '{esc_m.group(1)}'")

        for rel_m in REL_PATH_RE.finditer(no_fence_text):
            target_rel = rel_m.group(1)
            if ".." in target_rel.split("/") or not (wiki_dir / target_rel).is_file():
                errors.append(f"skills/wiki/{rel}: broken skill-relative path '{target_rel}'")

        # Bare [[wikilinks]] graph check outside fences and code spans
        for line_no, line in no_fence_lines:
            unquoted = CODE_SPAN_RE.sub("", line)
            for wl in WIKILINK_RE.findall(unquoted):
                target = wl.strip()
                t_stem = Path(target).stem if ("/" in target or target.endswith(".md")) else target
                if t_stem not in stems:
                    findings["dangling_links"].append((f"{rel}:{line_no}", target))
                elif t_stem != target:
                    findings["path_links"].append((f"{rel}:{line_no}", target))

        # Privacy & credential hygiene
        if has_local_path_leak(text):
            errors.append(f"skills/wiki/{rel}: local filesystem path leaked")
        if secret_re.search(text) or email_re.search(text):
            errors.append(f"skills/wiki/{rel}: credential, token, or email leaked")
        if private_re and private_re.search(text):
            hit = private_re.search(text).group(0)
            errors.append(f"skills/wiki/{rel}: private username or sibling repository name leaked ('{hit}')")

        # Anti-regression check on active prose (excluding `(was ... until YYYY-MM-DD)` history clauses)
        active_prose = strip_temporal_was(no_fence_text)
        for label, pat in retired_checks:
            for line in active_prose.splitlines():
                if label == "retired active scrum/documents path" and re.search(r"ignor(?:e|ing)\s+legacy", line, re.I):
                    continue
                if pat.search(line):
                    errors.append(f"skills/wiki/{rel}: {label} matched in '{line[:110]}'")
                    break

        if is_root:
            continue

        # Topic node frontmatter, aliases, indexing, SKILL.md dual routing, and line-level provenance
        if stem not in index_targets or rel not in idx_no_fence:
            findings["not_indexed"].append(rel)
        if rel not in skill_text or f"[[{stem}]]" not in skill_text:
            errors.append(
                f"skills/wiki/{rel}: topic node must be routed from SKILL.md with both '[[{stem}]]' and '{rel}'"
            )

        fm, body = parse_frontmatter(text)
        if not fm:
            errors.append(f"skills/wiki/{rel}: invalid or missing YAML frontmatter")
            continue
        fm_line_offset = text[: len(text) - len(body)].count("\n")

        expected_keys = {"name", "description", "aliases", "sources", "updated"}
        if set(fm.keys()) != expected_keys:
            errors.append(f"skills/wiki/{rel}: frontmatter keys {sorted(fm.keys())} must equal {sorted(expected_keys)}")
        fm_name = fm.get("name", "").strip("\"'")
        if fm_name != stem:
            findings["name_mismatch"].append((rel, fm_name))
        fm_desc = fm.get("description", "")
        if not (len(fm_desc) >= 12 and fm_desc.startswith('"') and fm_desc.endswith('"')):
            errors.append(f"skills/wiki/{rel}: frontmatter description must be a non-empty double-quoted string")
        fm_upd = fm.get("updated", "").strip("\"'")
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", fm_upd):
            errors.append(f"skills/wiki/{rel}: updated '{fm_upd}' must be YYYY-MM-DD")

        aliases, all_quoted = parse_inline_list(fm.get("aliases", ""))
        if not aliases or not all_quoted:
            errors.append(f"skills/wiki/{rel}: aliases must be a non-empty inline list of double-quoted strings")
        claimed_aliases.setdefault(stem.lower(), []).append(rel)
        for al in aliases:
            al_norm = al.strip().lower()
            if not al_norm or al_norm in LEGAL_SUFFIXES:
                findings["split_aliases"].append((rel, al))
            elif al_norm != stem.lower():
                claimed_aliases.setdefault(al_norm, []).append(rel)

        src_items, _ = parse_inline_list(fm.get("sources", ""))
        if not src_items:
            errors.append(f"skills/wiki/{rel}: frontmatter sources list must be non-empty")
        fm_source_norms: set[str] = set()
        for st in src_items:
            st_norm = re.sub(r"\s*§\s*", "#", st.strip())
            fm_source_norms.add(st_norm)
            err = verify_source_token(st.replace("#", " §"), raw_registry, repo_root, attrib_text)
            if err:
                errors.append(f"skills/wiki/{rel}: frontmatter source '{st}': {err}")

        # Attribution header consistency if quoting canonical guides
        has_src_hdr = bool(re.search(r"^> Source:\s+.+$", body, flags=re.M))
        has_lic_hdr = bool(re.search(r"^> License:\s+.+$", body, flags=re.M))
        if has_src_hdr != has_lic_hdr:
            errors.append(f"skills/wiki/{rel}: '> Source:' and '> License:' must appear together")

        if stem == "departures":
            departures_found = True
            if not re.search(r"^# Departures from the Official Guides\s*$", body, flags=re.M | re.I):
                errors.append(f"skills/wiki/{rel}: must preserve '# Departures from the Official Guides' heading")

        # Line-level & inline `(was ... [source: ...])` provenance checks across body lines
        cur_h2 = ""
        fact_count = 0
        body_source_norms: set[str] = set()
        for body_line_no, line in strip_fences(body):
            file_line_no = fm_line_offset + body_line_no
            unquoted_line = CODE_SPAN_RE.sub("", line)
            for pm_any in INLINE_PROVENANCE_RE.finditer(unquoted_line):
                for raw_tok in pm_any.group(1).split(","):
                    err = verify_source_token(raw_tok, raw_registry, repo_root, attrib_text)
                    if err:
                        errors.append(
                            f"skills/wiki/{rel}:{file_line_no}: inline provenance '{raw_tok.strip()}': {err}"
                        )
                    inline_norm = re.sub(r"\s*§\s*", "#", raw_tok.strip())
                    if inline_norm:
                        body_source_norms.add(inline_norm)
                        if inline_norm not in fm_source_norms:
                            errors.append(
                                f"skills/wiki/{rel}:{file_line_no}: inline provenance '{raw_tok.strip()}' missing from frontmatter sources"
                            )

            h2_m = re.match(r"^##\s+(.+?)\s*$", line)
            if h2_m:
                cur_h2 = h2_m.group(1).strip().lower()
                continue
            if not cur_h2 or cur_h2 in {"related nodes", "see also"}:
                continue
            if re.match(r"^(?:[-*]|\d+\.)\s+", line):
                if not PROVENANCE_TAIL_RE.search(line):
                    errors.append(
                        f"skills/wiki/{rel}:{file_line_no}: fact bullet under '## {cur_h2}' lacks trailing '[source: <ID> | as-of: YYYY-MM-DD]'"
                    )
                else:
                    fact_count += 1
        for unused_src in sorted(fm_source_norms - body_source_norms):
            errors.append(
                f"skills/wiki/{rel}: frontmatter source '{unused_src}' is unreferenced in node body"
            )
        if fact_count < 3 and stem != "departures":
            errors.append(f"skills/wiki/{rel}: expected >= 3 provenance-tagged fact bullets, found {fact_count}")

    findings["shared_aliases"] = [(a, sorted(set(ps))) for a, ps in claimed_aliases.items() if len(set(ps)) > 1]
    findings["indexed_missing"] = sorted(t for t in index_targets if t not in stems)

    for k, vals in findings.items():
        for v in vals:
            errors.append(f"knowledge_wiki_lint.{k}: {v}")

    if not departures_found:
        errors.append("Knowledge Wiki must include a 'departures.md' node for check_docs.py alignment")

    # 4. L0 core plugin unidirectional zero reverse-reference guard
    l0_dir = repo_root / "plugins" / "ideo-scrum"
    if l0_dir.is_dir():
        rev_re = re.compile(
            r"\b(?:ideo-scrum-" + TOK_WIKI + r"|" + TOK_RULES_LAYER + r"|skills/" + TOK_MEM + r"|skills/" + TOK_WIKI + r")\b",
            re.I,
        )
        for p in sorted(l0_dir.rglob("*")):
            if p.is_file() and p.suffix in {".md", ".json", ".sh", ".html"}:
                txt = p.read_text(encoding="utf-8", errors="ignore")
                if rev_re.search(txt):
                    errors.append(f"{p.relative_to(repo_root).as_posix()}: L0 reverse reference to rules/wiki forbidden")

    # 5. package.json isolation check
    pkg_p = repo_root / "package.json"
    if pkg_p.is_file():
        pkg = json.loads(read_lf(pkg_p))
        for entry in pkg.get("files", []):
            if "raws" in str(entry).lower():
                errors.append(f"package.json: files entry '{entry}' must never pack raws/")

    # 6. Active repo files zero stale skills/wiki/details/ reference check
    stale_details_tok = "skills/" + TOK_WIKI + "/" + TOK_DETAILS + "/"
    active_watch_paths = [
        "README.md",
        "README.zh-CN.md",
        "ATTRIBUTION.md",
        ".gitignore",
        "docs/glossary.md",
        "docs/quick-start.md",
        "docs/quick-start.zh-CN.md",
        "docs/maintaining.md",
        "docs/maintaining.zh-CN.md",
        "scripts/check_docs.py",
        "scripts/board_check/check.py",
    ]
    for rel_watch in active_watch_paths:
        wp = repo_root / rel_watch
        if wp.is_file():
            wtxt = wp.read_text(encoding="utf-8", errors="ignore")
            if stale_details_tok in wtxt:
                errors.append(f"{rel_watch}: stale '{stale_details_tok}' reference must be migrated to new Wiki domain path")

    return {
        "ok": len(errors) == 0,
        "topic_nodes": len(topic_files),
        "domains": sorted(domain_dirs_used),
        "has_raw08": has_raw08,
        "findings": {k: len(v) for k, v in findings.items()},
        "errors": errors,
    }


def sanitize_text(text: str, private_tokens: list[str]) -> str:
    sys_tag_re = re.compile(
        r"<(?:system-reminder|local-command-[^>]*|command-message|command-name|command-args)[\s\S]*?"
        r"</(?:system-reminder|local-command-[^>]*|command-message|command-name|command-args)>",
        re.I,
    )
    win_bs_re = re.compile(r"(?<![A-Za-z0-9])[A-Za-z]:\\[^\s\"'<>`|)\]]+")
    win_slash_re = re.compile(r"(?<![A-Za-z0-9_.\-:/])[A-Za-z]:/(?!/)[A-Za-z0-9_.\-][^\s\"'<>`|)\]]*")
    posix_user_re = re.compile(
        r"(?<![A-Za-z0-9_.\-:/])/(?:(?:[A-Za-z]|mnt/[A-Za-z])/)?(?:Users|home)/[^\s\"'<>`|)\]]+"
    )
    msys_mount_re = re.compile(
        r"(?<![A-Za-z0-9_.\-:/])/[A-Za-z]/(?:Users|home|IDEO-Scrum)[^\s\"'<>`|)\]]*",
        re.I,
    )
    secret_re = re.compile(r"(?:sk-[A-Za-z0-9_-]{16,}|Bearer\s+[A-Za-z0-9._-]{16,}|ghp_[A-Za-z0-9]{20,})")
    email_re = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")

    out = sys_tag_re.sub("", text)
    out = secret_re.sub("<REDACTED_SECRET>", out)
    out = FILE_URI_PATH_RE.sub("<LOCAL_PATH>", out)
    out = win_bs_re.sub("<LOCAL_PATH>", out)
    out = win_slash_re.sub("<LOCAL_PATH>", out)
    out = posix_user_re.sub("<LOCAL_PATH>", out)
    out = msys_mount_re.sub("<LOCAL_PATH>", out)
    out = email_re.sub("<EMAIL>", out)
    for tok in private_tokens:
        if len(tok) >= 4:
            out = re.sub(rf"\b{re.escape(tok)}\b", "<PRIVATE_TOKEN>", out, flags=re.I)
    return out.strip()


def prepare_corpus(
    out_dir: Path,
    repo_root: Path,
    transcripts_only: bool = False,
    project_glob: str | None = None,
    primary_session_prefix: str | None = None,
    projects_home: Path | None = None,
) -> dict:
    assert_external_out_dir(out_dir, repo_root)
    if out_dir.exists():
        shutil.rmtree(out_dir)
    docs_dir = out_dir / "docs"
    batches_root = out_dir / "batches"
    docs_dir.mkdir(parents=True, exist_ok=True)
    batches_root.mkdir(parents=True, exist_ok=True)

    private_tokens = discover_private_tokens()
    staged_docs: list[tuple[str, str]] = []

    if not transcripts_only:
        # 1. L1 immutable raws/01..NN (parse frontmatter on LF-normalized text prior to redaction)
        for p in sorted((repo_root / "raws").glob("[0-9][0-9]-*.md")):
            raw_txt = read_lf(p)
            fm, _ = parse_frontmatter(raw_txt)
            rid = (fm or {}).get("id", p.stem[:6]).strip("\"'")
            txt = sanitize_text(raw_txt, private_tokens)
            hdr = f"[SOURCE: {rid} | file: raws/{p.name} | tier: L1-PRIMARY-IMMUTABLE | as-of: 2026-12-12]"
            staged_docs.append((f"01_l1_{p.stem}.txt", f"{hdr}\n\n{txt}\n"))

        # 2. L0 canonical interface digest (templates, commands, stakeholder, DSH adapter)
        l0_parts: list[str] = []
        for rel in [
            "plugins/ideo-scrum/commands/master.md",
            "plugins/ideo-scrum/commands/developer.md",
            "plugins/ideo-scrum/commands/supporter.md",
            "plugins/ideo-scrum/agents/stakeholder.md",
            "plugins/ideo-scrum/template/product-backlog-template.md",
            "plugins/ideo-scrum/template/sprint-backlog-template.md",
            "plugins/ideo-scrum/template/ideo-backlog-template.md",
            "plugins/ideo-scrum/skills/sprint-kernel/SKILL.md",
            "plugins/ideo-scrum/skills/scrum-kernel/SKILL.md",
            "dsh/index.js",
        ]:
            fp = repo_root / rel
            if fp.is_file():
                l0_parts.append(f"==== FILE: {rel} ====\n{sanitize_text(read_lf(fp), private_tokens)}")
        hdr_l0 = (
            "[SOURCE: L0-CORE | tier: L0-READONLY-BOUNDARY | as-of: 2026-12-12 | "
            "note: Wiki must align with L0 without contradicting it or copying CC BY-NC-SA d.school text]"
        )
        staged_docs.append(("02_l0_core_contracts.txt", hdr_l0 + "\n\n" + "\n\n".join(l0_parts) + "\n"))

        # 3. L2 post-v0.8 Sprint archives (S28+), ProductBacklog §§1-3.1, and ExpertNotes
        sprint_entries: list[tuple[int, str, Path]] = []
        sprint_dir = repo_root / "scrum" / "sprint"
        if sprint_dir.is_dir():
            for sp in sprint_dir.glob("sprint-[0-9]*-*.md"):
                m_num = re.match(r"^sprint-(\d+)-", sp.name)
                if m_num and int(m_num.group(1)) >= 28:
                    sprint_entries.append((int(m_num.group(1)), m_num.group(1), sp))
        sprint_entries.sort(key=lambda item: (item[0], item[2].name))

        s_arch_parts: list[str] = []
        max_nn = 37
        for num_val, nn_str, sp in sprint_entries:
            max_nn = max(max_nn, num_val)
            s_arch_parts.append(
                f"[SOURCE: S{nn_str} | file: scrum/sprint/{sp.name} | tier: L2-SPRINT-ARCHIVE | as-of: 2026-12-12]\n"
                + sanitize_text(read_lf(sp), private_tokens)
            )
        if s_arch_parts:
            staged_docs.append((f"03_l2_sprints_28_to_{max_nn}.txt", "\n\n---\n\n".join(s_arch_parts) + "\n"))

        pb_p = repo_root / "scrum" / "ProductBacklog.md"
        en_p = repo_root / "docs" / "ExpertNotes.md"
        ctx_parts: list[str] = []
        if pb_p.is_file():
            pb_lines = read_lf(pb_p).splitlines()[:135]
            ctx_parts.append("==== scrum/ProductBacklog.md (sections 1-3.1) ====\n" + sanitize_text("\n".join(pb_lines), private_tokens))
        if en_p.is_file():
            ctx_parts.append(
                "==== docs/ExpertNotes.md (early voice-of-customer; note pre-v0.8 Design Sprint terms inside were later retired in S28/RAW-01..07) ====\n"
                + sanitize_text(read_lf(en_p), private_tokens)
            )
        if ctx_parts:
            staged_docs.append((
                "04_l2_product_context_and_expert_notes.txt",
                "[SOURCE: L2-CONTEXT | tier: L2-HISTORY | as-of: 2026-12-12]\n\n" + "\n\n".join(ctx_parts) + "\n",
            ))

    # 4. Post-v0.8 (Sprint 28+) Master & Developer JSONL transcripts with fork-prefix deduplication
    effective_projects_home = projects_home if projects_home is not None else (Path.home() / ".claude" / "projects")
    default_slug = derive_claude_project_slug(repo_root)
    effective_glob = project_glob or f"{default_slug}*"

    seen_turn_hashes: set[str] = set()
    transcript_count = 0
    if effective_projects_home.is_dir():
        candidates: list[tuple[str, Path]] = []
        for pdir in sorted(effective_projects_home.glob(effective_glob)):
            if not pdir.is_dir() or "sprint-38-" in pdir.name.lower():
                continue
            for jf in sorted(pdir.glob("*.jsonl")):
                mtime = datetime.datetime.fromtimestamp(jf.stat().st_mtime)
                if mtime >= datetime.datetime(2026, 11, 23, 12, 0):
                    candidates.append((f"{pdir.name}/{jf.stem[:8]}", jf))

        def _candidate_sort_key(item: tuple[str, Path]) -> tuple[int, int, int, str]:
            label, jf = item
            pin_rank = 0 if (primary_session_prefix and jf.name.startswith(primary_session_prefix)) else 1
            root_dir_rank = 0 if jf.parent.name == default_slug else 1
            try:
                neg_size = -jf.stat().st_size
            except OSError:
                neg_size = 0
            return (pin_rank, root_dir_rank, neg_size, label)

        # Process main-checkout / largest canonical parent sessions before forked side-chats
        candidates.sort(key=_candidate_sort_key)

        for label, jf in candidates:
            turns: list[str] = []
            first_ts = last_ts = title = ""
            u_cnt = a_cnt = 0
            title_f = jf.parent / jf.stem / "custom-title.json"
            if title_f.is_file():
                try:
                    title = json.loads(read_lf(title_f)).get("customTitle", "")
                except Exception:
                    pass
            with jf.open("r", encoding="utf-8", errors="replace") as f:
                for line in f:
                    try:
                        obj = json.loads(line)
                    except Exception:
                        continue
                    t = obj.get("type")
                    if t == "custom-title" and obj.get("customTitle"):
                        title = obj.get("customTitle")
                        continue
                    if t not in ("user", "assistant"):
                        continue
                    ts = str(obj.get("timestamp") or "")
                    if ts:
                        if not first_ts:
                            first_ts = ts
                        last_ts = ts
                    u_cnt += int(t == "user")
                    a_cnt += int(t == "assistant")
                    content = (obj.get("message") or {}).get("content")
                    texts: list[str] = []
                    if isinstance(content, str):
                        texts.append(content)
                    elif isinstance(content, list):
                        for blk in content:
                            if isinstance(blk, dict) and blk.get("type") == "text":
                                texts.append(str(blk.get("text") or ""))
                    cleaned = sanitize_text("\n".join(texts), private_tokens)
                    if len(cleaned) < 8:
                        continue
                    sig = hashlib.sha1(f"{ts[:19]}|{t}|{cleaned[:200]}".encode("utf-8")).hexdigest()
                    if sig in seen_turn_hashes:
                        continue
                    seen_turn_hashes.add(sig)
                    if len(cleaned) > 3200:
                        cleaned = cleaned[:2100] + "\n...[long block trimmed]...\n" + cleaned[-700:]
                    speaker = "PO_OR_PEER" if t == "user" else "ROLE_AGENT"
                    turns.append(f"### [{ts[:19]}] {speaker}\n{cleaned}")

            if last_ts < "2026-11-23T12:00" or (u_cnt + a_cnt) < 12 or not turns:
                continue
            transcript_count += 1
            safe_title = sanitize_text(title or label, private_tokens).replace("\n", " ")[:80]
            as_of = last_ts[:10] if re.match(r"^\d{4}-\d{2}-\d{2}", last_ts) else "2026-12-12"
            hdr = (
                f"[SOURCE: TRANSCRIPT-{transcript_count:02d} | session_role: {safe_title} | "
                f"window: {first_ts[:16]}..{last_ts[:16]} | tier: L1-DIALOGUE-TRANSCRIPT | as-of: {as_of} | "
                f"authority_note: Later RAW-01..08 decisions override earlier exploratory remarks]"
            )
            slug_name = re.sub(r"[^a-z0-9]+", "_", label.lower()).strip("_")
            staged_docs.append((f"10_tr_{transcript_count:02d}_{slug_name}.txt", hdr + "\n\n" + "\n\n".join(turns) + "\n"))

    # Write individual normalized docs & slice >BATCH_CHARS into provenance-preserving parts (Knowledge Wiki Cell 14)
    pieces: list[tuple[str, str]] = []
    for fname, body in staged_docs:
        write_lf(docs_dir / fname, body)
        first_nl = body.find("\n\n")
        prov_hdr = body[:first_nl] if first_nl != -1 else "[SOURCE: CORPUS]"
        if len(body) <= BATCH_CHARS:
            pieces.append((fname, body))
        else:
            paras = body[first_nl + 2:].split("\n\n")
            cur_chunk: list[str] = []
            cur_len = len(prov_hdr) + 30
            part_no = 1
            for para in paras:
                if cur_chunk and cur_len + len(para) + 2 > BATCH_CHARS:
                    part_name = fname.replace(".txt", f".part{part_no:02d}.txt")
                    pieces.append((part_name, f"{prov_hdr}\n[PART {part_no}]\n\n" + "\n\n".join(cur_chunk) + "\n"))
                    part_no += 1
                    cur_chunk = []
                    cur_len = len(prov_hdr) + 30
                cur_chunk.append(para)
                cur_len += len(para) + 2
            if cur_chunk:
                part_name = fname.replace(".txt", f".part{part_no:02d}.txt")
                pieces.append((part_name, f"{prov_hdr}\n[PART {part_no}]\n\n" + "\n\n".join(cur_chunk) + "\n"))

    # Pack pieces greedily into batch-01..batch-NN (<= BATCH_CHARS per batch)
    batches: list[list[tuple[str, str]]] = []
    cur_batch: list[tuple[str, str]] = []
    cur_batch_chars = 0
    for pname, ptext in pieces:
        if cur_batch and cur_batch_chars + len(ptext) > BATCH_CHARS:
            batches.append(cur_batch)
            cur_batch = []
            cur_batch_chars = 0
        cur_batch.append((pname, ptext))
        cur_batch_chars += len(ptext)
    if cur_batch:
        batches.append(cur_batch)

    batch_manifest: list[dict] = []
    for idx, b_items in enumerate(batches, 1):
        b_dir = batches_root / f"batch-{idx:02d}"
        b_dir.mkdir(parents=True, exist_ok=True)
        for pname, ptext in b_items:
            write_lf(b_dir / pname, ptext)
        batch_manifest.append({
            "batch": f"batch-{idx:02d}",
            "path": b_dir.as_posix(),
            "files": [pname for pname, _ in b_items],
            "chars": sum(len(pt) for _, pt in b_items),
        })

    summary = {
        "out_dir": out_dir.as_posix(),
        "documents_staged": len(staged_docs),
        "transcripts_included": transcript_count,
        "pieces": len(pieces),
        "batch_count": len(batches),
        "total_chars": sum(b["chars"] for b in batch_manifest),
        "batches": batch_manifest,
    }
    write_lf(out_dir / "manifest.json", json.dumps(summary, indent=2, ensure_ascii=False) + "\n")
    return summary


def build_synthetic_fixture(base: Path) -> Path:
    """Create a valid minimal 15-node Knowledge Wiki repo fixture for mutation selftests."""
    (base / "raws").mkdir(parents=True)
    (base / "scrum" / "sprint").mkdir(parents=True)
    (base / "plugins" / "ideo-scrum" / "commands").mkdir(parents=True)
    wiki = base / "plugins" / "ideo-scrum-wiki" / "skills" / "wiki"
    for d in ("roles", "artifacts", "workflows", "architecture"):
        (wiki / d).mkdir(parents=True)

    write_lf(
        base / "package.json",
        json.dumps({"name": "demo", "files": ["plugins/ideo-scrum/skills/", "plugins/ideo-scrum-wiki/skills/"]}) + "\n",
    )
    write_lf(base / "ATTRIBUTION.md", "\n".join(CANONICAL_SOURCES.values()) + "\n")
    write_lf(base / "scrum" / "sprint" / "sprint-36-demo.md", "# S36\n")
    write_lf(base / "plugins" / "ideo-scrum" / "commands" / "master.md", "# Master\nPure canonical L0.\n")
    write_lf(base / "raws" / "_schema.md", "# Schema\n")
    write_lf(
        base / "raws" / "_log.md",
        "## [2026-12-12T15:50:00+08:00[Asia/Shanghai]] compile | Baseline fixture compile\n",
    )
    write_lf(
        base / "raws" / "01-core.md",
        "---\nid: RAW-01\nstatus: immutable-raw\n---\n\n# Raw 01\n\n## 1. Core\n\n### 1.1 Rule\nText.\n",
    )
    write_lf(
        base / "raws" / "08-delta.md",
        "---\nid: RAW-08\nstatus: immutable-raw\n---\n\n# Raw 08\n\n## 1. Gates\n\n### 1.1 Five Gates\nText.\n",
    )

    specs = [
        ("architecture", "departures"),
        ("architecture", "dual-host-toggle"),
        ("roles", "five-roles"),
        ("roles", "context-protection"),
        ("roles", "delegation-ceiling"),
        ("roles", "supporter-relay"),
        ("roles", "stakeholder-review"),
        ("artifacts", "scrum-workspace"),
        ("artifacts", "commitments-contract"),
        ("artifacts", "product-log"),
        ("artifacts", "stateless-board"),
        ("workflows", "stage-gates"),
        ("workflows", "timed-waiting"),
        ("workflows", "sprint-execution"),
        ("workflows", "independent-test"),
    ]

    idx_lines = [
        "# Knowledge Wiki Index",
        "",
        "## Where to start",
        "",
        "- Start at [[five-roles]] (`roles/five-roles.md`) or [[stage-gates]] (`workflows/stage-gates.md`).",
        "",
        "## Catalog",
        "",
    ]
    sk_lines = [
        "---",
        "name: wiki",
        'description: "Use when working as an ideo-scrum role to follow compiled Knowledge Wiki conventions."',
        "---",
        "",
        "# IDEO-Scrum Knowledge Wiki",
        "",
        "Start at `_index.md` for the full catalog. Note: `IDEO_SCRUM_RULES=off` is only a headless test override.",
        "",
    ]

    for dom, slug in specs:
        rel = f"{dom}/{slug}.md"
        idx_lines.append(f"- [[{slug}]] (`{rel}`) — covers {slug}.")
        sk_lines.append(f"- [[{slug}]] (`{rel}`): {slug} guidance. " + ("Context padding for >8192 cp chunking. " * 14))
        peer_dom, peer_slug = specs[0] if slug != "departures" else specs[1]
        if slug == "departures":
            body = "\n".join([
                "---",
                f"name: {slug}",
                f'description: "Intentional departures from official Scrum guides ({slug})."',
                f'aliases: ["{slug}-alias"]',
                'sources: ["RAW-01#1.1", "SGEP-2026.1"]',
                'updated: "2026-12-12"',
                "---",
                "",
                "# Departures from the Official Guides",
                "",
                "> Source: Scrum Guide Expansion Pack v2026.1",
                "> License: CC BY-SA 4.0",
                "",
                "## Core Departure",
                "",
                "- Only the Product Owner must be human, pairing with [[" + peer_slug + "]]. [source: RAW-01 §1.1, SGEP-2026.1 | as-of: 2026-12-12]",
                "",
                "## Related nodes",
                "",
                f"- [[{peer_slug}]] (`{peer_dom}/{peer_slug}.md`)",
                "",
            ])
        else:
            hist = (
                " (was 4 gates with no gate before Test until 2026-12-12, [source: RAW-08 §1.1 | as-of: 2026-12-12])"
                if slug == "stage-gates"
                else ""
            )
            leg_ignore = " while ignoring legacy scrum/" + "docu" + "ments/ archives" if slug == "stateless-board" else ""
            body = "\n".join([
                "---",
                f"name: {slug}",
                f'description: "Operational conventions and provenance for {slug}."',
                f'aliases: ["{slug}-rule"]',
                'sources: ["RAW-01#1.1", "RAW-08#1.1", "S36", "SG2020"]',
                'updated: "2026-12-12"',
                "---",
                "",
                f"# {slug.replace('-', ' ').title()}",
                "",
                "## Rules",
                "",
                f"- Rule one for {slug}{hist}{leg_ignore} linking [[{peer_slug}]]. [source: RAW-01 §1.1, RAW-08 §1.1 | as-of: 2026-12-12]",
                f"- Rule two for {slug} verified in archive. [source: S36 | as-of: 2026-12-12]",
                f"- Rule three for {slug} aligned with Scrum Guide. [source: SG2020 | as-of: 2026-12-12]",
                "",
                "## Related nodes",
                "",
                f"- [[{peer_slug}]] (`{peer_dom}/{peer_slug}.md`)",
                "",
            ])
        write_lf(wiki / dom / f"{slug}.md", body)

    write_lf(wiki / "_index.md", "\n".join(idx_lines) + "\n")
    sk_body = "\n".join(sk_lines) + "\n\n" + ("Additional operational overview prose for DSH multi-chunk positive control. " * 45) + "\n"
    write_lf(wiki / "SKILL.md", sk_body)
    return base


def run_selftest() -> int:
    failures: list[str] = []
    fake_priv = "Priv" + "SiblingVault"
    cases_run = 0

    with tempfile.TemporaryDirectory(prefix="wiki-lint-selftest-") as tmp:
        tmp_path = Path(tmp)
        base = build_synthetic_fixture(tmp_path / "clean")
        res = check_wiki_repo(base, extra_private_tokens=[fake_priv])
        cases_run += 1
        if not res["ok"]:
            failures.append(f"clean baseline fixture failed: {res['errors']}")

        def expect_fail(case_name: str, mutator, needles: str | list[str]) -> None:
            nonlocal cases_run
            cases_run += 1
            req_needles = [needles] if isinstance(needles, str) else needles
            case_dir = tmp_path / re.sub(r"[^a-z0-9]+", "_", case_name.lower())
            shutil.copytree(base, case_dir)
            mutator(case_dir)
            r = check_wiki_repo(case_dir, extra_private_tokens=[fake_priv])
            if r["ok"]:
                failures.append(f"mutation '{case_name}' unexpectedly PASSED (expected {req_needles})")
            else:
                for nd in req_needles:
                    if not any(nd in e for e in r["errors"]):
                        failures.append(
                            f"mutation '{case_name}' failed with wrong errors {r['errors']} (missing '{nd}')"
                        )

        w = lambda d: d / "plugins" / "ideo-scrum-wiki" / "skills" / "wiki"

        # 1. Oversized > 6,144 B sub-node
        expect_fail(
            "oversized_node",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md") + ("x" * 6200),
            ),
            "oversized",
        )
        # 2. Dangling [[wikilink]]
        expect_fail(
            "dangling_wikilink",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("[[departures]]", "[[ghost-node]]"),
            ),
            "dangling_links",
        )
        # 3. Path-form [[roles/five-roles]] wikilink instead of bare slug
        expect_fail(
            "path_wikilink",
            lambda d: write_lf(
                w(d) / "roles" / "context-protection.md",
                read_lf(w(d) / "roles" / "context-protection.md").replace("[[departures]]", "[[architecture/departures]]"),
            ),
            "path_links",
        )
        # 4. Leftover MOVED TO stub
        expect_fail(
            "leftover_moved_stub",
            lambda d: write_lf(w(d) / "roles" / "old-roles.md", "MOVED TO [[five-roles]]\n"),
            "stubs",
        )
        # 5. Orphan node missing from _index.md
        expect_fail(
            "orphan_unindexed_node",
            lambda d: write_lf(
                w(d) / "_index.md",
                "\n".join(ln for ln in read_lf(w(d) / "_index.md").splitlines() if "timed-waiting" not in ln) + "\n",
            ),
            "not_indexed",
        )
        # 6. Shared duplicate alias across two nodes
        expect_fail(
            "shared_alias",
            lambda d: write_lf(
                w(d) / "roles" / "context-protection.md",
                read_lf(w(d) / "roles" / "context-protection.md").replace("context-protection-rule", "five-roles-rule"),
            ),
            "shared_aliases",
        )
        # 7. Frontmatter name mismatch
        expect_fail(
            "name_mismatch",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("name: five-roles", "name: wrong-slug"),
            ),
            "name_mismatch",
        )
        # 8. Fake / non-existent RAW-99 provenance + exact frontmatter-offset file line number (:13:)
        expect_fail(
            "fake_raw99_provenance_and_line_offset",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("RAW-01 §1.1", "RAW-99 §1.1"),
            ),
            ["unknown raw source 'RAW-99'", "skills/wiki/roles/five-roles.md:13:"],
        )
        # 9. Non-existent section RAW-01 §9.9
        expect_fail(
            "missing_raw_section",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("RAW-01 §1.1", "RAW-01 §9.9"),
            ),
            "unknown section '9.9' in RAW-01",
        )
        # 10. Missing line-level provenance on a topical fact bullet
        expect_fail(
            "untagged_fact_bullet",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("## Related nodes", "- Uncited claim.\n\n## Related nodes"),
            ),
            ["lacks trailing '[source:", "skills/wiki/roles/five-roles.md:17:"],
        )
        # 11. Superseded 4-Gate / no-gate-before-Test active regression when RAW-08 is present
        expect_fail(
            "superseded_4gate_regression",
            lambda d: write_lf(
                w(d) / "workflows" / "stage-gates.md",
                read_lf(w(d) / "workflows" / "stage-gates.md").replace(
                    "## Related nodes",
                    "- Sprint logs carry four explicit gates with no gate between 4. Increment and 5. Test. [source: RAW-01 §1.1 | as-of: 2026-12-12]\n\n## Related nodes",
                ),
            ),
            "superseded 4-Gate",
        )
        # 12. Superseded blanket Workflow ban regression
        expect_fail(
            "superseded_workflow_ban",
            lambda d: write_lf(
                w(d) / "roles" / "context-protection.md",
                read_lf(w(d) / "roles" / "context-protection.md").replace(
                    "## Related nodes",
                    "- Always forbid unrequested multi-agent Workflow runs on briefs. [source: RAW-01 §1.1 | as-of: 2026-12-12]\n\n## Related nodes",
                ),
            ),
            "superseded blanket Workflow ban",
        )
        # 13. Retired pre-v0.8 Design Sprint / | HMW | PBI | regression
        expect_fail(
            "retired_hmw_pbi_table",
            lambda d: write_lf(
                w(d) / "workflows" / "sprint-execution.md",
                read_lf(w(d) / "workflows" / "sprint-execution.md").replace(
                    "Rule two",
                    "Fill | HMW | PBI | in Sprint 2.1",
                ),
            ),
            "retired Sprint standing HMW table",
        )
        # 14. Cross-plugin ../ escape
        expect_fail(
            "cross_plugin_escape",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md") + "\nSee `../../ideo-scrum/SKILL.md`.\n",
            ),
            "escape forbidden",
        )
        # 15a. Private sibling repo name leak (independent of filesystem path leak)
        expect_fail(
            "private_sibling_repo_leak",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("Rule two", f"Learned in {fake_priv} repository"),
            ),
            "private username or sibling repository name leaked",
        )
        # 15b. Windows backslash path leak (independent of private sibling repo name leak)
        expect_fail(
            "local_win_backslash_path_leak",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("Rule two", r"Stored at C:\Users\alice\repo"),
            ),
            "local filesystem path leaked",
        )
        # 15c. Windows forward-slash drive path leak (`C:/Users/...`, `S:/...`)
        expect_fail(
            "local_win_forward_slash_path_leak",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("Rule two", "Stored at S:/Work/demo-project"),
            ),
            "local filesystem path leaked",
        )
        # 15d. POSIX /Users/... and /home/... local path leak
        expect_fail(
            "local_posix_home_path_leak",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("Rule two", "Stored at /home/alice/repo"),
            ),
            "local filesystem path leaked",
        )
        # 16. L0 reverse reference into wiki
        expect_fail(
            "l0_reverse_reference",
            lambda d: write_lf(
                d / "plugins" / "ideo-scrum" / "commands" / "master.md",
                "Load ideo-scrum-" + TOK_WIKI + " next.\n",
            ),
            "L0 reverse reference",
        )
        # 17. Legacy details/ directory leftover
        expect_fail(
            "legacy_details_dir",
            lambda d: (w(d) / TOK_DETAILS).mkdir(),
            f"skills/wiki/{TOK_DETAILS}/",
        )
        # 18. CRLF line endings forbidden inside shipped skills/wiki/
        expect_fail(
            "crlf_line_endings",
            lambda d: (w(d) / "roles" / "five-roles.md").write_bytes(
                (w(d) / "roles" / "five-roles.md").read_bytes().replace(b"\n", b"\r\n")
            ),
            "CRLF",
        )

        # 19. B1: Real git main repo + sibling linked worktree dual-root --out-dir guard
        cases_run += 1
        git_arena = tmp_path / "git_arena"
        main_repo = git_arena / "main_repo"
        wt_repo = git_arena / "linked_wt"
        main_repo.mkdir(parents=True)
        init_res = subprocess.run(["git", "-C", str(main_repo), "init", "-q"], capture_output=True, check=False)
        write_lf(main_repo / "README.md", "# test\n")
        subprocess.run(["git", "-C", str(main_repo), "add", "README.md"], capture_output=True, check=False)
        commit_res = subprocess.run(
            [
                "git",
                "-C",
                str(main_repo),
                "-c",
                "user.name=selftest",
                "-c",
                "user.email=selftest@example.invalid",
                "-c",
                "commit.gpgsign=false",
                "commit",
                "-q",
                "--no-gpg-sign",
                "-m",
                "init",
            ],
            capture_output=True,
            check=False,
        )
        wt_res = subprocess.run(
            ["git", "-C", str(main_repo), "worktree", "add", "-q", "-b", "wt-test", str(wt_repo)],
            capture_output=True,
            check=False,
        )
        if init_res.returncode != 0 or commit_res.returncode != 0 or wt_res.returncode != 0:
            failures.append("failed to initialize temporary git repo + linked worktree for B1 selftest")
        else:
            detected_common = git_common_root(wt_repo)
            if detected_common != main_repo.resolve():
                failures.append(
                    f"B1 git_common_root(wt_repo) expected '{main_repo.resolve()}', got '{detected_common}'"
                )
            for bad_internal in (wt_repo, wt_repo / "inside-wt", main_repo, main_repo / "inside-main"):
                try:
                    assert_external_out_dir(bad_internal, wt_repo)
                    failures.append(f"B1 dual-root guard failed to reject '{bad_internal}'")
                except ValueError:
                    pass

        # 20. B2: Ancestor directory --out-dir guard blocks destructive parent/root wipe
        cases_run += 1
        shutil.copytree(base, tmp_path / "b2_guard" / "nested_repo")
        b2_repo = tmp_path / "b2_guard" / "nested_repo"
        for ancestor_target in (git_arena, b2_repo.parent, Path(b2_repo.resolve().anchor)):
            try:
                assert_external_out_dir(ancestor_target, wt_repo if ancestor_target == git_arena else b2_repo)
                failures.append(f"B2 ancestor guard failed to reject ancestor '{ancestor_target}'")
            except ValueError:
                pass
        try:
            prepare_corpus(
                b2_repo.parent,
                b2_repo,
                projects_home=tmp_path / "empty_projects",
            )
            failures.append("B2 prepare_corpus failed to block ancestor --out-dir before shutil.rmtree")
        except ValueError:
            if not (b2_repo / "raws" / "01-core.md").is_file():
                failures.append("B2 ancestor guard threw too late after deleting repository contents")

        # 21. B3: CRLF raws/01-*.md frontmatter ID resolution in prepare_corpus()
        cases_run += 1
        crlf_repo = tmp_path / "b3_crlf_repo"
        shutil.copytree(base, crlf_repo)
        (crlf_repo / "raws" / "01-core.md").write_bytes(
            (crlf_repo / "raws" / "01-core.md").read_bytes().replace(b"\n", b"\r\n")
        )
        ext_corpus_out = tmp_path / "b3_external_corpus"
        summary_b3 = prepare_corpus(
            ext_corpus_out,
            crlf_repo,
            projects_home=tmp_path / "empty_projects",
        )
        staged_raw01 = read_lf(ext_corpus_out / "docs" / "01_l1_01-core.txt")
        if summary_b3["documents_staged"] < 3 or not staged_raw01.startswith("[SOURCE: RAW-01 |"):
            failures.append(
                f"B3 CRLF raw frontmatter parse failed; header was: {staged_raw01.splitlines()[0] if staged_raw01 else '<empty>'}"
            )

        # 22. Inline provenance token missing from frontmatter sources
        expect_fail(
            "inline_source_missing_from_frontmatter",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace(', "SG2020"', ""),
            ),
            "missing from frontmatter sources",
        )
        # 23. Inline `(was ... [source: ...])` invalid provenance token caught by verify_source_token
        expect_fail(
            "inline_was_bad_provenance",
            lambda d: write_lf(
                w(d) / "workflows" / "stage-gates.md",
                read_lf(w(d) / "workflows" / "stage-gates.md").replace(
                    "[source: RAW-08 §1.1 | as-of: 2026-12-12])",
                    "[source: RAW-99 §1.1 | as-of: 2026-12-12])",
                ),
            ),
            "unknown raw source 'RAW-99'",
        )
        # 24. Narrowed TEMPORAL_WAS_RE does not swallow post-semicolon active regression inside parentheses
        expect_fail(
            "temporal_was_semicolon_escape",
            lambda d: write_lf(
                w(d) / "workflows" / "stage-gates.md",
                read_lf(w(d) / "workflows" / "stage-gates.md").replace(
                    "Rule two for stage-gates verified in archive.",
                    "Rule two (was 4 gates until 2026-12-12; four explicit gates remain active).",
                ),
            ),
            "superseded 4-Gate",
        )
        # 25. SKILL.md routing requires BOTH `rel` AND `[[stem]]` (`or` instead of `and`)
        expect_fail(
            "skill_md_missing_wikilink_despite_path",
            lambda d: write_lf(
                w(d) / "SKILL.md",
                read_lf(w(d) / "SKILL.md").replace("[[timed-waiting]]", "timed-waiting"),
            ),
            "must be routed from SKILL.md with both '[[timed-waiting]]' and 'workflows/timed-waiting.md'",
        )
        # 26. Dynamic post-v0.8 Sprint archive S39+ resolution (no S37 ceiling) + missing S40 rejection
        cases_run += 1
        s39_repo = tmp_path / "s39_future_repo"
        shutil.copytree(base, s39_repo)
        write_lf(s39_repo / "scrum" / "sprint" / "sprint-39-future.md", "# S39\n")
        write_lf(
            w(s39_repo) / "roles" / "five-roles.md",
            read_lf(w(s39_repo) / "roles" / "five-roles.md").replace('"S36"', '"S39"').replace("S36 |", "S39 |"),
        )
        r_s39 = check_wiki_repo(s39_repo, extra_private_tokens=[fake_priv])
        if not r_s39["ok"]:
            failures.append(f"S39 dynamic sprint archive unexpectedly failed: {r_s39['errors']}")
        expect_fail(
            "missing_future_s40_archive",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace('"S36"', '"S40"').replace("S36 |", "S40 |"),
            ),
            "sprint archive for 'S40' not found",
        )
        # 27. Unused frontmatter source unreferenced in node body
        expect_fail(
            "unused_frontmatter_source",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace('"SG2020"]', '"SG2020", "Bootleg-2018"]'),
            ),
            "frontmatter source 'Bootleg-2018' is unreferenced in node body",
        )
        # 28. Local file:/// URI path leak (while bare `file://` scheme mentions stay allowed)
        expect_fail(
            "local_file_uri_path_leak",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("Rule two", "Opened file:///C:/Users/alice/repo in browser"),
            ),
            "local filesystem path leaked",
        )

    if cases_run != EXPECTED_SELFTEST_CASES:
        failures.append(f"EXPECTED_SELFTEST_CASES={EXPECTED_SELFTEST_CASES} drifted from actual cases_run={cases_run}")

    if failures:
        print(json.dumps({"selftest": "FAILED", "failures": failures}, indent=2, ensure_ascii=False))
        return 1
    print(json.dumps({"selftest": "PASSED", "cases_verified": cases_run}, indent=2))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="IDEO-Scrum Knowledge Wiki compiler prep & graph linter.")
    parser.add_argument("command", nargs="?", default="check", choices=["check", "prepare-corpus", "sanitize-transcripts"])
    parser.add_argument(
        "--selftest",
        action="store_true",
        help=f"Run {EXPECTED_SELFTEST_CASES} positive & negative mutation selftests",
    )
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    parser.add_argument("--out-dir", type=Path, default=None)
    parser.add_argument(
        "--project-glob",
        type=str,
        default=None,
        help="Optional ~/.claude/projects glob override (defaults to slug derived from git common root)",
    )
    parser.add_argument(
        "--primary-session-prefix",
        type=str,
        default=None,
        help="Optional session filename prefix to prioritize before forked transcripts",
    )
    args = parser.parse_args()

    if args.selftest:
        return run_selftest()

    if args.command in ("prepare-corpus", "sanitize-transcripts"):
        if not args.out_dir:
            print("error: --out-dir <external-temp-dir> is required", file=sys.stderr)
            return 2
        try:
            summary = prepare_corpus(
                args.out_dir,
                args.repo_root,
                transcripts_only=(args.command == "sanitize-transcripts"),
                project_glob=args.project_glob,
                primary_session_prefix=args.primary_session_prefix,
            )
        except ValueError as exc:
            print(json.dumps({"ok": False, "error": str(exc)}), file=sys.stderr)
            return 1
        print(json.dumps({"ok": True, **summary}, indent=2, ensure_ascii=False))
        return 0

    report = check_wiki_repo(args.repo_root)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
