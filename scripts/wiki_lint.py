#!/usr/bin/env python3
"""Knowledge Wiki corpus preparation, Agent Knowledge graph linter, and mutation selftest.

Usage:
    python -X utf8 -I scripts/wiki_lint.py check [--repo-root <dir>]
    python -X utf8 -I scripts/wiki_lint.py --selftest
    python -X utf8 -I scripts/wiki_lint.py prepare-corpus --out-dir <external-dir> [--include-transcripts]
    python -X utf8 -I scripts/wiki_lint.py sanitize-transcripts --out-dir <external-dir>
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

ALLOWED_DOMAINS = {"roles", "artifacts", "workflows", "architecture", "concepts", "guides"}
ROOT_FILES = {"SKILL", "_index"}
SLUG_RULE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
WIKILINK_RE = re.compile(r"\[\[([^\[\]]+)\]\]")
FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
CODE_SPAN_RE = re.compile(r"`[^`\n]*`")
STUB_RE = re.compile(r"^\s*MOVED TO \[\[[^\]]+\]\]\s*$")
PROVENANCE_TAIL_RE = re.compile(r"\[source:\s*([^\]|]+?)\s*\|\s*as-of:\s*(\d{4}-\d{2}-\d{2})\s*\]\.?\s*$")
TEMPORAL_WAS_RE = re.compile(r"\(was [^\n)]*?until \d{4}-\d{2}-\d{2}[^\n)]*\)", re.I)
REL_PATH_RE = re.compile(
    r"(?:`|\]\()((?:\.\./)*(?:_index\.md|(?:roles|artifacts|workflows|architecture|concepts|guides|"
    + "det" + "ails"
    + r")/[A-Za-z0-9._/-]+\.md))(?:`|#|\))"
)
ESCAPE_LINK_RE = re.compile(r"(?:`|\]\()(\.\./[^`\s)#]+)")
LEGAL_SUFFIXES = {"inc", "inc.", "llc", "ltd", "ltd.", "corp", "corp.", "co", "co."}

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


def write_lf(path: Path, content: str) -> None:
    path.write_bytes(content.replace("\r\n", "\n").encode("utf-8"))

CANONICAL_SOURCES = {
    "SG2020": "The Scrum Guide (November 2020)",
    "SGEP-2026.1": "Scrum Guide Expansion Pack (2026.1)",
    "MiniGuide-2010": "Design Process Mini-Guide",
    "Bootleg-2018": "Design Thinking Bootleg",
}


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
    try:
        res = subprocess.run(
            ["git", "-C", str(repo_root), "rev-parse", "--path-format=absolute", "--git-common-dir"],
            capture_output=True,
            text=True,
            encoding="utf-8",
        newline="\n",
            check=False,
        )
        if res.returncode == 0 and res.stdout.strip():
            gdir = Path(res.stdout.strip()).resolve()
            if gdir.name == ".git":
                return gdir.parent
    except Exception:
        pass
    return None


def assert_external_out_dir(out_dir: Path, repo_root: Path) -> None:
    resolved_out = out_dir.resolve()
    roots = [repo_root.resolve()]
    common = git_common_root(repo_root)
    if common and common.resolve() not in roots:
        roots.append(common.resolve())
    for r in roots:
        if resolved_out == r or resolved_out.is_relative_to(r):
            raise ValueError(f"--out-dir '{resolved_out}' must be outside repository root '{r}'")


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
            if tok[0] == fence_ch and len(tok) >= fence_len and re.match(rf"^ {{0,3}}{re.escape(fence_ch)}{{{fence_len},}}[ \t]*$", line):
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
        txt = raw_bytes.decode("utf-8").replace("\r\n", "\n")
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
        log_txt = log_p.read_text(encoding="utf-8", newline="\n")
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
    m_sp = re.match(r"^S(2[89]|3[0-7])$", tok)
    if m_sp:
        nn = m_sp.group(1)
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
    attrib_text = attrib_path.read_text(encoding="utf-8", newline="\n") if attrib_path.is_file() else ""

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
        files[rel] = b.decode("utf-8")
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
    win_path_re = re.compile(r"(?<![A-Za-z])[A-Za-z]:\\[A-Za-z0-9_.\-\\]+")
    msys_path_re = re.compile(r"/(?:c|s)/Users/[A-Za-z0-9_.\-/]+", re.I)
    secret_re = re.compile(r"(?:sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|Bearer\s+[A-Za-z0-9._-]{16,})")
    email_re = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")

    # Retired patterns (evaluated on active text after stripping `(was ... until YYYY-MM-DD ...)` history notes)
    retired_checks: list[tuple[str, re.Pattern[str]]] = [
        ("retired design-kernel", re.compile(re.escape(TOK_DESIGN_KERNEL), re.I)),
        ("retired designer command", re.compile(re.escape(TOK_CMD_DESIGNER), re.I)),
        ("retired Design Sprint workflow", re.compile(r"\b" + re.escape(TOK_DESIGN_SPRINT) + r"\b")),
        ("retired mark-done rule", re.compile(r"\b" + re.escape(TOK_MARK_DONE) + r"\b", re.I)),
        ("retired 4-column How table", re.compile(r"four-column work-item table\s+is\s+required|\|\s*Work item\s*\|\s*Done when\s*\|", re.I)),
        ("retired Sprint standing HMW table", re.compile(r"\|\s*HMW\s*\|\s*PBI\s*\||standing HMW table in SprintBacklog", re.I)),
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
        if win_path_re.search(text) or msys_path_re.search(text):
            errors.append(f"skills/wiki/{rel}: local filesystem path leaked")
        if secret_re.search(text) or email_re.search(text):
            errors.append(f"skills/wiki/{rel}: credential, token, or email leaked")
        if private_re and private_re.search(text):
            hit = private_re.search(text).group(0)
            errors.append(f"skills/wiki/{rel}: private username or sibling repository name leaked ('{hit}')")

        # Anti-regression check on active prose (excluding `(was ... until YYYY-MM-DD ...)` clauses)
        active_prose = TEMPORAL_WAS_RE.sub("", no_fence_text)
        for label, pat in retired_checks:
            for line in active_prose.splitlines():
                # Allow backward-compatibility mention of ignoring legacy scrum/documents/ in board/archive ignore note
                if label == "retired active scrum/documents path" and re.search(r"ignor(?:e|ing)\s+legacy", line, re.I):
                    continue
                if pat.search(line):
                    errors.append(f"skills/wiki/{rel}: {label} matched in '{line[:110]}'")
                    break

        if is_root:
            continue

        # Topic node frontmatter, aliases, indexing, and line-level provenance
        if stem not in index_targets or rel not in idx_no_fence:
            findings["not_indexed"].append(rel)
        if rel not in skill_text and f"[[{stem}]]" not in skill_text:
            errors.append(f"skills/wiki/{rel}: topic node not routed from SKILL.md")

        fm, body = parse_frontmatter(text)
        if not fm:
            errors.append(f"skills/wiki/{rel}: invalid or missing YAML frontmatter")
            continue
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

        # Line-level provenance check across topical ## sections (excluding ## Related nodes)
        cur_h2 = ""
        fact_count = 0
        for line_no, line in strip_fences(body):
            h2_m = re.match(r"^##\s+(.+?)\s*$", line)
            if h2_m:
                cur_h2 = h2_m.group(1).strip().lower()
                continue
            if not cur_h2 or cur_h2 in {"related nodes", "see also"}:
                continue
            if re.match(r"^(?:[-*]|\d+\.)\s+", line):
                pm = PROVENANCE_TAIL_RE.search(line)
                if not pm:
                    errors.append(
                        f"skills/wiki/{rel}:{line_no}: fact bullet under '## {cur_h2}' lacks trailing '[source: <ID> | as-of: YYYY-MM-DD]'"
                    )
                else:
                    fact_count += 1
                    for raw_tok in pm.group(1).split(","):
                        err = verify_source_token(raw_tok, raw_registry, repo_root, attrib_text)
                        if err:
                            errors.append(f"skills/wiki/{rel}:{line_no}: inline provenance '{raw_tok.strip()}': {err}")
                        inline_norm = re.sub(r"\s*§\s*", "#", raw_tok.strip())
                        if inline_norm and inline_norm not in fm_source_norms:
                            errors.append(
                                f"skills/wiki/{rel}:{line_no}: inline provenance '{raw_tok.strip()}' missing from frontmatter sources"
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
        pkg = json.loads(pkg_p.read_text(encoding="utf-8", newline="\n"))
        for entry in pkg.get("files", []):
            if "raws" in str(entry).lower():
                errors.append(f"package.json: files entry '{entry}' must never pack raws/")

    # 6. Active repo files zero stale skills/wiki/details/ reference check
    stale_details_tok = "skills/" + TOK_WIKI + "/" + "details/"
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
    win_path_re = re.compile(r"[A-Za-z]:\\[^\s\"'<>`|)\]]+")
    msys_path_re = re.compile(r"/(?:c|s)/(?:Users|IDEO-Scrum)[^\s\"'<>`|)\]]*", re.I)
    secret_re = re.compile(r"(?:sk-[A-Za-z0-9_-]{16,}|Bearer\s+[A-Za-z0-9._-]{16,}|ghp_[A-Za-z0-9]{20,})")
    email_re = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")

    out = sys_tag_re.sub("", text)
    out = secret_re.sub("<REDACTED_SECRET>", out)
    out = win_path_re.sub("<LOCAL_PATH>", out)
    out = msys_path_re.sub("<LOCAL_PATH>", out)
    out = email_re.sub("<EMAIL>", out)
    for tok in private_tokens:
        if len(tok) >= 4:
            out = re.sub(rf"\b{re.escape(tok)}\b", "<PRIVATE_TOKEN>", out, flags=re.I)
    return out.strip()


def prepare_corpus(out_dir: Path, repo_root: Path, transcripts_only: bool = False) -> dict:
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
        # 1. L1 immutable raws/01..NN
        for p in sorted((repo_root / "raws").glob("[0-9][0-9]-*.md")):
            txt = sanitize_text(p.read_text(encoding="utf-8", newline="\n"), private_tokens)
            fm, _ = parse_frontmatter(txt)
            rid = (fm or {}).get("id", p.stem[:6]).strip("\"'")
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
                l0_parts.append(f"==== FILE: {rel} ====\n{sanitize_text(fp.read_text(encoding='utf-8'), private_tokens)}")
        hdr_l0 = (
            "[SOURCE: L0-CORE | tier: L0-READONLY-BOUNDARY | as-of: 2026-12-12 | "
            "note: Wiki must align with L0 without contradicting it or copying CC BY-NC-SA d.school text]"
        )
        staged_docs.append(("02_l0_core_contracts.txt", hdr_l0 + "\n\n" + "\n\n".join(l0_parts) + "\n"))

        # 3. L2 post-v0.8 Sprint archives (S28..S37), ProductBacklog §§1-2, and ExpertNotes
        s_arch_parts: list[str] = []
        for nn in range(28, 38):
            for sp in sorted((repo_root / "scrum" / "sprint").glob(f"sprint-{nn}-*.md")):
                s_arch_parts.append(
                    f"[SOURCE: S{nn} | file: scrum/sprint/{sp.name} | tier: L2-SPRINT-ARCHIVE | as-of: 2026-12-12]\n"
                    + sanitize_text(sp.read_text(encoding="utf-8", newline="\n"), private_tokens)
                )
        if s_arch_parts:
            staged_docs.append(("03_l2_sprints_28_to_37.txt", "\n\n---\n\n".join(s_arch_parts) + "\n"))

        pb_p = repo_root / "scrum" / "ProductBacklog.md"
        en_p = repo_root / "docs" / "ExpertNotes.md"
        ctx_parts: list[str] = []
        if pb_p.is_file():
            pb_lines = pb_p.read_text(encoding="utf-8", newline="\n").splitlines()[:135]
            ctx_parts.append("==== scrum/ProductBacklog.md (sections 1-3.1) ====\n" + sanitize_text("\n".join(pb_lines), private_tokens))
        if en_p.is_file():
            ctx_parts.append(
                "==== docs/ExpertNotes.md (early voice-of-customer; note pre-v0.8 Design Sprint terms inside were later retired in S28/RAW-01..07) ====\n"
                + sanitize_text(en_p.read_text(encoding="utf-8", newline="\n"), private_tokens)
            )
        if ctx_parts:
            staged_docs.append((
                "04_l2_product_context_and_expert_notes.txt",
                "[SOURCE: L2-CONTEXT | tier: L2-HISTORY | as-of: 2026-12-12]\n\n" + "\n\n".join(ctx_parts) + "\n",
            ))

    # 4. Post-v0.8 (Sprint 28-37) Master & Developer JSONL transcripts with fork-prefix deduplication
    projects_home = Path.home() / ".claude" / "projects"
    seen_turn_hashes: set[str] = set()
    transcript_count = 0
    if projects_home.is_dir():
        candidates: list[tuple[str, Path]] = []
        for pdir in sorted(projects_home.glob("S--IDEO-Scrum*")):
            if not pdir.is_dir() or "sprint-38-" in pdir.name.lower():
                continue
            for jf in sorted(pdir.glob("*.jsonl")):
                mtime = datetime.datetime.fromtimestamp(jf.stat().st_mtime)
                if mtime >= datetime.datetime(2026, 11, 23, 12, 0):
                    candidates.append((f"{pdir.name}/{jf.stem[:8]}", jf))

        # Process main canonical Master f646fa49 BEFORE its side-chat forks so shared prefix lives in f646fa49
        candidates.sort(key=lambda item: (0 if "f646fa49" in item[1].name else 1, item[0]))

        for label, jf in candidates:
            turns: list[str] = []
            first_ts = last_ts = title = ""
            u_cnt = a_cnt = 0
            title_f = jf.parent / jf.stem / "custom-title.json"
            if title_f.is_file():
                try:
                    title = json.loads(title_f.read_text(encoding="utf-8", newline="\n")).get("customTitle", "")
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
            as_of = (last_ts[:10] if re.match(r"^\d{4}-\d{2}-\d{2}", last_ts) else "2026-12-12")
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
        write_lf((docs_dir / fname), body)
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
            write_lf((b_dir / pname), ptext)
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
    (out_dir / "manifest.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8", newline="\n")
    return summary


def build_synthetic_fixture(base: Path) -> Path:
    """Create a valid minimal 15-node Knowledge Wiki repo fixture for mutation selftests."""
    (base / "raws").mkdir(parents=True)
    (base / "scrum" / "sprint").mkdir(parents=True)
    (base / "plugins" / "ideo-scrum" / "commands").mkdir(parents=True)
    wiki = base / "plugins" / "ideo-scrum-wiki" / "skills" / "wiki"
    for d in ("roles", "artifacts", "workflows", "architecture"):
        (wiki / d).mkdir(parents=True)

    (base / "package.json").write_text(
        json.dumps({"name": "demo", "files": ["plugins/ideo-scrum/skills/", "plugins/ideo-scrum-wiki/skills/"]}),
        encoding="utf-8",
        newline="\n",
    )
    (base / "ATTRIBUTION.md").write_text(
        "\n".join(CANONICAL_SOURCES.values()) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    write_lf((base / "scrum" / "sprint" / "sprint-36-demo.md"), "# S36\n")
    write_lf((base / "plugins" / "ideo-scrum" / "commands" / "master.md"), "# Master\nPure canonical L0.\n")
    write_lf((base / "raws" / "_schema.md"), "# Schema\n")
    (base / "raws" / "_log.md").write_text(
        "## [2026-12-12T15:50:00+08:00[Asia/Shanghai]] compile | Baseline fixture compile\n",
        encoding="utf-8",
        newline="\n",
    )
    (base / "raws" / "01-core.md").write_text(
        "---\nid: RAW-01\nstatus: immutable-raw\n---\n\n# Raw 01\n\n## 1. Core\n\n### 1.1 Rule\nText.\n",
        encoding="utf-8",
        newline="\n",
    )
    (base / "raws" / "08-delta.md").write_text(
        "---\nid: RAW-08\nstatus: immutable-raw\n---\n\n# Raw 08\n\n## 1. Gates\n\n### 1.1 Five Gates\nText.\n",
        encoding="utf-8",
        newline="\n",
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
        write_lf((wiki / dom / f"{slug}.md"), body)

    write_lf((wiki / "_index.md"), "\n".join(idx_lines) + "\n")
    # Ensure SKILL.md > 8192 cp
    sk_body = "\n".join(sk_lines) + "\n\n" + ("Additional operational overview prose for DSH multi-chunk positive control. " * 45) + "\n"
    write_lf((wiki / "SKILL.md"), sk_body)
    return base


def run_selftest() -> int:
    failures: list[str] = []
    fake_priv = "Priv" + "SiblingVault"

    with tempfile.TemporaryDirectory(prefix="wiki-lint-selftest-") as tmp:
        base = build_synthetic_fixture(Path(tmp) / "clean")
        res = check_wiki_repo(base, extra_private_tokens=[fake_priv])
        if not res["ok"]:
            failures.append(f"clean baseline fixture failed: {res['errors']}")

        def expect_fail(case_name: str, mutator, needle: str) -> None:
            case_dir = Path(tmp) / re.sub(r"[^a-z0-9]+", "_", case_name.lower())
            shutil.copytree(base, case_dir)
            mutator(case_dir)
            r = check_wiki_repo(case_dir, extra_private_tokens=[fake_priv])
            if r["ok"]:
                failures.append(f"mutation '{case_name}' unexpectedly PASSED (expected '{needle}')")
            elif not any(needle in e for e in r["errors"]):
                failures.append(f"mutation '{case_name}' failed with wrong errors {r['errors']} (expected '{needle}')")

        w = lambda d: d / "plugins" / "ideo-scrum-wiki" / "skills" / "wiki"

        # 1. Oversized > 6,144 B sub-node
        expect_fail(
            "oversized_node",
            lambda d: (w(d) / "roles" / "five-roles.md").write_text(
                (w(d) / "roles" / "five-roles.md").read_text(encoding="utf-8", newline="\n") + ("x" * 6200),
                encoding="utf-8",
        newline="\n",
            ),
            "oversized",
        )
        # 2. Dangling [[wikilink]]
        expect_fail(
            "dangling_wikilink",
            lambda d: (w(d) / "roles" / "five-roles.md").write_text(
                (w(d) / "roles" / "five-roles.md").read_text(encoding="utf-8", newline="\n").replace("[[departures]]", "[[ghost-node]]"),
                encoding="utf-8",
        newline="\n",
            ),
            "dangling_links",
        )
        # 3. Path-form [[roles/five-roles]] wikilink instead of bare slug
        expect_fail(
            "path_wikilink",
            lambda d: (w(d) / "roles" / "context-protection.md").write_text(
                (w(d) / "roles" / "context-protection.md").read_text(encoding="utf-8", newline="\n").replace("[[departures]]", "[[architecture/departures]]"),
                encoding="utf-8",
        newline="\n",
            ),
            "path_links",
        )
        # 4. Leftover MOVED TO stub
        expect_fail(
            "leftover_moved_stub",
            lambda d:write_lf( (w(d) / "roles" / "old-roles.md"), "MOVED TO [[five-roles]]\n"),
            "stubs",
        )
        # 5. Orphan node missing from _index.md
        expect_fail(
            "orphan_unindexed_node",
            lambda d: (w(d) / "_index.md").write_text(
                "\n".join(ln for ln in (w(d) / "_index.md").read_text(encoding="utf-8", newline="\n").splitlines() if "timed-waiting" not in ln) + "\n",
                encoding="utf-8",
        newline="\n",
            ),
            "not_indexed",
        )
        # 6. Shared duplicate alias across two nodes
        expect_fail(
            "shared_alias",
            lambda d: (w(d) / "roles" / "context-protection.md").write_text(
                (w(d) / "roles" / "context-protection.md").read_text(encoding="utf-8", newline="\n").replace("context-protection-rule", "five-roles-rule"),
                encoding="utf-8",
        newline="\n",
            ),
            "shared_aliases",
        )
        # 7. Frontmatter name mismatch
        expect_fail(
            "name_mismatch",
            lambda d: (w(d) / "roles" / "five-roles.md").write_text(
                (w(d) / "roles" / "five-roles.md").read_text(encoding="utf-8", newline="\n").replace("name: five-roles", "name: wrong-slug"),
                encoding="utf-8",
        newline="\n",
            ),
            "name_mismatch",
        )
        # 8. Fake / non-existent RAW-99 provenance
        expect_fail(
            "fake_raw99_provenance",
            lambda d: (w(d) / "roles" / "five-roles.md").write_text(
                (w(d) / "roles" / "five-roles.md").read_text(encoding="utf-8", newline="\n").replace("RAW-01 §1.1", "RAW-99 §1.1"),
                encoding="utf-8",
        newline="\n",
            ),
            "unknown raw source 'RAW-99'",
        )
        # 9. Non-existent section RAW-01 §9.9
        expect_fail(
            "missing_raw_section",
            lambda d: (w(d) / "roles" / "five-roles.md").write_text(
                (w(d) / "roles" / "five-roles.md").read_text(encoding="utf-8", newline="\n").replace("RAW-01 §1.1", "RAW-01 §9.9"),
                encoding="utf-8",
        newline="\n",
            ),
            "unknown section '9.9' in RAW-01",
        )
        # 10. Missing line-level provenance on a topical fact bullet
        expect_fail(
            "untagged_fact_bullet",
            lambda d: (w(d) / "roles" / "five-roles.md").write_text(
                (w(d) / "roles" / "five-roles.md").read_text(encoding="utf-8", newline="\n").replace("## Related nodes", "- Uncited claim.\n\n## Related nodes"),
                encoding="utf-8",
        newline="\n",
            ),
            "lacks trailing '[source:",
        )
        # 11. Superseded 4-Gate / no-gate-before-Test active regression when RAW-08 is present
        expect_fail(
            "superseded_4gate_regression",
            lambda d: (w(d) / "workflows" / "stage-gates.md").write_text(
                (w(d) / "workflows" / "stage-gates.md").read_text(encoding="utf-8", newline="\n").replace(
                    "## Related nodes",
                    "- Sprint logs carry four explicit gates with no gate between 4. Increment and 5. Test. [source: RAW-01 §1.1 | as-of: 2026-12-12]\n\n## Related nodes",
                ),
                encoding="utf-8",
        newline="\n",
            ),
            "superseded 4-Gate",
        )
        # 12. Superseded blanket Workflow ban regression
        expect_fail(
            "superseded_workflow_ban",
            lambda d: (w(d) / "roles" / "context-protection.md").write_text(
                (w(d) / "roles" / "context-protection.md").read_text(encoding="utf-8", newline="\n").replace(
                    "## Related nodes",
                    "- Always forbid unrequested multi-agent Workflow runs on briefs. [source: RAW-01 §1.1 | as-of: 2026-12-12]\n\n## Related nodes",
                ),
                encoding="utf-8",
        newline="\n",
            ),
            "superseded blanket Workflow ban",
        )
        # 13. Retired pre-v0.8 Design Sprint / | HMW | PBI | regression
        expect_fail(
            "retired_hmw_pbi_table",
            lambda d: (w(d) / "workflows" / "sprint-execution.md").write_text(
                (w(d) / "workflows" / "sprint-execution.md").read_text(encoding="utf-8", newline="\n").replace(
                    "Rule two",
                    "Fill | HMW | PBI | in Sprint 2.1",
                ),
                encoding="utf-8",
        newline="\n",
            ),
            "retired Sprint standing HMW table",
        )
        # 14. Cross-plugin ../ escape
        expect_fail(
            "cross_plugin_escape",
            lambda d: (w(d) / "roles" / "five-roles.md").write_text(
                (w(d) / "roles" / "five-roles.md").read_text(encoding="utf-8", newline="\n") + "\nSee `../../ideo-scrum/SKILL.md`.\n",
                encoding="utf-8",
        newline="\n",
            ),
            "escape forbidden",
        )
        # 15. Local path or private sibling repo name leak
        expect_fail(
            "private_sibling_or_path_leak",
            lambda d: (w(d) / "roles" / "five-roles.md").write_text(
                (w(d) / "roles" / "five-roles.md").read_text(encoding="utf-8", newline="\n").replace("Rule two", f"Learned in {fake_priv} at C:\\Users\\alice\\repo"),
                encoding="utf-8",
        newline="\n",
            ),
            "leaked",
        )
        # 16. L0 reverse reference into wiki
        expect_fail(
            "l0_reverse_reference",
            lambda d: (d / "plugins" / "ideo-scrum" / "commands" / "master.md").write_text(
                "Load ideo-scrum-" + TOK_WIKI + " next.\n",
                encoding="utf-8",
        newline="\n",
            ),
            "L0 reverse reference",
        )
        # 17. Legacy details/ directory leftover
        expect_fail(
            "legacy_details_dir",
            lambda d: (w(d) / TOK_DETAILS).mkdir(),
            f"skills/wiki/{TOK_DETAILS}/",
        )

        # 18. CRLF line endings forbidden
        expect_fail(
            "crlf_line_endings",
            lambda d: (w(d) / "roles" / "five-roles.md").write_bytes(
                (w(d) / "roles" / "five-roles.md").read_bytes().replace(b"\n", b"\r\n")
            ),
            "CRLF",
        )
        # 19. Dual-root --out-dir guard rejects paths inside repo_root
        try:
            assert_external_out_dir(base / "tmp-inside", base)
            failures.append("dual-root guard failed to reject internal --out-dir")
        except ValueError:
            pass

        # 20. Inline provenance token missing from frontmatter sources
        expect_fail(
            "inline_source_missing_from_frontmatter",
            lambda d: (w(d) / "roles" / "five-roles.md").write_text(
                (w(d) / "roles" / "five-roles.md").read_text(encoding="utf-8", newline="\n").replace(', "SG2020"', ""),
                encoding="utf-8",
                newline="\n",
            ),
            "missing from frontmatter sources",
        )

    if failures:
        print(json.dumps({"selftest": "FAILED", "failures": failures}, indent=2, ensure_ascii=False))
        return 1
    print(json.dumps({"selftest": "PASSED", "cases_verified": 21}, indent=2))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="IDEO-Scrum Knowledge Wiki compiler prep & graph linter.")
    parser.add_argument("command", nargs="?", default="check", choices=["check", "prepare-corpus", "sanitize-transcripts"])
    parser.add_argument("--selftest", action="store_true", help="Run 19 positive & negative mutation selftests")
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    parser.add_argument("--out-dir", type=Path, default=None)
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
