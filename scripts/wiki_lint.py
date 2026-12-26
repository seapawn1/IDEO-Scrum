#!/usr/bin/env python3
"""Knowledge Wiki corpus preparation, Agent Knowledge graph linter, and mutation selftest.

Usage:
    python -X utf8 -I scripts/wiki_lint.py check [--repo-root <dir>]
    python -X utf8 -I scripts/wiki_lint.py --selftest
    python -X utf8 -I scripts/wiki_lint.py prepare-corpus --out-dir <new-or-empty-external-dir> [--project-glob <pat>] [--primary-session-prefix <id>]
    python -X utf8 -I scripts/wiki_lint.py sanitize-transcripts --out-dir <new-or-empty-external-dir> [--project-glob <pat>] [--primary-session-prefix <id>]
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
DSH_CHUNK_BUDGET_CP = 7200
DSH_PRUNER_CP = 8192
BATCH_CHARS = 120_000
TURN_CHUNK_CHARS = 3200
SPRINT_28_CUTOFF_UTC = datetime.datetime(2026, 11, 23, 12, 0, 0, tzinfo=datetime.timezone.utc)
EXPECTED_SELFTEST_CASES = 149

ALLOWED_DOMAINS = {"roles", "artifacts", "workflows", "architecture", "concepts", "guides"}
DOMAIN_SECTION_KEYWORDS = {
    "roles": "role",
    "artifacts": "artifact",
    "workflows": "workflow",
    "architecture": "architecture",
    "concepts": "concept",
    "guides": "guide",
}
ROOT_FILES = {"SKILL", "_index"}
SLUG_RULE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
WIKILINK_RE = re.compile(r"\[\[([^\[\]]+)\]\]")
FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
CODE_SPAN_RE = re.compile(r"`[^`\n]*`")
STUB_RE = re.compile(r"^\s*MOVED TO \[\[[^\]]+\]\]\s*$")
LEGACY_PROVENANCE_RE = re.compile(
    r"\[source:\s*[^\]|]+?\s*\|\s*as-of:\s*(?:\d{4}-\d{2}-\d{2}|YYYY-MM-DD)\s*\]",
    re.I,
)
LEGACY_SOURCE_TAG_RE = re.compile(r"\[source:\s*[^\]\n]+\]", re.I)
LEGACY_SOURCE_PREFIX_RE = re.compile(r"\[source:", re.I)
PROVENANCE_TAIL_RE = re.compile(r"(?<!\[)\[([^\[\]\n]+)\]\s*$")
COMPACT_INLINE_PROVENANCE_RE = re.compile(r"(?<!\[)\[([^\[\]\n]+)\](?!\]|\()")
BULLET_ITEM_RE = re.compile(r"^[ \t]*(?:[-*+]|\d+\.)\s+")
PAREN_SPAN_RE = re.compile(r"\((?:[^()\n]|\([^()\n]*\))*\)")
TEMPORAL_WAS_CLAUSE_RE = re.compile(
    r"(?:(?<=\()|(?<=[;,]\s))was\b[^;\n]*?until \d{4}-\d{2}-\d{2}"
    r"(?:,?\s*(?<!\[)\[(?!\[)[^\]\n]+\])?",
    re.I,
)

# Split retired tokens so this script never self-matches repo-wide stale-token greps.
TOK_DETAILS = "det" + "ails"
TOK_DOCS_OLD = "scrum/" + "docu" + "ments"
TOK_SPRINT_DIR = "scrum/" + "sprint"
TOK_SPRINT_ARCHIVE = TOK_SPRINT_DIR + "/"
TOK_SPRINT_README = "spr" + "int/README.md"
TOK_DESIGN_KERNEL = "design-" + "kernel"
TOK_DESIGN_SPRINT = "Design " + "Sprint"
TOK_CMD_DESIGNER = "commands/" + "designer"
TOK_MARK_DONE = "mark-" + "done"
TOK_RELAY_LIMITS = "relay-" + "limits"
TOK_MEM = "mem" + "ory"
TOK_WIKI = "wi" + "ki"
TOK_RULES_LAYER = "rules-" + "layer"
TOK_LEGACY_2COL_HOW = "| Sli" + "ce | Actionable Plan |"
TOK_RETIRED_ROLES_SO = "roles/" + "second-opinion.md"

REL_PATH_RE = re.compile(
    r"(?:`|\]\()((?:\.\./)*(?:_index\.md|(?:roles|artifacts|workflows|architecture|concepts|guides|"
    + TOK_DETAILS
    + r")/[A-Za-z0-9._/-]+\.md))(?:`|#|\))"
)
ESCAPE_LINK_RE = re.compile(r"(?:`|\]\()(\.\./[^`\s)#]+)")
LEGAL_SUFFIXES = {"inc", "inc.", "llc", "ltd", "ltd.", "corp", "corp.", "co", "co."}

# Shared privacy, local filesystem path, and credential patterns (used identically by check_wiki_repo & sanitize_text)
FILE_URI_PATH_RE = re.compile(
    r"\bfile://(?:[A-Za-z0-9_.\-]+)?/(?!\.\.\./)(?:[A-Za-z]:[/\\][^\s\"'<>`|)\]]+|[A-Za-z0-9_.\-\u0080-\uffff]+/[^\s\"'<>`|)\]]+)",
    re.I,
)
UNC_PATH_RE = re.compile(r"\\\\[A-Za-z0-9_.\-\u0080-\uffff]+\\[^\s\"'<>`|)\]]+")
WIN_BACKSLASH_PATH_RE = re.compile(r"(?<![A-Za-z0-9])[A-Za-z]:\\[^\s\"'<>`|)\]]+")
WIN_SLASH_PATH_RE = re.compile(r"(?<![A-Za-z0-9_.\-:/])[A-Za-z]:/(?!/)(?=[^\s\"'<>`|)\]])[^\s\"'<>`|)\]]+")
MSYS_DRIVE_PATH_RE = re.compile(
    r"(?<![A-Za-z0-9_.\-:/])/(?:mnt/)?[A-Za-z]/[A-Za-z0-9_.\-\u0080-\uffff][^\s\"'<>`|)\]]*"
)
POSIX_USER_PATH_RE = re.compile(
    r"(?<![A-Za-z0-9_.\-:/])(?:/(?:Users|home)/[^\s\"'<>`|)\]]+|~/[^\s\"'<>`|)\]]+)"
)
LOCAL_PATH_PATTERNS: tuple[re.Pattern[str], ...] = (
    FILE_URI_PATH_RE,
    UNC_PATH_RE,
    WIN_BACKSLASH_PATH_RE,
    WIN_SLASH_PATH_RE,
    MSYS_DRIVE_PATH_RE,
    POSIX_USER_PATH_RE,
)
SECRET_RE = re.compile(
    r"(?:github_pat_[A-Za-z0-9_]{16,}|gh[pousr]_[A-Za-z0-9]{16,}|sk-(?:ant-)?[A-Za-z0-9_-]{16,}|"
    r"xox[baprs]-[A-Za-z0-9-]{16,}|AKIA[0-9A-Z]{16}|Bearer\s+[A-Za-z0-9._\-+/=]{16,})"
)
EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
HOST_XML_TAG_RE = re.compile(
    r"<(/?)(system-reminder|local-command-[A-Za-z0-9_-]*|command-message|command-name|command-args)\b[^>]*>",
    re.I,
)
ISO_DATE_RE = re.compile(r"(?<![0-9])(20\d{2}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[01]))(?![0-9])")
DOUBLE_QUOTED_ITEM_RE = re.compile(r'^"(?:\\.|[^"\\])+"$')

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


CLAUSE_SPLIT_RE = re.compile(
    r"[;!?。；]+|(?<!\be\.g)(?<!\bi\.e)(?<!\bvs)(?<!\bincl)(?<!\betc)(?<!\bcf)"
    r"\.(?!\s*(?:Why|What|How|Increment|Test|Empathize|Define|Ideate|Prototype)\b)(?=\s+|$)",
    re.I,
)
BOARD_TOKEN_RE = re.compile(r"\b(?:(?:[<\w./-]+/)?ScrumBoard(?:\.html)?|scrum-board)\b", re.I)
BOARD_HARD_FORCE_RE = re.compile(
    r"\b(?:always[-\s]+gitignored|must\s+(?:stay|remain|be)\s+(?:always\s+)?gitignored)\b",
    re.I,
)
BOARD_ALT_POLICY_RE = re.compile(
    r"\b(?:gitignored?\s+or\s+(?:track(?:ed|ing)?|commit(?:ted|ting)?|version(?:ed|ing)?)|"
    r"(?:track(?:ed|ing)?|commit(?:ted|ting)?|version(?:ed|ing)?)\s+or\s+gitignored?|"
    r"whether\b.*\bgitignored?|\bgitignored?\b.*\bwhether\b|"
    r"optional(?:ly)?\b.*\bgitignored?|\bgitignored?\b.*\boptional(?:ly)?\b|"
    r"may\s+(?:be\s+)?gitignored?\b|\bneutral\s+on\s+git\s+tracking\b)",
    re.I,
)
BOARD_HARDCODED_GITIGNORED_RE = re.compile(
    r"\b(?:always[-\s]+)?gitignored\s+(?:(?:root|derived|stateless|standing|single-track|local)\s+)*"
    r"(?:(?:[<\w./-]+/)?ScrumBoard(?:\.html)?|scrum-board)\b|"
    r"(?:(?:[<\w./-]+/)?ScrumBoard(?:\.html)?|scrum-board)\b.*?"
    r"\b(?:(?:must\s+)?(?:stay|stays|remain|remains|is|are|be|kept|left)\s+(?:always\s+)?gitignored|always\s+gitignored)\b|"
    r"\b(?:keep|keeping|leave|leaving|make|making|ensure|ensuring|hold|holding|mark|marking|treat|treating)\b"
    r".*?(?:(?:[<\w./-]+/)?ScrumBoard(?:\.html)?|scrum-board)\b.*?\bgitignored\b|"
    r"\b(?:(?:must\s+)?(?:stay|stays|remain|remains)\s+(?:always\s+)?gitignored|always[-\s]+gitignored)\b"
    r".*?(?:(?:[<\w./-]+/)?ScrumBoard(?:\.html)?|scrum-board)\b",
    re.I,
)
PBI145_AFFIRMATIVE_RE = re.compile(
    r"\b(?:offload(?:s|ed|ing)?|put(?:s|ting)?|store(?:s|d)?|storing|move(?:s|d)?|moving|split(?:s|ting)?|externaliz(?:e|es|ed|ing))\b"
    r".*?\b(?:raw\s+pools?|brainstorm\s+pools?|divergent\s+pools?|scan\s+cards?|(?:full\s+)?proposals?)\b.*?\bsketches/|"
    r"\b(?:raw\s+pools?|brainstorm\s+pools?|divergent\s+pools?|scan\s+cards?|(?:full\s+)?proposals?)\b"
    r".*?\b(?:must\b|should\b|shall\b|need(?:s)?\s+to\b|have\s+to\b|belong(?:s)?\s+in\b|go(?:es)?\s+(?:in|into|to)\b|"
    r"(?:is|are)\s+(?:stored|placed|kept|put|offloaded|moved|split|externalized)\b).*?\bsketches/|"
    r"\bmust\b.*?\bsketches/|"
    r"\bIdeoBacklog(?:\.md)?\s+concise(?:-only)?\s+summar(?:y|ies)\b|"
    r"\bconcise(?:-only)?\s+IdeoBacklog(?:\.md)?\s+summar(?:y|ies)\b|"
    r"\bconcise-only\s+IdeoBacklog(?:\.md)?\b|"
    r"\bconcise(?:-only)?\s+IdeoBacklog(?:\.md)?\s*(?:\+|plus|and|with)\s*(?:subfolders?|sketches/)|"
    r"\b(?:keep|keeping|limit|limiting|restrict|restricting)\s+IdeoBacklog(?:\.md)?\s+to\s+(?:a\s+)?concise\s+summar(?:y|ies)(?:\s+only)?\b|"
    r"\bIdeoBacklog(?:\.md)?\s+(?:holds|keeps|contains|has)\s+only\s+(?:a\s+)?concise\s+summar(?:y|ies)\b",
    re.I,
)
PBI145_NEGATION_PREFIX_RE = re.compile(
    r"\b(?:do\s+not|don't|never|no\s+longer|not|without|instead\s+of|rather\s+than|avoid(?:ing)?)\b[^,]*$",
    re.I,
)
PBI148_SLICE_PLAN_CORE_RE = re.compile(
    r"(?<![A-Za-z0-9_])(?:Slice|切片)[ \t]*\|[ \t]*(?:Actionable[ \t]+Plan|行动计划|可执行计划)(?![A-Za-z0-9_])",
    re.I,
)
PBI148_3COL_DONE_PREFIX_RE = re.compile(
    r"(?:\|[ \t]*|(?<![A-Za-z0-9_]))(?:Done|完成)(?:/(?:Done|完成))?[ \t]*\|[ \t]*(?:(?:Slice|切片)/)?$",
    re.I,
)
_PBI148_HOW_STAGE_PAT = (
    r"(?:"
    r"(?-i:\bHow\b)(?!\s+(?:[Mm]ight\s+[Ww]e|to\b|it\b|we\b|you\b|they\b|a\b|an\b|the\b|this\b|that\b|these\b|those\b|each\b|every\b|many\b|much\b|often\b|far\b|long\b|well\b))"
    r"|"
    r"\bSlice\b"
    r")"
)
_PBI148_2COL_TOK_PAT = (
    r"\b(?:2-col(?:umn)?|two-col(?:umn)?)\b"
    r"(?!\s+(?:Risk|Commitment|Guardrail|DoD|HMW)\b)"
)
PBI148_2COL_PHRASE_RE = re.compile(
    _PBI148_2COL_TOK_PAT + r".*?" + _PBI148_HOW_STAGE_PAT + r"|"
    + _PBI148_HOW_STAGE_PAT + r".*?" + _PBI148_2COL_TOK_PAT + r"|"
    + r"\bprefix(?:ing|ed|es)?\s+(?:col(?:umn)?\s*1|completed\s+slices?|\bSlice\b)\s+with\s+✓",
    re.I,
)
PBI148_AFFIRMATIVE_PIVOT_RE = re.compile(
    r"(?:,\s*|\s+\b(?:and|but|while|whereas|yet|then)\b\s+)"
    r"(?=(?:instead\s+|now\s+|always\s+|still\s+|we\s+|developers?\s+|roles?\s+|(?-i:How)\s+|Slice\s+|in\s+(?-i:How),?\s+)?"
    r"(?:use|using|uses|write|writing|writes|draft|drafting|drafts|keep|keeping|keeps|"
    r"adopt|adopting|adopts|switch|switching|switches|prefer|preferring|prefers|"
    r"apply|applying|applies|plan|planning|plans|build|building|builds|"
    r"require|requiring|requires|mandate|mandating|mandates|stay|staying|stays|"
    r"remain|remaining|remains|format|formatting|formats|allow|allowing|allows|"
    r"accept|accepting|accepts)\b)",
    re.I,
)
PBI148_IMMEDIATE_LEGACY_MOD_RE = re.compile(
    r"\b(?:retired|legacy|superseded|obsolete|unmigrated)\s+(?:(?:the|a|an)\s+)?$",
    re.I,
)
PBI148_NEGATION_PREFIX_RE = re.compile(
    r"\b(?:do\s+not|does\s+not|did\s+not|don't|doesn't|didn't|cannot|can't|must\s+not|mustn't|"
    r"should\s+not|shouldn't|is\s+not|isn't|are\s+not|aren't|never|no\s+longer|not|without|"
    r"instead\s+of|rather\s+than|avoid(?:s|ed|ing)?|reject(?:s|ed|ing)?|forbid(?:s|den|ding)?|"
    r"prohibit(?:s|ed|ing)?|ban(?:s|ned|ning)?|bar(?:s|red|ring)?|retir(?:e|es|ed|ing)|"
    r"supersed(?:e|es|ed|ing)|halt(?:s|ed|ing)?\s+on)\b[^,]*$",
    re.I,
)
PBI148_INTERNAL_NEG_RE = re.compile(
    r"\b(?:do\s+not|does\s+not|did\s+not|don't|doesn't|didn't|cannot|can't|must\s+not|mustn't|"
    r"should\s+not|shouldn't|is\s+not|isn't|are\s+not|aren't|never|no\s+longer|not|without|"
    r"instead\s+of|rather\s+than|avoid(?:s|ed|ing)?|reject(?:s|ed|ing)?|forbid(?:s|den|ding)?|"
    r"prohibit(?:s|ed|ing)?|ban(?:s|ned|ning)?|bar(?:s|red|ring)?|retir(?:e|es|ed|ing)|"
    r"supersed(?:e|es|ed|ing)|obsolete|unmigrated|legacy|halt(?:s|ed|ing)?\s+on)\b",
    re.I,
)
PBI148_POST_NEG_PREDICATE_RE = re.compile(
    r"^[ \t]*(?:(?:table|plan|header|schema|format)s?[ \t]+)?"
    r"(?:is|are|was|were|stays?|remains?|has\s+been|have\s+been)[ \t]+(?:now[ \t]+|strictly[ \t]+)?"
    r"(?:retired|superseded|obsolete|forbidden|prohibited|rejected|banned|barred|invalid)\b",
    re.I,
)


def _unprefixed_2col_slice_header_spans(text: str) -> list[tuple[int, int]]:
    spans: list[tuple[int, int]] = []
    for m in PBI148_SLICE_PLAN_CORE_RE.finditer(text):
        before = text[: m.start()]
        if PBI148_3COL_DONE_PREFIX_RE.search(before):
            continue
        lead_pipe = re.search(r"\|[ \t]*$", before)
        eff_start = lead_pipe.start() if lead_pipe else m.start()
        trail_pipe = re.match(r"[ \t]*\|", text[m.end() :])
        eff_end = (m.end() + trail_pipe.end()) if trail_pipe else m.end()
        spans.append((eff_start, eff_end))
    return spans


def is_retired_2col_how_clause(clause: str) -> bool:
    """Detect active-body claims of retired 2-column `How` / `Slice | Actionable Plan` (`| 切片 | 行动计划 |`)
    while allowing negations, legacy-error rules, outer-pipeless 3-col headers, and non-Sprint `'How to ...'` (`PBI-148`, `R-05`)."""
    for sub in PBI148_AFFIRMATIVE_PIVOT_RE.split(clause):
        sub = sub.strip()
        if not sub:
            continue
        for s_idx, e_idx in _unprefixed_2col_slice_header_spans(sub):
            prefix = sub[:s_idx]
            suffix = sub[e_idx:]
            if (
                PBI148_IMMEDIATE_LEGACY_MOD_RE.search(prefix)
                or PBI148_NEGATION_PREFIX_RE.search(prefix)
                or PBI148_POST_NEG_PREDICATE_RE.search(suffix)
            ):
                continue
            return True
        for m in PBI148_2COL_PHRASE_RE.finditer(sub):
            prefix = sub[: m.start()]
            suffix = sub[m.end() :]
            inner_tail = m.group(0).rsplit(",", 1)[-1]
            if (
                PBI148_IMMEDIATE_LEGACY_MOD_RE.search(prefix)
                or PBI148_NEGATION_PREFIX_RE.search(prefix)
                or PBI148_INTERNAL_NEG_RE.search(inner_tail)
                or PBI148_POST_NEG_PREDICATE_RE.search(suffix)
            ):
                continue
            return True
    return False


def is_hardcoded_gitignored_board_clause(clause: str) -> bool:
    """Detect affirmative/imperative hardcoded-gitignored ScrumBoard claims while allowing neutral policies (`M1`)."""
    if not BOARD_TOKEN_RE.search(clause):
        return False
    if BOARD_ALT_POLICY_RE.search(clause) and not BOARD_HARD_FORCE_RE.search(clause):
        return False
    return bool(BOARD_HARDCODED_GITIGNORED_RE.search(clause))


def is_mandatory_sketches_or_summary_only_clause(clause: str) -> bool:
    """Detect affirmative/imperative `sketches/` offloading or summary-only `IdeoBacklog` claims while allowing negations/optionality (`M2`)."""
    if re.search(r"\boptional(?:ly)?\b", clause, re.I) and not re.search(
        r"\b(?:must|mandatory|required|always|only)\b", clause, re.I
    ):
        return False
    for m in PBI145_AFFIRMATIVE_RE.finditer(clause):
        if PBI145_NEGATION_PREFIX_RE.search(clause[: m.start()]):
            continue
        return True
    return False


def normalize_active_prose_clauses(
    no_fence_lines: list[tuple[int, str]], include_frontmatter: bool = True
) -> list[str]:
    """Collapse single-newline intra-bullet/paragraph wraps, strip `(was ... until YYYY-MM-DD)`,
    unwrap inline backticks (`token`), and split on sentence/clause boundaries (`M1`, `L1`)."""
    raw_blocks: list[str] = []
    cur: list[str] = []
    in_frontmatter = False

    def flush() -> None:
        if cur:
            raw_blocks.append(" ".join(cur))
            cur.clear()

    for idx, (_, line) in enumerate(no_fence_lines):
        stripped = line.strip()
        if idx == 0 and stripped == "---":
            in_frontmatter = True
            continue
        if in_frontmatter:
            if stripped == "---":
                in_frontmatter = False
            elif include_frontmatter and stripped:
                raw_blocks.append(stripped)
            continue
        if not stripped:
            flush()
            continue
        if re.match(r"^(?:#{1,6}\s|(?:[-*+]|\d+\.)\s|\||---+\s*$)", stripped):
            flush()
            if stripped.startswith("|") or re.match(r"^---+\s*$", stripped):
                raw_blocks.append(stripped)
            else:
                cur.append(stripped)
        else:
            cur.append(stripped)
    flush()

    clauses: list[str] = []
    for block in raw_blocks:
        cleaned = strip_temporal_was(block)
        unwrapped = re.sub(r"\s+", " ", re.sub(r"`([^`\n]*)`", r"\1", cleaned)).strip()
        for part in CLAUSE_SPLIT_RE.split(unwrapped):
            part_clean = part.strip()
            if part_clean:
                clauses.append(part_clean)
    return clauses


def strip_host_xml_blocks(text: str) -> str:
    """Depth-aware outermost stripper for `<system-reminder>` and `<command-*>` host blocks."""
    out_parts: list[str] = []
    stack: list[str] = []
    cursor = 0
    block_start = 0
    for m in HOST_XML_TAG_RE.finditer(text):
        is_close = m.group(1) == "/"
        tag = m.group(2).lower()
        if not is_close:
            if not stack:
                out_parts.append(text[cursor : m.start()])
                block_start = m.start()
            stack.append(tag)
        else:
            if stack:
                for idx in range(len(stack) - 1, -1, -1):
                    if stack[idx] == tag:
                        del stack[idx:]
                        break
                if not stack:
                    cursor = m.end()
    if not stack:
        out_parts.append(text[cursor:])
    else:
        # Unclosed host tag at EOF: drop from block_start to prevent half-reminder speaker leakage
        _ = block_start
    return "".join(out_parts)


def build_private_token_re(private_tokens: list[str]) -> re.Pattern[str] | None:
    """Build ASCII-alphanumeric-bounded regex so CJK-adjacent tokens (`在Token里`) are caught."""
    valid = [t for t in private_tokens if len(t) >= 4]
    if not valid:
        return None
    joined = "|".join(re.escape(t) for t in sorted(set(valid), key=len, reverse=True))
    return re.compile(rf"(?<![A-Za-z0-9_])(?:{joined})(?![A-Za-z0-9_])", re.I)


def has_local_path_leak(text: str) -> bool:
    return any(rx.search(text) for rx in LOCAL_PATH_PATTERNS)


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


def find_nearest_dot_git(path: Path) -> Path | None:
    cur = path.resolve()
    for candidate in (cur, *cur.parents):
        dot_git = candidate / ".git"
        if dot_git.exists():
            return dot_git
    return None


def is_linked_worktree_checkout(repo_root: Path) -> bool:
    dot_git = find_nearest_dot_git(repo_root)
    return bool(dot_git is not None and dot_git.is_file())


def git_common_root(repo_root: Path, fail_closed: bool = False) -> Path | None:
    """Return the main git checkout root for a worktree or normal git checkout."""
    linked_wt = is_linked_worktree_checkout(repo_root)
    resolved_repo = repo_root.resolve()
    detected: Path | None = None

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
                cand = gdir.parent.resolve() if gdir.name == ".git" else gdir
                if cand.is_dir():
                    detected = cand
                    break
        except Exception:
            continue

    if linked_wt and (detected is None or not detected.is_dir() or detected == resolved_repo):
        # Fallback: parse `.git` gitdir pointer + `commondir` file directly before failing closed
        dot_git = find_nearest_dot_git(repo_root)
        if dot_git and dot_git.is_file():
            try:
                line = read_lf(dot_git).splitlines()[0].strip()
                if line.lower().startswith("gitdir:"):
                    gitdir_raw = Path(line.split(":", 1)[1].strip())
                    gitdir = (gitdir_raw if gitdir_raw.is_absolute() else (dot_git.parent / gitdir_raw)).resolve()
                    commondir_f = gitdir / "commondir"
                    if gitdir.is_dir() and commondir_f.is_file():
                        rel_common = read_lf(commondir_f).strip()
                        common_git = (gitdir / rel_common).resolve()
                        cand = common_git.parent.resolve() if common_git.name == ".git" else common_git
                        if cand.is_dir() and cand != resolved_repo:
                            detected = cand
            except Exception:
                pass

    if linked_wt and (detected is None or not detected.is_dir() or detected == resolved_repo):
        if fail_closed:
            raise ValueError(
                f"linked worktree detected at '{resolved_repo}' (.git is a file), "
                "but git_common_root() failed to resolve main repository root (failing closed)"
            )
        return None
    return detected


def encode_claude_project_slug(path: Path) -> str:
    """Encode an absolute path using Claude Code's ~/.claude/projects/<slug> convention."""
    return re.sub(r"[^A-Za-z0-9]", "-", str(path.resolve()))


def derive_claude_project_slug(repo_root: Path) -> str:
    """Derive Claude Code's ~/.claude/projects/<slug> directory prefix from canonical repo root."""
    canonical = git_common_root(repo_root, fail_closed=is_linked_worktree_checkout(repo_root)) or repo_root.resolve()
    return encode_claude_project_slug(canonical)


def discover_verified_project_dirs(
    projects_home: Path,
    repo_root: Path,
    project_glob: str | None = None,
) -> tuple[str, list[Path]]:
    """Match only this repository's main project dir and verified worktrees (never `-mirror` siblings)."""
    canonical = git_common_root(repo_root, fail_closed=is_linked_worktree_checkout(repo_root)) or repo_root.resolve()
    default_slug = encode_claude_project_slug(canonical)
    if not projects_home.is_dir():
        return default_slug, []

    if project_glob:
        matched = [
            p
            for p in sorted(projects_home.glob(project_glob))
            if p.is_dir() and "sprint-38-" not in p.name.lower()
        ]
        return default_slug, matched

    verified_slugs: set[str] = {default_slug, encode_claude_project_slug(repo_root.resolve())}
    try:
        res = subprocess.run(
            ["git", "-C", str(repo_root), "worktree", "list", "--porcelain"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        if res.returncode == 0:
            for ln in res.stdout.splitlines():
                if ln.startswith("worktree "):
                    wt_p = Path(ln[len("worktree ") :].strip())
                    verified_slugs.add(encode_claude_project_slug(wt_p))
    except Exception:
        pass

    wt_slug_prefix = f"{default_slug}--claude-worktrees-"
    matched_dirs: list[Path] = []
    for pdir in sorted(projects_home.iterdir()):
        if not pdir.is_dir() or "sprint-38-" in pdir.name.lower():
            continue
        if pdir.name in verified_slugs or (
            pdir.name.startswith(wt_slug_prefix) and len(pdir.name) > len(wt_slug_prefix)
        ):
            matched_dirs.append(pdir)
    return default_slug, matched_dirs


def assert_external_out_dir(
    out_dir: Path,
    repo_root: Path,
    protected_inputs: list[Path] | None = None,
    require_empty_or_new: bool = True,
) -> None:
    """Ensure --out-dir is external, non-overlapping with repo/transcripts, fail-closed on worktrees, and empty/new."""
    resolved_out = out_dir.resolve()
    roots: list[Path] = [repo_root.resolve()]
    common = git_common_root(repo_root, fail_closed=True)
    if common and common.resolve() not in roots:
        roots.append(common.resolve())

    default_projects_home = (Path.home() / ".claude" / "projects").resolve()
    if default_projects_home not in roots:
        roots.append(default_projects_home)

    for extra in protected_inputs or []:
        er = extra.resolve()
        if er not in roots:
            roots.append(er)

    for r in roots:
        if resolved_out == r or resolved_out.is_relative_to(r):
            raise ValueError(f"--out-dir '{resolved_out}' must be outside protected repository/input path '{r}'")
        if r.is_relative_to(resolved_out):
            raise ValueError(
                f"--out-dir '{resolved_out}' is an ancestor of protected repository/input path '{r}'"
            )

    if require_empty_or_new and resolved_out.exists():
        if not resolved_out.is_dir():
            raise ValueError(f"--out-dir '{resolved_out}' exists and is not a directory")
        if any(resolved_out.iterdir()):
            raise ValueError(
                f"--out-dir '{resolved_out}' already exists and is not empty; pass a new or empty external directory"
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


def extract_mermaid_blocks(text: str) -> list[str]:
    blocks: list[str] = []
    for m in re.finditer(r"^ {0,3}```mermaid[ \t]*\n([\s\S]*?)^ {0,3}```[ \t]*$", text, flags=re.M):
        blocks.append(m.group(1))
    return blocks


def parse_inline_list(raw: str) -> tuple[list[str], bool]:
    """Parse YAML inline list `[a, b]` or `["a", "b"]`. `all_quoted` is True iff every item is double-quoted."""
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
                cur += "\\" + ch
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
    if quote or esc:
        return [], False
    if cur.strip():
        items.append(cur.strip())
    cleaned: list[str] = []
    for it in items:
        if DOUBLE_QUOTED_ITEM_RE.fullmatch(it):
            try:
                cleaned.append(json.loads(it))
            except Exception:
                cleaned.append(it[1:-1])
        else:
            all_quoted = False
            cleaned.append(it.strip("\"'"))
    return cleaned, all_quoted


def parse_frontmatter(text: str) -> tuple[dict[str, str] | None, str]:
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, text
    fm_block = text[4:end]
    body = text[end + 5 :]
    data: dict[str, str] = {}
    cur_key: str | None = None
    list_acc: list[str] = []
    for line in fm_block.split("\n"):
        if re.match(r"^[ \t]+-[ \t]+", line) and cur_key:
            val = re.sub(r"^[ \t]+-[ \t]+", "", line).strip()
            # Preserve exact quoting so unquoted YAML block-list aliases fail `all_quoted` validation
            list_acc.append(val)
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


def parse_index_domain_sections(idx_text: str) -> tuple[set[str], dict[str, str]]:
    """Return (all_wikilink_targets, mapping of domain -> non-fenced text of its `## <Domain>` section)."""
    all_targets: set[str] = set()
    raw_sections: list[tuple[str, list[str]]] = []
    cur_h2 = ""
    cur_lines: list[str] = []
    for _, line in strip_fences(idx_text):
        unq = CODE_SPAN_RE.sub("", line)
        for wl in WIKILINK_RE.findall(unq):
            all_targets.add(wl.strip())
        hm = re.match(r"^##\s+(.+?)\s*$", line)
        if hm:
            if cur_h2:
                raw_sections.append((cur_h2, cur_lines))
            cur_h2 = hm.group(1).strip().lower()
            cur_lines = []
        elif cur_h2:
            cur_lines.append(line)
    if cur_h2:
        raw_sections.append((cur_h2, cur_lines))

    domain_sections: dict[str, str] = {}
    for h2_title, lines in raw_sections:
        if h2_title == "where to start":
            continue
        joined = "\n".join(lines)
        for dom, kw in DOMAIN_SECTION_KEYWORDS.items():
            if kw in h2_title:
                domain_sections[dom] = domain_sections.get(dom, "") + "\n" + joined
    return all_targets, domain_sections


RAW_DATE_OR_TS_RE = re.compile(
    r"^\d{4}-\d{2}-\d{2}(?:T\d{2}:\d{2}:\d{2}(?:Z|[+-]\d{2}:\d{2})(?:\[[A-Za-z_]+/[A-Za-z_]+\])?)?$"
)
RAW_LOG_HEADING_RE = re.compile(
    r"^## \[\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\+08:00\[Asia/Shanghai\]\] (?:ingest|revise|compile|lint) \| .+$"
)


def _valid_iso_date_or_ts(val: str) -> bool:
    if not RAW_DATE_OR_TS_RE.match(val):
        return False
    try:
        datetime.date.fromisoformat(val[:10])
    except ValueError:
        return False
    return True


def load_raw_registry(
    raws_dir: Path,
    errors: list[str],
    captured_dates: dict[str, str] | None = None,
) -> dict[str, set[str]]:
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
        if status != "active-raw":
            errors.append(f"{p.as_posix()}: status must be 'active-raw', got '{status}'")
        cap_val = fm.get("captured_at", "").strip("\"'")
        if cap_val:
            if not _valid_iso_date_or_ts(cap_val):
                errors.append(f"{p.as_posix()}: invalid captured_at '{cap_val}'")
            elif captured_dates is not None:
                captured_dates[rid] = cap_val[:10]
        upd_val = fm.get("updated_at", "").strip("\"'")
        if upd_val and not _valid_iso_date_or_ts(upd_val):
            errors.append(f"{p.as_posix()}: invalid updated_at '{upd_val}'")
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
        entries: list[str] = []
        for lno, ln in strip_fences(log_txt):
            if ln.startswith("## "):
                if RAW_LOG_HEADING_RE.match(ln):
                    entries.append(ln)
                else:
                    errors.append(
                        f"raws/_log.md:{lno}: invalid log heading (expected +08:00[Asia/Shanghai] timestamp and ingest|revise|compile|lint verb)"
                    )
        if not entries:
            errors.append("raws/_log.md: must contain at least one valid timestamped ingest|revise|compile|lint entry")
    return registry


def discover_sprint_sources(repo_root: Path) -> set[str]:
    """Discover valid post-v0.8 Sprint numbers (`NN >= 28`) via retained `sprint-*` Git tags, committed Git history (`scrum/sprint-<NN>-*/SprintBacklog.md`), or legacy archive files (ignoring uncommitted dirty folders)."""
    found: set[str] = set()
    if (repo_root / ".git").exists():
        res = subprocess.run(
            ["git", "-C", str(repo_root), "tag", "-l", "sprint-[0-9]*-*"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        if res.returncode == 0:
            for tag in res.stdout.splitlines():
                m = re.match(r"^sprint-(\d{2,})-", tag.strip())
                if m and int(m.group(1)) >= 28:
                    found.add(m.group(1))
        log_res = subprocess.run(
            [
                "git",
                "-C",
                str(repo_root),
                "-c",
                "core.quotepath=false",
                "log",
                "--all",
                "--name-only",
                "--format=",
                "--",
                "scrum",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        if log_res.returncode == 0:
            for rel_ln in log_res.stdout.splitlines():
                m_hist = re.match(r"^scrum/sprint-(\d{2,})-[^/]+/SprintBacklog\.md$", rel_ln.strip())
                if m_hist and int(m_hist.group(1)) >= 28:
                    found.add(m_hist.group(1))
    legacy_dir = repo_root / TOK_SPRINT_DIR
    if legacy_dir.is_dir():
        for sp in legacy_dir.glob("sprint-[0-9]*-*.md"):
            m = re.match(r"^sprint-(\d{2,})-", sp.name)
            if m and int(m.group(1)) >= 28:
                found.add(m.group(1))
    return found


def verify_source_token(
    token: str,
    raw_registry: dict[str, set[str]],
    repo_root: Path,
    attrib_text: str,
    sprint_sources: set[str] | None = None,
    *,
    require_hash: bool = False,
) -> str | None:
    """Return None if token resolves, else an error message."""
    tok = token.strip()
    if require_hash and "§" in tok:
        return f"use compact '#' delimiter instead of '§' in '{tok}'"
    m_raw = re.match(r"^(RAW-\d{2})(?:(#|\s+§)(\d+(?:\.\d+)*))?$", tok)
    if m_raw:
        rid, sec = m_raw.group(1), m_raw.group(3)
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
            return f"pre-v0.8 sprint source '{tok}' is retired; cite post-v0.8 S28+ tag or RAW-NN"
        known = sprint_sources if sprint_sources is not None else discover_sprint_sources(repo_root)
        if nn not in known:
            return f"sprint tag or record for '{tok}' not found (expected committed scrum/sprint-{nn}-*/SprintBacklog.md or git tag sprint-{nn}-*)"
        return None
    return f"unrecognized provenance source ID '{tok}'"


def check_pre_test_gates_contract(repo_root: Path, files: dict[str, str], errors: list[str]) -> None:
    """Mechanically assert pre-Test Gates in L0 templates and Wiki Mermaid flowcharts when RAW-08 is active."""
    pre_test_gate_re = re.compile(r"Gate\s*\(\s*Increment\s*(?:->|→)\s*Test\s*\)", re.I)

    if "SKILL.md" in files:
        sk_mermaids = extract_mermaid_blocks(files["SKILL.md"])
        if not any(pre_test_gate_re.search(mb) for mb in sk_mermaids):
            errors.append("SKILL.md: Mermaid flowchart must include explicit 'Gate (Increment -> Test)' transition")

    if "workflows/stage-gates.md" in files:
        sg_mermaids = extract_mermaid_blocks(files["workflows/stage-gates.md"])
        if not any(pre_test_gate_re.search(mb) for mb in sg_mermaids):
            errors.append(
                "skills/wiki/workflows/stage-gates.md: Mermaid flowchart must include explicit 'Gate (Increment -> Test)' node"
            )

    sp_tpl = repo_root / "plugins" / "ideo-scrum" / "template" / "sprint-backlog-template.md"
    if sp_tpl.is_file():
        sp_txt = read_lf(sp_tpl)
        m_ch4 = re.search(r"^## 4\. Increment\b([\s\S]*?)(?=^## 5\. Test\b)", sp_txt, flags=re.M)
        if not m_ch4 or not pre_test_gate_re.search(m_ch4.group(1)):
            errors.append(
                "plugins/ideo-scrum/template/sprint-backlog-template.md: missing 'Gate (Increment → Test)' closing ## 4. Increment"
            )

    ideo_tpl = repo_root / "plugins" / "ideo-scrum" / "template" / "ideo-backlog-template.md"
    if ideo_tpl.is_file():
        ideo_txt = read_lf(ideo_tpl)
        m_m3 = re.search(r"^## 3\. Ideate\b[^\n]*\n([\s\S]*?)(?=^##? |\Z)", ideo_txt, flags=re.M)
        m3_unfenced = "\n".join(ln for _, ln in strip_fences(m_m3.group(1))) if m_m3 else ""
        prop_hits = list(re.finditer(r"^### Proposal$", m3_unfenced, flags=re.M))
        m_ig = re.search(r"^Gate \(Ideate (?:→|->) <Next mode or Close>\):", m3_unfenced, flags=re.M)
        if not m_m3 or len(prop_hits) != 1 or not m_ig or prop_hits[0].start() >= m_ig.start():
            errors.append(
                "plugins/ideo-scrum/template/ideo-backlog-template.md: missing unnumbered '### Proposal' before 'Gate (Ideate → <Next mode or Close>)' in ## 3. Ideate (PBI-145)"
            )
        ideo_gate_re = re.compile(r"Gate\s*\(\s*Prototype\s*(?:->|→)\s*<Next mode or Close>\s*\)", re.I)
        m_m4 = re.search(r"^## 4\. Prototype\b[^\n]*\n([\s\S]*?)(?=^##? |\Z)", ideo_txt, flags=re.M)
        if not m_m4 or not ideo_gate_re.search(m_m4.group(1)):
            errors.append(
                "plugins/ideo-scrum/template/ideo-backlog-template.md: missing 'Gate (Prototype → <Next mode or Close>)' closing ## 4. Prototype"
            )


def _iter_mermaid_clauses(mb: str) -> list[str]:
    out: list[str] = []
    for raw_ln in mb.splitlines():
        quoted = re.findall(r'"([^"\n]+)"', raw_ln)
        remainder = re.sub(r'"[^"\n]+"', " ", raw_ln)
        for seg in (*quoted, remainder):
            seg_norm = re.sub(r"<br\s*/?>", "; ", seg, flags=re.I)
            cleaned = strip_temporal_was(seg_norm)
            unwrapped = re.sub(r"\s+", " ", re.sub(r"`([^`\n]*)`", r"\1", cleaned)).strip()
            for part in CLAUSE_SPLIT_RE.split(unwrapped):
                if part.strip():
                    out.append(part.strip())
    return out


def check_raw09_contract(repo_root: Path, files: dict[str, str], errors: list[str]) -> None:
    """Mechanically assert RAW-09 / PBI-148 contracts: pure 2-line 3-column How skeleton in sprint template and clean Mermaid across all Wiki files."""
    sp_tpl = repo_root / "plugins" / "ideo-scrum" / "template" / "sprint-backlog-template.md"
    if sp_tpl.is_file():
        sp_txt = read_lf(sp_tpl)
        m_ch3 = re.search(r"^## 3\. How\b[^\n]*\n([\s\S]*?)(?=^## 4\. Increment\b)", sp_txt, flags=re.M)
        has_ch3_fence = bool(m_ch3 and re.search(r"^ {0,3}(?:`{3,}|~{3,})", m_ch3.group(1), flags=re.M))
        unfenced_ch3 = "\n".join(ln for _, ln in strip_fences(m_ch3.group(1))) if m_ch3 else ""
        slice_tbl_re = re.compile(
            r"\A(?:[ \t]*\n)*"
            r"\|[ \t]*Done[ \t]*\|[ \t]*Slice[ \t]*\|[ \t]*Actionable Plan[ \t]*\|[ \t]*\n"
            r"\|[ \t]*:---:[ \t]*\|[ \t]*---[ \t]*\|[ \t]*---[ \t]*\|[ \t]*\n"
            r"(?:[ \t]*\n)+"
            r"Gate \(How (?:→|->) Increment\):[ \t]*\S[^\n]*"
            r"(?:\n[ \t]*)*\Z"
        )
        if not m_ch3 or has_ch3_fence or not slice_tbl_re.fullmatch(unfenced_ch3):
            errors.append(
                "plugins/ideo-scrum/template/sprint-backlog-template.md: missing minimal 3-column '| Done | Slice | Actionable Plan |' table in ## 3. How"
            )

    for rel, txt in sorted(files.items()):
        for mb in extract_mermaid_blocks(txt):
            m_clauses = _iter_mermaid_clauses(mb)
            if any(re.search(r"\btable-free\b", mc, re.I) for mc in m_clauses):
                errors.append(
                    f"skills/wiki/{rel}: Mermaid flowchart must not retain superseded 'table-free' How wording (RAW-09)"
                )
            if any(is_retired_2col_how_clause(mc) for mc in m_clauses):
                errors.append(
                    f"skills/wiki/{rel}: Mermaid flowchart must not retain superseded 2-column How wording (PBI-148)"
                )


def check_raw10_contract(repo_root: Path, files: dict[str, str], errors: list[str], has_raw11: bool = False) -> None:
    """Mechanically assert RAW-10 / PBI-136 contracts: flattened ## 3 product template (zero 3.1/3.2/####/7-col) and clean Mermaid."""
    pb_tpl = repo_root / "plugins" / "ideo-scrum" / "template" / "product-backlog-template.md"
    if pb_tpl.is_file():
        pb_txt = read_lf(pb_tpl)
        if re.search(r"^#{2,4}\s+3\.2\b", pb_txt, flags=re.M):
            errors.append(
                "plugins/ideo-scrum/template/product-backlog-template.md: retired '### 3.2' section must be removed (RAW-10)"
            )
        if re.search(r"^#{2,4}\s+3\.1\b", pb_txt, flags=re.M):
            errors.append(
                "plugins/ideo-scrum/template/product-backlog-template.md: retired '### 3.1' subheading must be removed (PBI-136)"
            )
        if re.search(r"^\|\s*(?:#|ID|Number|编号)\s*\|\s*(?:Title|标题)\s*\|", pb_txt, flags=re.M | re.I):
            errors.append(
                "plugins/ideo-scrum/template/product-backlog-template.md: retired 7-column PBI table must be replaced by chunked cards (RAW-10)"
            )
        m_ch3 = re.search(r"^##\s+3\.\s+Product Backlog Items\b([\s\S]*)$", pb_txt, flags=re.M)
        if not m_ch3:
            errors.append("plugins/ideo-scrum/template/product-backlog-template.md: missing '## 3. Product Backlog Items' section (PBI-136)")
        else:
            ch3 = m_ch3.group(1)
            if re.search(r"^####\s+<ID>:", ch3, flags=re.M):
                errors.append(
                    "plugins/ideo-scrum/template/product-backlog-template.md: '#### <ID>:' must be promoted to '### <ID>: <Title>' directly under '## 3.' (PBI-136)"
                )
            if not re.search(r"^###\s+<ID>:\s*<Title>", ch3, flags=re.M):
                errors.append(
                    "plugins/ideo-scrum/template/product-backlog-template.md: missing flattened '### <ID>: <Title>' card skeleton under '## 3.' (PBI-136)"
                )
            for req_field in ("Status", "Size", "Place", "User story", "Refinement"):
                if not re.search(rf"^-\s+\*\*{re.escape(req_field)}\*\*:", ch3, flags=re.M):
                    errors.append(
                        f"plugins/ideo-scrum/template/product-backlog-template.md: card missing '- **{req_field}**:' field (RAW-10)"
                    )

    for rel, txt in sorted(files.items()):
        for mb in extract_mermaid_blocks(txt):
            if re.search(r"\b(?:7-col|seven-col(?:umn)?)\b|(?:->|→)\s*3\.2\b|§\s*3\.2\b", mb, re.I):
                errors.append(
                    f"skills/wiki/{rel}: Mermaid flowchart must not retain superseded 7-col or §3.2 wording (RAW-10)"
                )
            if re.search(r"\b3\.1\s+(?:PBIs?|Chunked|cards?)\b|refresh\s+3\.1\b|§\s*3\.1\b|#{2,4}\s*3\.1\b|####\s*(?:<ID>|[A-Za-z]+-\d+)\s*:", mb, re.I):
                errors.append(
                    f"skills/wiki/{rel}: Mermaid flowchart must not retain superseded '3.1' PBI label (PBI-136)"
                )
            if not has_raw11 and re.search(r"(?:ScrumBoard\.html|Active logs|Board)[^\n]*(?:ignoring|not)\s+" + re.escape(TOK_SPRINT_ARCHIVE), mb, re.I):
                errors.append(
                    f"skills/wiki/{rel}: Mermaid board flowchart must reflect reading {TOK_SPRINT_ARCHIVE}README.md rather than ignoring all {TOK_SPRINT_ARCHIVE} (RAW-10)"
                )


def check_raw11_contract(repo_root: Path, files: dict[str, str], errors: list[str]) -> None:
    """Mechanically assert RAW-11 contracts: retired Sprint archive dir removed, clean board template, and clean Mermaid."""
    if (repo_root / TOK_SPRINT_DIR).exists():
        errors.append(f"retired Sprint archive directory '{TOK_SPRINT_ARCHIVE}' must be deleted (RAW-11)")

    board_tpl = repo_root / "plugins" / "ideo-scrum" / "board" / "scrum-board-template.html"
    if board_tpl.is_file():
        bt_txt = read_lf(board_tpl)
        if re.search(r"Archived\s*·|已归档", bt_txt):
            errors.append(
                "plugins/ideo-scrum/board/scrum-board-template.html: retired archived group count copy must be removed (RAW-11)"
            )

    arch_mermaid_re = re.compile(
        re.escape(TOK_SPRINT_ARCHIVE) + r"|" + re.escape(TOK_SPRINT_README) + r"|Archived\s*·|已归档",
        re.I,
    )
    for rel, txt in sorted(files.items()):
        for mb in extract_mermaid_blocks(txt):
            if arch_mermaid_re.search(mb):
                errors.append(
                    f"skills/wiki/{rel}: Mermaid flowchart must not retain retired Sprint archive directory or archive README wording (RAW-11)"
                )


def check_wiki_repo(repo_root: Path, extra_private_tokens: list[str] | None = None) -> dict:
    errors: list[str] = []
    wiki_dir = repo_root / "plugins" / "ideo-scrum-wiki" / "skills" / "wiki"
    raws_dir = repo_root / "raws"
    attrib_path = repo_root / "ATTRIBUTION.md"
    attrib_text = read_lf(attrib_path) if attrib_path.is_file() else ""

    raw_captured_dates: dict[str, str] = {}
    raw_registry = load_raw_registry(raws_dir, errors, captured_dates=raw_captured_dates)
    sprint_sources = discover_sprint_sources(repo_root)
    has_raw08 = "RAW-08" in raw_registry
    has_raw09 = "RAW-09" in raw_registry
    has_raw10 = "RAW-10" in raw_registry
    has_raw11 = "RAW-11" in raw_registry

    if not wiki_dir.is_dir():
        errors.append(f"wiki directory missing: {wiki_dir}")
        return {"ok": False, "errors": errors}

    # Forbidden legacy flat subdir or temporary build artifacts inside shipped skills/wiki/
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
            if len(sk_body) >= DSH_CHUNK_BUDGET_CP:
                errors.append(
                    f"SKILL.md: body codepoint length {len(sk_body)} must stay < {DSH_CHUNK_BUDGET_CP} cp (< {DSH_PRUNER_CP} cp) for single-chunk native entry"
                )
            sk_active = strip_temporal_was("\n".join(ln for _, ln in strip_fences(sk_body)))
            sk_rel_targets = {m.group(1) for m in REL_PATH_RE.finditer(sk_active)}
            if "_index.md" not in sk_rel_targets:
                errors.append("SKILL.md: must route to '_index.md' as the single complete topic catalog")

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

    if has_raw08:
        check_pre_test_gates_contract(repo_root, files, errors)
    if has_raw09:
        check_raw09_contract(repo_root, files, errors)
    if has_raw10:
        check_raw10_contract(repo_root, files, errors, has_raw11=has_raw11)
    if has_raw11:
        check_raw11_contract(repo_root, files, errors)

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

    index_targets, index_domain_sections = parse_index_domain_sections(files.get("_index.md", ""))
    skill_text = files.get("SKILL.md", "")

    private_tokens = discover_private_tokens(extra_private_tokens)
    private_re = build_private_token_re(private_tokens)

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
                    r"\b(?:four|4) (?:explicit )?(?:Sprint |non-linear |IDEO |mode )?`?gates`?\b|"
                    r"\bungated Increment-to-Test\b|\bungated `?4\. Increment -> 5\. Test`?|"
                    r"(?:no|without a|having no) `?gate`? (?:sits )?(?:before `?(?:## )?(?:5\. )?Test`?|between `?(?:## )?4\. Increment`? and `?(?:## )?5\. Test`?)|"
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
    if has_raw09:
        retired_checks.extend([
            (
                "superseded table-free How claim (RAW-09)",
                re.compile(r"\btable-free\b", re.I),
            ),
            (
                "superseded skip-reading-_index.md instruction (RAW-09)",
                re.compile(r"skip\s+(?:reading\s+)?`?_index\.md`?", re.I),
            ),
        ])
    if has_raw10:
        retired_checks.extend([
            (
                "superseded ProductBacklog §3.2 archive claim (RAW-10)",
                re.compile(r"ProductBacklog\.md\s*§\s*3\.2|(?<!\w)§\s*3\.2\b|§§\s*3\.1[–-]3\.2|###\s*3\.2\b|\bsection\s+3\.2\b", re.I),
            ),
            (
                "superseded 7-column ProductBacklog §3.1 claim (RAW-10)",
                re.compile(r"\b(?:7-col(?:umn)?|seven-col(?:umn)?)\b|§\s*3\.1`?\s+col(?:umn)?\s*7", re.I),
            ),
            (
                "superseded ProductBacklog §3.1 / #### <ID> claim (PBI-136)",
                re.compile(
                    r"ProductBacklog\.md\s*§\s*3\.1|(?<!\w)§\s*3\.1\b|###\s*3\.1\b|\bsection\s+3\.1\b|\bchunked\s+`?3\.1`?\b|\b3\.1\s+(?:PBIs?|Current\s+items|当前的\s*PBI)\b|####\s*(?:<ID>|[A-Za-z]+-\d+)\s*:",
                    re.I,
                ),
            ),
            (
                "superseded empty-blocks / no-ticks 2-col How claim (RAW-10)",
                re.compile(r"blocks:\s*\[\]`?\s+cleanly\s+when\s+`?##\s*3\.\s*How`?\s+uses\s+the\s+2-column|no\s+numbering/ticks/status", re.I),
            ),
            (
                "superseded IDEO no-gate marker (RAW-10)",
                re.compile(r"\b" + "ideo" + "NoGate" + r"\b"),
            ),
        ])
    if has_raw11:
        retired_checks.extend([
            (
                "superseded Sprint archive path or archive README claim (RAW-11)",
                re.compile(re.escape(TOK_SPRINT_ARCHIVE) + r"|" + re.escape(TOK_SPRINT_README), re.I),
            ),
            (
                "superseded Sprint archive index or group-count claim (RAW-11)",
                re.compile(
                    r"Archived\s*·\s*(?:N|\d+)\s*groups|已归档\s*(?:N|\d+)\s*组|permanent\s+Sprint\s+archive|sole\s+(?:two-section\s+)?archive\s+index",
                    re.I,
                ),
            ),
            (
                "superseded Review archival-file instruction (RAW-11)",
                re.compile(r"compress(?:ed)?\s+closed\s+Sprint|archive\s+into\s+`?" + re.escape(TOK_SPRINT_ARCHIVE), re.I),
            ),
            (
                "superseded mandatory sketches/ offloading or concise-only IdeoBacklog claim (PBI-145)",
                is_mandatory_sketches_or_summary_only_clause,
            ),
            (
                "superseded hardcoded always-gitignored ScrumBoard.html claim (PBI-143)",
                is_hardcoded_gitignored_board_clause,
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

        if raw_sizes[rel] > MAX_NODE_BYTES:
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

        # Reject retired `[source: ... | as-of: ...]` and any bare `[source:` anywhere in unfenced Wiki files (including SKILL.md)
        for line_no, line in no_fence_lines:
            if LEGACY_PROVENANCE_RE.search(line):
                errors.append(
                    f"skills/wiki/{rel}:{line_no}: legacy verbose '[source: ... | as-of: ...]' provenance is retired; use compact '[<ID>, ...]'"
                )
            elif LEGACY_SOURCE_PREFIX_RE.search(line):
                errors.append(
                    f"skills/wiki/{rel}:{line_no}: legacy '[source: ...]' provenance is retired; use compact '[<ID>, ...]'"
                )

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

        # Shared privacy, local filesystem path, & credential hygiene
        if has_local_path_leak(text):
            errors.append(f"skills/wiki/{rel}: local filesystem path leaked")
        if SECRET_RE.search(text) or EMAIL_RE.search(text):
            errors.append(f"skills/wiki/{rel}: credential, token, or email leaked")
        if private_re and private_re.search(text):
            hit = private_re.search(text).group(0)
            errors.append(f"skills/wiki/{rel}: private username or sibling repository name leaked ('{hit}')")

        # Anti-regression check on active prose clauses (collapsing intra-bullet wraps, stripping `(was ... until YYYY-MM-DD)`, unwrapping backticks, and scoping `ignore legacy` per clause)
        active_clauses = normalize_active_prose_clauses(no_fence_lines)
        for label, checker in retired_checks:
            for clause in active_clauses:
                if label == "retired active scrum/documents path" and re.search(r"ignor(?:e|ing)\s+legacy", clause, re.I):
                    continue
                matched = checker(clause) if callable(checker) else bool(checker.search(clause))
                if matched:
                    errors.append(f"skills/wiki/{rel}: {label} matched in '{clause[:110]}'")
                    break
        if has_raw09:
            active_body_clauses = normalize_active_prose_clauses(no_fence_lines, include_frontmatter=False)
            for clause in active_body_clauses:
                if is_retired_2col_how_clause(clause):
                    errors.append(
                        f"skills/wiki/{rel}: superseded 2-column How table claim (PBI-148) matched in '{clause[:110]}'"
                    )
                    break

        if is_root:
            continue

        # Topic node domain-section indexing in _index.md (`CM6`) — sole complete topic catalog
        dom_name = rel.split("/", 1)[0]
        dom_sec_text = index_domain_sections.get(dom_name, "")
        dom_sec_unquoted = CODE_SPAN_RE.sub("", dom_sec_text)
        dom_sec_targets = {t.strip() for t in WIKILINK_RE.findall(dom_sec_unquoted)}
        if stem not in dom_sec_targets or f"`{rel}`" not in dom_sec_text:
            findings["not_indexed"].append(rel)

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
        fm_upd_valid = bool(re.match(r"^\d{4}-\d{2}-\d{2}$", fm_upd) and _valid_iso_date_or_ts(fm_upd))
        if not fm_upd_valid:
            errors.append(f"skills/wiki/{rel}: updated '{fm_upd}' must be YYYY-MM-DD")

        aliases, all_quoted = parse_inline_list(fm.get("aliases", ""))
        if not aliases or not all_quoted:
            errors.append(f"skills/wiki/{rel}: aliases must be a non-empty list of double-quoted strings")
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
            st_clean = st.strip()
            fm_source_norms.add(st_clean)
            err = verify_source_token(
                st_clean, raw_registry, repo_root, attrib_text, sprint_sources, require_hash=True
            )
            if err:
                errors.append(f"skills/wiki/{rel}: frontmatter source '{st}': {err}")
            rm_cap = re.match(r"^(RAW-\d{2})\b", st_clean)
            if (
                rm_cap
                and rm_cap.group(1) in raw_captured_dates
                and fm_upd_valid
                and fm_upd < raw_captured_dates[rm_cap.group(1)]
            ):
                errors.append(
                    f"skills/wiki/{rel}: frontmatter updated '{fm_upd}' predates {rm_cap.group(1)} captured_at '{raw_captured_dates[rm_cap.group(1)]}'"
                )

        # Attribution header consistency (mandatory on departures.md which quotes SGEP verbatim — `CM5`)
        has_src_hdr = bool(re.search(r"^> Source:\s+.+$", body, flags=re.M))
        has_lic_hdr = bool(re.search(r"^> License:\s+.+$", body, flags=re.M))
        if has_src_hdr != has_lic_hdr:
            errors.append(f"skills/wiki/{rel}: '> Source:' and '> License:' must appear together")

        if stem == "departures":
            departures_found = True
            if not re.search(r"^# Departures from the Official Guides\s*$", body, flags=re.M | re.I):
                errors.append(f"skills/wiki/{rel}: must preserve '# Departures from the Official Guides' heading")
            if not (has_src_hdr and has_lic_hdr):
                errors.append(
                    f"skills/wiki/{rel}: departures.md quotes SGEP verbatim and must carry both '> Source:' and '> License:'"
                )

        # Line-level & optional inline compact `[<ID>, ...]` provenance checks across body lines (`CM4` covers + and indented sub-bullets)
        cur_h2 = ""
        fact_count = 0
        body_source_norms: set[str] = set()
        for body_line_no, line in strip_fences(body):
            file_line_no = fm_line_offset + body_line_no
            unquoted_line = CODE_SPAN_RE.sub("", line)
            for u_dt in re.findall(r"\buntil\s+(\d{4}-\d{2}-\d{2})", unquoted_line):
                if fm_upd_valid and fm_upd < u_dt:
                    errors.append(
                        f"skills/wiki/{rel}:{file_line_no}: frontmatter updated '{fm_upd}' predates body 'until {u_dt}'"
                    )
            for pm_any in COMPACT_INLINE_PROVENANCE_RE.finditer(unquoted_line):
                if LEGACY_SOURCE_TAG_RE.fullmatch(pm_any.group(0)):
                    continue
                for raw_tok in pm_any.group(1).split(","):
                    tok = raw_tok.strip()
                    if not tok:
                        errors.append(
                            f"skills/wiki/{rel}:{file_line_no}: empty compact provenance token in '{pm_any.group(0)}'"
                        )
                        continue
                    err = verify_source_token(
                        tok, raw_registry, repo_root, attrib_text, sprint_sources, require_hash=True
                    )
                    if err:
                        errors.append(
                            f"skills/wiki/{rel}:{file_line_no}: inline provenance '{tok}': {err}"
                        )
                    rm_cap = re.match(r"^(RAW-\d{2})\b", tok)
                    if (
                        rm_cap
                        and rm_cap.group(1) in raw_captured_dates
                        and fm_upd_valid
                        and fm_upd < raw_captured_dates[rm_cap.group(1)]
                    ):
                        errors.append(
                            f"skills/wiki/{rel}:{file_line_no}: frontmatter updated '{fm_upd}' predates {rm_cap.group(1)} captured_at '{raw_captured_dates[rm_cap.group(1)]}'"
                        )
                    body_source_norms.add(tok)
                    if tok not in fm_source_norms:
                        errors.append(
                            f"skills/wiki/{rel}:{file_line_no}: inline provenance '{tok}' missing from frontmatter sources"
                        )

            h2_m = re.match(r"^##\s+(.+?)\s*$", line)
            if h2_m:
                cur_h2 = h2_m.group(1).strip().lower()
                continue
            if not cur_h2 or cur_h2 in {"related nodes", "see also"}:
                continue
            if BULLET_ITEM_RE.match(line):
                pm_tail = PROVENANCE_TAIL_RE.search(unquoted_line)
                pm_raw_tail = PROVENANCE_TAIL_RE.search(line)
                if (
                    not pm_tail
                    or not pm_raw_tail
                    or pm_tail.group(0) != pm_raw_tail.group(0)
                    or LEGACY_SOURCE_TAG_RE.fullmatch(pm_tail.group(0))
                ):
                    errors.append(
                        f"skills/wiki/{rel}:{file_line_no}: fact bullet under '## {cur_h2}' lacks trailing compact provenance '[<ID>, ...]'"
                    )
                else:
                    fact_count += 1
        for unused_src in sorted(fm_source_norms - body_source_norms):
            errors.append(f"skills/wiki/{rel}: frontmatter source '{unused_src}' is unreferenced in node body")
        if fact_count < 3 and stem != "departures":
            errors.append(f"skills/wiki/{rel}: expected >= 3 provenance-tagged fact bullets, found {fact_count}")

    findings["shared_aliases"] = [(a, sorted(set(ps))) for a, ps in claimed_aliases.items() if len(set(ps)) > 1]
    findings["indexed_missing"] = sorted(t for t in index_targets if t not in stems)

    for k, vals in findings.items():
        for v in vals:
            errors.append(f"knowledge_wiki_lint.{k}: {v}")

    if not departures_found:
        errors.append("Knowledge Wiki must include a 'departures.md' node for check_docs.py alignment")

    # 4. L0 core plugin & dsh/chunks.js unidirectional zero reverse-reference guard
    rev_re = re.compile(
        r"\b(?:ideo-scrum-" + TOK_WIKI + r"|" + TOK_RULES_LAYER + r"|skills/" + TOK_MEM + r"|skills/" + TOK_WIKI + r")\b",
        re.I,
    )
    l0_dir = repo_root / "plugins" / "ideo-scrum"
    if l0_dir.is_dir():
        for p in sorted(l0_dir.rglob("*")):
            if p.is_file() and p.suffix in {".md", ".json", ".sh", ".html"}:
                txt = p.read_text(encoding="utf-8", errors="ignore")
                if rev_re.search(txt):
                    errors.append(f"{p.relative_to(repo_root).as_posix()}: L0 reverse reference to rules/wiki forbidden")
    chunks_js = repo_root / "dsh" / "chunks.js"
    if chunks_js.is_file():
        if rev_re.search(chunks_js.read_text(encoding="utf-8", errors="ignore")):
            errors.append("dsh/chunks.js: reverse reference to ideo-scrum-wiki/rules-layer forbidden")

    # 5. package.json isolation check
    pkg_p = repo_root / "package.json"
    if pkg_p.is_file():
        pkg = json.loads(read_lf(pkg_p))
        for entry in pkg.get("files", []):
            if "raws" in str(entry).lower():
                errors.append(f"package.json: files entry '{entry}' must never pack raws/")

    # 6. Active repo files zero stale legacy flat-subdir reference check (`CL2`: split token only)
    stale_flat_tok = "skills/" + TOK_WIKI + "/" + TOK_DETAILS + "/"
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
        "AGENTS.md",
        "scripts/check_docs.py",
        "scripts/board_check/check.py",
    ]
    for rel_watch in active_watch_paths:
        wp = repo_root / rel_watch
        if wp.is_file():
            wtxt = wp.read_text(encoding="utf-8", errors="ignore")
            if stale_flat_tok in wtxt:
                errors.append(f"{rel_watch}: stale '{stale_flat_tok}' reference must be migrated to new Wiki domain path")
            if rel_watch not in {"scripts/check_docs.py", "scripts/board_check/check.py"} and TOK_RETIRED_ROLES_SO in wtxt:
                errors.append(f"{rel_watch}: retired '{TOK_RETIRED_ROLES_SO}' reference must be migrated to roles/escalation-tiers.md")
    if has_raw11:
        raw11_watch_paths = [
            "README.md",
            "README.zh-CN.md",
            "ATTRIBUTION.md",
            "AGENTS.md",
            "docs/glossary.md",
            "docs/quick-start.md",
            "docs/quick-start.zh-CN.md",
            "docs/maintaining.md",
            "docs/maintaining.zh-CN.md",
        ]
        for rel_watch in raw11_watch_paths:
            wp = repo_root / rel_watch
            if wp.is_file():
                wtxt = wp.read_text(encoding="utf-8", errors="ignore")
                if TOK_SPRINT_ARCHIVE in wtxt or TOK_SPRINT_README in wtxt:
                    errors.append(f"{rel_watch}: stale '{TOK_SPRINT_ARCHIVE}' archive reference must be removed (RAW-11)")
        l0_md_root = repo_root / "plugins" / "ideo-scrum"
        if l0_md_root.is_dir():
            for mp in sorted(l0_md_root.rglob("*.md")):
                mtxt = mp.read_text(encoding="utf-8", errors="ignore")
                if TOK_SPRINT_ARCHIVE in mtxt or TOK_SPRINT_README in mtxt:
                    rel_mp = mp.relative_to(repo_root).as_posix()
                    errors.append(f"{rel_mp}: stale '{TOK_SPRINT_ARCHIVE}' archive reference must be removed (RAW-11)")

    return {
        "ok": len(errors) == 0,
        "topic_nodes": len(topic_files),
        "domains": sorted(domain_dirs_used),
        "has_raw08": has_raw08,
        "has_raw09": has_raw09,
        "has_raw10": has_raw10,
        "has_raw11": has_raw11,
        "findings": {k: len(v) for k, v in findings.items()},
        "errors": errors,
    }


def sanitize_text(text: str, private_tokens: list[str]) -> str:
    """Strip host XML blocks and redact secrets, emails, local paths, and CJK/ASCII-bounded private tokens."""
    out = strip_host_xml_blocks(text)
    out = SECRET_RE.sub("<REDACTED_SECRET>", out)
    for path_rx in LOCAL_PATH_PATTERNS:
        out = path_rx.sub("<LOCAL_PATH>", out)
    out = EMAIL_RE.sub("<EMAIL>", out)
    priv_re = build_private_token_re(private_tokens)
    if priv_re is not None:
        out = priv_re.sub("<PRIVATE_TOKEN>", out)
    return out.strip()


def extract_doc_as_of(raw_text: str, path: Path, fm: dict[str, str] | None = None) -> str:
    """Dynamically extract `YYYY-MM-DD` `as-of` date from frontmatter, body dates, or file mtime (`CM15`)."""
    if fm:
        for key in ("updated_at", "updated", "captured_at", "date"):
            m = ISO_DATE_RE.search(fm.get(key, ""))
            if m:
                return m.group(1)
    dates = ISO_DATE_RE.findall(raw_text)
    if dates:
        return max(dates)
    try:
        return datetime.datetime.fromtimestamp(path.stat().st_mtime, tz=datetime.timezone.utc).strftime("%Y-%m-%d")
    except OSError:
        return datetime.datetime.now(tz=datetime.timezone.utc).strftime("%Y-%m-%d")


def parse_iso_utc(ts: str) -> datetime.datetime | None:
    s = ts.strip()
    if not s:
        return None
    if s.endswith(("Z", "z")):
        s = s[:-1] + "+00:00"
    try:
        dt = datetime.datetime.fromisoformat(s)
    except ValueError:
        return None
    if dt.tzinfo is None:
        return dt.replace(tzinfo=datetime.timezone.utc)
    return dt.astimezone(datetime.timezone.utc)


def split_long_turn_lossless(text: str, max_chunk: int = TURN_CHUNK_CHARS) -> list[str]:
    """Split oversized dialogue turns into sequential lossless chunks without dropping middle text (`CB4`)."""
    if len(text) <= max_chunk:
        return [text]
    chunks: list[str] = []
    idx = 0
    n = len(text)
    while idx < n:
        end = min(idx + max_chunk, n)
        if end < n:
            nl = text.rfind("\n", idx + max_chunk // 2, end)
            if nl != -1 and nl > idx:
                end = nl + 1
        chunks.append(text[idx:end])
        idx = end
    return chunks


def slice_document_to_pieces(fname: str, body: str, max_chars: int = BATCH_CHARS) -> list[tuple[str, str]]:
    """Slice a staged document into provenance-headed parts where EVERY piece is strictly `<= max_chars` (`CB5`)."""
    if len(body) <= max_chars:
        return [(fname, body)]
    first_nl = body.find("\n\n")
    prov_hdr = body[:first_nl] if first_nl != -1 else "[SOURCE: CORPUS]"
    rest = body[first_nl + 2 :] if first_nl != -1 else body

    # Reserve generous room for `[PART NNNN]` header + trailing newline
    header_overhead = len(prov_hdr) + 32
    avail = max_chars - header_overhead
    if avail < 64:
        raise ValueError(f"provenance header for '{fname}' exceeds max_chars budget ({max_chars})")

    atomic_paras: list[str] = []
    for para in rest.split("\n\n"):
        if len(para) <= avail:
            atomic_paras.append(para)
        else:
            p_idx = 0
            while p_idx < len(para):
                p_end = min(p_idx + avail, len(para))
                if p_end < len(para):
                    nl = para.rfind("\n", p_idx + avail // 2, p_end)
                    if nl != -1 and nl > p_idx:
                        p_end = nl
                atomic_paras.append(para[p_idx:p_end])
                p_idx = p_end + (1 if p_end < len(para) and para[p_end : p_end + 1] == "\n" else 0)

    raw_chunks: list[list[str]] = []
    cur_chunk: list[str] = []
    cur_len = 0
    for ap in atomic_paras:
        sep = 2 if cur_chunk else 0
        if cur_chunk and cur_len + sep + len(ap) > avail:
            raw_chunks.append(cur_chunk)
            cur_chunk = [ap]
            cur_len = len(ap)
        else:
            cur_chunk.append(ap)
            cur_len += sep + len(ap)
    if cur_chunk:
        raw_chunks.append(cur_chunk)

    pieces: list[tuple[str, str]] = []
    for part_no, chunk_items in enumerate(raw_chunks, 1):
        part_name = fname.replace(".txt", f".part{part_no:02d}.txt")
        part_body = f"{prov_hdr}\n[PART {part_no:02d}]\n\n" + "\n\n".join(chunk_items) + "\n"
        if len(part_body) > max_chars:
            # Final hard clamp safety net
            overflow = len(part_body) - max_chars
            part_body = part_body[: len(part_body) - overflow - 1] + "\n"
        pieces.append((part_name, part_body))
    return pieces


def prepare_corpus(
    out_dir: Path,
    repo_root: Path,
    transcripts_only: bool = False,
    project_glob: str | None = None,
    primary_session_prefix: str | None = None,
    projects_home: Path | None = None,
    max_batch_chars: int = BATCH_CHARS,
    extra_private_tokens: list[str] | None = None,
) -> dict:
    effective_projects_home = projects_home if projects_home is not None else (Path.home() / ".claude" / "projects")
    default_slug, matched_project_dirs = discover_verified_project_dirs(
        effective_projects_home,
        repo_root,
        project_glob=project_glob,
    )
    protected_inputs = [effective_projects_home, *matched_project_dirs]
    assert_external_out_dir(out_dir, repo_root, protected_inputs=protected_inputs, require_empty_or_new=True)

    docs_dir = out_dir / "docs"
    batches_root = out_dir / "batches"
    docs_dir.mkdir(parents=True, exist_ok=True)
    batches_root.mkdir(parents=True, exist_ok=True)

    private_tokens = discover_private_tokens(extra_private_tokens)
    staged_docs: list[tuple[str, str]] = []

    if not transcripts_only:
        # 1. L1 active topical raws/01..NN (parse frontmatter on LF-normalized text prior to redaction)
        for p in sorted((repo_root / "raws").glob("[0-9][0-9]-*.md")):
            raw_txt = read_lf(p)
            fm, _ = parse_frontmatter(raw_txt)
            rid = (fm or {}).get("id", p.stem[:6]).strip("\"'")
            raw_as_of = extract_doc_as_of(raw_txt, p, fm=fm)
            txt = sanitize_text(raw_txt, private_tokens)
            hdr = f"[SOURCE: {rid} | file: raws/{p.name} | tier: L1-PRIMARY-RAW | as-of: {raw_as_of}]"
            staged_docs.append((f"01_l1_{p.stem}.txt", f"{hdr}\n\n{txt}\n"))

        # 2. L0 canonical interface digest (`CM1`: complete L0 contracts across kernels, templates, board, hooks, DSH)
        l0_rels = [
            "plugins/ideo-scrum/commands/master.md",
            "plugins/ideo-scrum/commands/developer.md",
            "plugins/ideo-scrum/commands/supporter.md",
            "plugins/ideo-scrum/agents/stakeholder.md",
            "plugins/ideo-scrum/template/product-backlog-template.md",
            "plugins/ideo-scrum/template/sprint-backlog-template.md",
            "plugins/ideo-scrum/template/ideo-backlog-template.md",
            "plugins/ideo-scrum/board/scrum-board-template.html",
            "plugins/ideo-scrum/hooks/commitments.sh",
            "plugins/ideo-scrum/skills/ideo-kernel/SKILL.md",
            "plugins/ideo-scrum/skills/sprint-kernel/SKILL.md",
            "plugins/ideo-scrum/skills/scrum-kernel/SKILL.md",
            "dsh/index.js",
            "dsh/commitments.js",
        ]
        l0_parts: list[str] = []
        l0_dates: list[str] = []
        for rel in l0_rels:
            fp = repo_root / rel
            if fp.is_file():
                l0_raw = read_lf(fp)
                l0_dates.append(extract_doc_as_of(l0_raw, fp))
                l0_parts.append(f"==== FILE: {rel} ====\n{sanitize_text(l0_raw, private_tokens)}")
        l0_as_of = max(l0_dates) if l0_dates else datetime.datetime.now(tz=datetime.timezone.utc).strftime("%Y-%m-%d")
        hdr_l0 = (
            f"[SOURCE: L0-CORE | tier: L0-READONLY-BOUNDARY | as-of: {l0_as_of} | "
            "note: Wiki must align with L0 without contradicting it or copying CC BY-NC-SA d.school text]"
        )
        staged_docs.append(("02_l0_core_contracts.txt", hdr_l0 + "\n\n" + "\n\n".join(l0_parts) + "\n"))

        # 3. L2 post-v0.8 Sprint history: stage legacy archive files if present, else retained sprint-NN-* Git tags + git log --all committed history fallback
        sprint_entries: list[tuple[int, str, Path]] = []
        sprint_dir = repo_root / TOK_SPRINT_DIR
        if sprint_dir.is_dir():
            for sp in sprint_dir.glob("sprint-[0-9]*-*.md"):
                m_num = re.match(r"^sprint-(\d+)-", sp.name)
                if m_num and int(m_num.group(1)) >= 28:
                    sprint_entries.append((int(m_num.group(1)), m_num.group(1), sp))
        sprint_entries.sort(key=lambda item: (item[0], item[2].name))

        for _, nn_str, sp in sprint_entries:
            sp_raw = read_lf(sp)
            sp_as_of = extract_doc_as_of(sp_raw, sp)
            sp_hdr = f"[SOURCE: S{nn_str} | file: {TOK_SPRINT_ARCHIVE}{sp.name} | tier: L2-SPRINT-ARCHIVE | as-of: {sp_as_of}]"
            staged_docs.append((
                f"03_l2_s{nn_str}_{sp.stem}.txt",
                f"{sp_hdr}\n\n{sanitize_text(sp_raw, private_tokens)}\n",
            ))

        if not sprint_entries and (repo_root / ".git").exists():
            tagged_nns: set[str] = set()
            merged_rows: list[tuple[int, str, str]] = []
            tag_dates: list[str] = []
            tag_res = subprocess.run(
                [
                    "git",
                    "-C",
                    str(repo_root),
                    "tag",
                    "-l",
                    "sprint-[0-9]*-*",
                    "--sort=version:refname",
                    "--format=%(refname:short)\t%(creatordate:short)\t%(contents:subject)",
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                check=False,
            )
            if tag_res.returncode == 0:
                for ln in tag_res.stdout.splitlines():
                    parts = ln.split("\t", 2)
                    tname = parts[0].strip()
                    m_num = re.match(r"^sprint-(\d{2,})-", tname)
                    if not m_num or int(m_num.group(1)) < 28:
                        continue
                    nn_str = m_num.group(1)
                    tagged_nns.add(nn_str)
                    tdate = parts[1].strip() if len(parts) > 1 else ""
                    tsubj = parts[2].strip() if len(parts) > 2 else ""
                    if ISO_DATE_RE.match(tdate):
                        tag_dates.append(tdate)
                    merged_rows.append(
                        (
                            int(nn_str),
                            tname,
                            f"- S{nn_str} | {tname} | {tdate or 'n/a'} | {sanitize_text(tsubj, private_tokens)}",
                        )
                    )
            hist_res = subprocess.run(
                [
                    "git",
                    "-C",
                    str(repo_root),
                    "-c",
                    "core.quotepath=false",
                    "log",
                    "--all",
                    "--format=__COMMIT__\t%h\t%cs\t%s",
                    "--name-only",
                    "--",
                    "scrum",
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                check=False,
            )
            if hist_res.returncode == 0:
                cur_sha, cur_date, cur_subj = "", "", ""
                untagged_seen: set[str] = set()
                for ln in hist_res.stdout.splitlines():
                    if ln.startswith("__COMMIT__\t"):
                        cparts = ln.split("\t", 3)
                        cur_sha = cparts[1].strip() if len(cparts) > 1 else ""
                        cur_date = cparts[2].strip() if len(cparts) > 2 else ""
                        cur_subj = cparts[3].strip() if len(cparts) > 3 else ""
                        continue
                    m_hist = re.match(r"^scrum/(sprint-(\d{2,})-[^/]+)/SprintBacklog\.md$", ln.strip())
                    if not m_hist:
                        continue
                    folder_name, nn_str = m_hist.group(1), m_hist.group(2)
                    if int(nn_str) < 28 or nn_str in tagged_nns or nn_str in untagged_seen:
                        continue
                    untagged_seen.add(nn_str)
                    if ISO_DATE_RE.match(cur_date):
                        tag_dates.append(cur_date)
                    merged_rows.append(
                        (
                            int(nn_str),
                            folder_name,
                            f"- S{nn_str} | {folder_name} (commit {cur_sha or 'git'}) | {cur_date or 'n/a'} | {sanitize_text(cur_subj, private_tokens)}",
                        )
                    )
            if merged_rows:
                merged_rows.sort(key=lambda item: (item[0], item[1]))
                tag_lines = [row[2] for row in merged_rows]
                tags_as_of = max(tag_dates) if tag_dates else datetime.datetime.now(tz=datetime.timezone.utc).strftime("%Y-%m-%d")
                tags_hdr = f"[SOURCE: L2-SPRINT-TAGS | tier: L2-GIT-TAGS | as-of: {tags_as_of}]"
                staged_docs.append(("03_l2_sprint_tags.txt", tags_hdr + "\n\n" + "\n".join(tag_lines) + "\n"))

        pb_p = repo_root / "scrum" / "ProductBacklog.md"
        en_p = repo_root / "docs" / "ExpertNotes.md"
        ctx_parts: list[str] = []
        ctx_dates: list[str] = []
        if pb_p.is_file():
            pb_raw = read_lf(pb_p)
            ctx_dates.append(extract_doc_as_of(pb_raw, pb_p))
            pb_lines = pb_raw.splitlines()[:135]
            ctx_parts.append(
                "==== scrum/ProductBacklog.md (sections 1-3) ====\n" + sanitize_text("\n".join(pb_lines), private_tokens)
            )
        if en_p.is_file():
            en_raw = read_lf(en_p)
            ctx_dates.append(extract_doc_as_of(en_raw, en_p))
            ctx_parts.append(
                "==== docs/ExpertNotes.md (early voice-of-customer; note pre-v0.8 Design Sprint terms inside were later retired in S28/RAW-01..07) ====\n"
                + sanitize_text(en_raw, private_tokens)
            )
        if ctx_parts:
            ctx_as_of = max(ctx_dates)
            staged_docs.append((
                "04_l2_product_context_and_expert_notes.txt",
                f"[SOURCE: L2-CONTEXT | tier: L2-HISTORY | as-of: {ctx_as_of}]\n\n" + "\n\n".join(ctx_parts) + "\n",
            ))

    # 4. Post-v0.8 (Sprint 28+) Master & Developer JSONL transcripts (`CB2`, `CB3`, `CB4`, `CM2`)
    seen_turn_hashes: set[str] = set()
    transcript_count = 0
    if matched_project_dirs:
        candidates: list[Path] = []
        for pdir in matched_project_dirs:
            for jf in sorted(pdir.glob("*.jsonl")):
                mtime_utc = datetime.datetime.fromtimestamp(jf.stat().st_mtime, tz=datetime.timezone.utc)
                if mtime_utc >= SPRINT_28_CUTOFF_UTC:
                    candidates.append(jf)

        def _candidate_sort_key(jf: Path) -> tuple[int, int, int, str]:
            pin_rank = 0 if (primary_session_prefix and jf.name.startswith(primary_session_prefix)) else 1
            root_dir_rank = 0 if jf.parent.name == default_slug else 1
            try:
                neg_size = -jf.stat().st_size
            except OSError:
                neg_size = 0
            return (pin_rank, root_dir_rank, neg_size, jf.name)

        candidates.sort(key=_candidate_sort_key)

        raw_nums = sorted(
            m.group(1)
            for p in (repo_root / "raws").glob("[0-9][0-9]-*.md")
            if (m := re.match(r"^(\d{2})-", p.name))
        )
        raw_span = f"RAW-{raw_nums[0]}..{raw_nums[-1]}" if len(raw_nums) >= 2 else (f"RAW-{raw_nums[0]}" if raw_nums else "RAW-01+")

        for jf in candidates:
            opaque_id = hashlib.sha256(f"{jf.parent.name}/{jf.name}".encode("utf-8")).hexdigest()[:10]
            session_records: list[tuple[str, str, str, list[str]]] = []
            session_local_seen: set[str] = set()
            first_ts = last_ts = title = ""
            valid_msg_count = 0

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
                        title = str(obj.get("customTitle"))
                        continue
                    if t not in ("user", "assistant"):
                        continue

                    ts = str(obj.get("timestamp") or "").strip()
                    turn_dt = parse_iso_utc(ts)
                    if turn_dt is None or turn_dt < SPRINT_28_CUTOFF_UTC:
                        continue

                    content = (obj.get("message") or {}).get("content")
                    texts: list[str] = []
                    if isinstance(content, str):
                        texts.append(content)
                    elif isinstance(content, list):
                        for blk in content:
                            if isinstance(blk, dict) and blk.get("type") == "text":
                                texts.append(str(blk.get("text") or ""))

                    # `CM2`: strip outermost host XML blocks BEFORE redaction, length check, and speaker attribution
                    stripped_raw = strip_host_xml_blocks("\n".join(texts))
                    cleaned = sanitize_text(stripped_raw, private_tokens)
                    if len(cleaned) < 8:
                        continue

                    valid_msg_count += 1
                    if not first_ts:
                        first_ts = ts
                    last_ts = ts

                    # `CB4`: full high-precision timestamp + full un-truncated content SHA-256
                    dedup_key = hashlib.sha256(f"{ts}|{t}|{cleaned}".encode("utf-8")).hexdigest()
                    if dedup_key in session_local_seen:
                        continue
                    session_local_seen.add(dedup_key)

                    speaker = "PO_OR_PEER" if t == "user" else "ROLE_AGENT"
                    chunks = split_long_turn_lossless(cleaned, TURN_CHUNK_CHARS)
                    session_records.append((dedup_key, ts, speaker, chunks))

            # `CB4`: qualify session BEFORE updating shared `seen_turn_hashes` so short parents never poison forks
            if valid_msg_count < 12 or not session_records:
                continue

            turns: list[str] = []
            for dedup_key, ts, speaker, chunks in session_records:
                if dedup_key in seen_turn_hashes:
                    continue
                if len(chunks) == 1:
                    turns.append(f"### [{ts[:19]}] {speaker}\n{chunks[0]}")
                else:
                    total_parts = len(chunks)
                    for p_idx, ch_text in enumerate(chunks, 1):
                        turns.append(f"### [{ts[:19]}] {speaker} [part {p_idx}/{total_parts}]\n{ch_text}")

            seen_turn_hashes.update(rec[0] for rec in session_records)
            if not turns:
                continue

            transcript_count += 1
            safe_title = sanitize_text(title or f"session-{opaque_id}", private_tokens).replace("\n", " ")[:80]
            if not safe_title:
                safe_title = f"session-{opaque_id}"
            as_of = last_ts[:10] if ISO_DATE_RE.match(last_ts[:10]) else datetime.datetime.now(tz=datetime.timezone.utc).strftime("%Y-%m-%d")
            hdr = (
                f"[SOURCE: TRANSCRIPT-{transcript_count:02d} | session_role: {safe_title} | "
                f"window: {first_ts[:16]}..{last_ts[:16]} | tier: L1-DIALOGUE-TRANSCRIPT | as-of: {as_of} | "
                f"authority_note: Later {raw_span} decisions override earlier exploratory remarks]"
            )
            # `CB3`: opaque filename with zero machine path or username leakage
            staged_docs.append((f"10_tr_{transcript_count:02d}_{opaque_id}.txt", hdr + "\n\n" + "\n\n".join(turns) + "\n"))

    # Write individual normalized docs & slice >max_batch_chars into strict `<= max_batch_chars` parts (`CB5`)
    pieces: list[tuple[str, str]] = []
    for fname, body in staged_docs:
        write_lf(docs_dir / fname, body)
        doc_pieces = slice_document_to_pieces(fname, body, max_chars=max_batch_chars)
        for pname, ptext in doc_pieces:
            if len(ptext) > max_batch_chars:
                raise AssertionError(f"piece '{pname}' length {len(ptext)} exceeded {max_batch_chars}")
            pieces.append((pname, ptext))

    # Pack pieces greedily into batch-01..batch-NN (`<= max_batch_chars` per batch)
    batches: list[list[tuple[str, str]]] = []
    cur_batch: list[tuple[str, str]] = []
    cur_batch_chars = 0
    for pname, ptext in pieces:
        if cur_batch and cur_batch_chars + len(ptext) > max_batch_chars:
            batches.append(cur_batch)
            cur_batch = []
            cur_batch_chars = 0
        cur_batch.append((pname, ptext))
        cur_batch_chars += len(ptext)
    if cur_batch:
        batches.append(cur_batch)

    batch_manifest: list[dict] = []
    for idx, b_items in enumerate(batches, 1):
        b_rel = f"batches/batch-{idx:02d}"
        b_dir = batches_root / f"batch-{idx:02d}"
        b_dir.mkdir(parents=True, exist_ok=True)
        for pname, ptext in b_items:
            write_lf(b_dir / pname, ptext)
        batch_manifest.append({
            "batch": f"batch-{idx:02d}",
            "path": b_rel,
            "files": [pname for pname, _ in b_items],
            "chars": sum(len(pt) for _, pt in b_items),
        })

    # `CB3`: relative paths only in manifest.json (never leak absolute local machine paths)
    summary = {
        "out_dir": ".",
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
    (base / "plugins" / "ideo-scrum" / "commands").mkdir(parents=True)
    (base / "plugins" / "ideo-scrum" / "template").mkdir(parents=True)
    (base / "plugins" / "ideo-scrum" / "board").mkdir(parents=True)
    wiki = base / "plugins" / "ideo-scrum-wiki" / "skills" / "wiki"
    for d in ("roles", "artifacts", "workflows", "architecture"):
        (wiki / d).mkdir(parents=True)

    write_lf(
        base / "package.json",
        json.dumps({"name": "demo", "files": ["plugins/ideo-scrum/skills/", "plugins/ideo-scrum-wiki/skills/"]}) + "\n",
    )
    write_lf(base / "README.md", "# Demo Repo\n\nActive logs under scrum/.\n")
    write_lf(base / "ATTRIBUTION.md", "\n".join(CANONICAL_SOURCES.values()) + "\n")
    write_lf(base / "plugins" / "ideo-scrum" / "commands" / "master.md", "# Master\nPure canonical L0.\n")
    write_lf(
        base / "plugins" / "ideo-scrum" / "board" / "scrum-board-template.html",
        "<!doctype html><html><body><div id='app'></div></body></html>\n",
    )
    write_lf(
        base / "plugins" / "ideo-scrum" / "template" / "product-backlog-template.md",
        "# Product Backlog — <Product>\n\n## 3. Product Backlog Items\n\n### <ID>: <Title>\n\n- **Status**: <status>\n- **Size**: <S / M / L>\n- **Place**: <where>\n- **User story**: <story>\n- **Refinement**: <notes>\n",
    )
    write_lf(
        base / "plugins" / "ideo-scrum" / "template" / "sprint-backlog-template.md",
        "# Sprint\n\n## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n\nGate (How → Increment): <Pending>\n\n## 4. Increment\n\nGate (Increment → Test): <Pending>\n\n## 5. Test\n",
    )
    write_lf(
        base / "plugins" / "ideo-scrum" / "template" / "ideo-backlog-template.md",
        "# IDEO\n\n## 3. Ideate\n\n### Proposal\n\nGate (Ideate → <Next mode or Close>): <Pending>\n\n## 4. Prototype\n\nGate (Prototype → <Next mode or Close>): <Pending>\n\n## 5. Test\n",
    )
    write_lf(base / "raws" / "_schema.md", "# Schema\n")
    write_lf(
        base / "raws" / "_log.md",
        "## [2026-12-12T15:50:00+08:00[Asia/Shanghai]] compile | Baseline fixture compile\n",
    )
    write_lf(
        base / "raws" / "01-core.md",
        '---\nid: RAW-01\ncaptured_at: "2026-12-11T10:00:00+08:00"\nstatus: active-raw\n---\n\n# Raw 01\n\n## 1. Core\n\n### 1.1 Rule\nText.\n',
    )
    write_lf(
        base / "raws" / "08-delta.md",
        '---\nid: RAW-08\ncaptured_at: "2026-12-12T15:50:00+08:00"\nstatus: active-raw\n---\n\n# Raw 08\n\n## 1. Gates\n\n### 1.1 Five Gates\nText.\n',
    )
    write_lf(
        base / "raws" / "09-polish.md",
        '---\nid: RAW-09\ncaptured_at: "2026-12-13T01:50:00+08:00"\nstatus: active-raw\n---\n\n# Raw 09\n\n## 1. Polish\n\n### 1.1 Slice How\nText.\n\n### 1.3 Slim Entry\nText.\n',
    )
    write_lf(
        base / "raws" / "10-board-sync.md",
        '---\nid: RAW-10\ncaptured_at: "2026-12-13T18:15:00+08:00"\nstatus: active-raw\n---\n\n# Raw 10\n\n## 1. Sync\n\n### 1.1 Chunked PB\nText.\n\n### 1.2 Archive Index\nText.\n\n### 1.3 Board Sync\nText.\n',
    )
    write_lf(
        base / "raws" / "11-retire-archives.md",
        '---\nid: RAW-11\ncaptured_at: "2026-12-14T20:47:46+08:00"\nstatus: active-raw\n---\n\n# Raw 11\n\n## 1. Retire Archives\n\n### 1.1 Direct Delete\nText.\n\n### 1.2 Keep Tags\nText.\n',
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

    domain_titles = {
        "roles": "## Roles & Authority",
        "artifacts": "## Artifacts & Workspace",
        "workflows": "## Workflows & Gates",
        "architecture": "## Architecture & Departures",
    }
    grouped_idx: dict[str, list[str]] = {k: [] for k in domain_titles}

    sk_lines = [
        "---",
        "name: wiki",
        'description: "Use when working as an ideo-scrum role to follow compiled Knowledge Wiki conventions."',
        "---",
        "",
        "# IDEO-Scrum Knowledge Wiki",
        "",
        "Read `_index.md` for the complete topic catalog, then open the matching `<domain>/<slug>.md` node. Note: `IDEO_SCRUM_RULES=off` is only a headless test override.",
        "",
        "```mermaid",
        "flowchart TD",
        '    S3["3. How: | Done | Slice | Actionable Plan |"] --> S4["4. Increment"]',
        '    S4 -- "Gate (Increment -> Test)" --> S5["5. Test"]',
        "```",
        "",
    ]

    for dom, slug in specs:
        rel = f"{dom}/{slug}.md"
        grouped_idx[dom].append(f"- [[{slug}]] (`{rel}`) — covers {slug}.")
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
                "- Only the Product Owner must be human, pairing with [[" + peer_slug + "]]. [RAW-01#1.1, SGEP-2026.1]",
                "",
                "## Related nodes",
                "",
                f"- [[{peer_slug}]] (`{peer_dom}/{peer_slug}.md`)",
                "",
            ])
        else:
            hist = (
                " (was 4 gates with no gate before Test until 2026-12-12)"
                if slug == "stage-gates"
                else ""
            )
            mermaid_extra = (
                [
                    "```mermaid",
                    "flowchart TD",
                    '    INC["4. Increment"] --> G4{"Gate (Increment -> Test)"} --> TST["5. Test"]',
                    "```",
                    "",
                ]
                if slug == "stage-gates"
                else []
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
                *mermaid_extra,
                "## Rules",
                "",
                f"- Rule one for {slug}{hist}{leg_ignore} linking [[{peer_slug}]]. [RAW-01#1.1, RAW-08#1.1]",
                f"- Rule two for {slug} verified in archive. [S36]",
                f"- Rule three for {slug} aligned with Scrum Guide. [SG2020]",
                "",
                "## Related nodes",
                "",
                f"- [[{peer_slug}]] (`{peer_dom}/{peer_slug}.md`)",
                "",
            ])
        write_lf(wiki / dom / f"{slug}.md", body)

    idx_lines = [
        "# Knowledge Wiki Index",
        "",
        "## Where to start",
        "",
        "- Start at [[five-roles]] (`roles/five-roles.md`) or [[stage-gates]] (`workflows/stage-gates.md`).",
        "",
    ]
    for dom in ("roles", "artifacts", "workflows", "architecture"):
        idx_lines.append(domain_titles[dom])
        idx_lines.append("")
        idx_lines.extend(grouped_idx[dom])
        idx_lines.append("")

    write_lf(wiki / "_index.md", "\n".join(idx_lines).rstrip() + "\n")
    write_lf(wiki / "SKILL.md", "\n".join(sk_lines).rstrip() + "\n")

    # Initialize minimal git repo + annotated sprint-36-demo tag so S28+ provenance resolves without legacy archive dir
    subprocess.run(["git", "-C", str(base), "init", "-q"], capture_output=True, check=True)
    subprocess.run(["git", "-C", str(base), "add", "-A"], capture_output=True, check=True)
    subprocess.run(
        [
            "git",
            "-C",
            str(base),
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
            "fixture init",
        ],
        capture_output=True,
        check=True,
    )
    subprocess.run(
        [
            "git",
            "-C",
            str(base),
            "-c",
            "user.name=selftest",
            "-c",
            "user.email=selftest@example.invalid",
            "-c",
            "tag.gpgsign=false",
            "tag",
            "-a",
            "sprint-36-demo",
            "-m",
            "Sprint 36 demo",
        ],
        capture_output=True,
        check=True,
    )
    # Clear Windows read-only bits on .git/objects so copytree clones and TemporaryDirectory clean up cleanly
    for gp in (base / ".git").rglob("*"):
        try:
            os.chmod(gp, 0o700 if gp.is_dir() else 0o600)
        except OSError:
            pass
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
        # 5b. CM6: Node present in `## Where to start` but missing from its `## <Domain>` catalog section
        expect_fail(
            "cm6_missing_from_domain_section_despite_where_to_start",
            lambda d: write_lf(
                w(d) / "_index.md",
                read_lf(w(d) / "_index.md").replace("- [[five-roles]] (`roles/five-roles.md`) — covers five-roles.\n", ""),
            ),
            "not_indexed",
        )
        # 5c. CL4: `indexed_missing` when _index.md references a non-existent slug
        expect_fail(
            "cl4_indexed_missing",
            lambda d: write_lf(
                w(d) / "_index.md",
                read_lf(w(d) / "_index.md") + "- [[missing-catalog-slug]] (`roles/five-roles.md`) — dead.\n",
            ),
            "indexed_missing",
        )
        # 5d. CL4: `bad_slugs` when a node filename breaks lowercase kebab-case
        expect_fail(
            "cl4_bad_slug_filename",
            lambda d: write_lf(
                w(d) / "roles" / "Bad_Slug.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("name: five-roles", "name: Bad_Slug"),
            ),
            "bad_slugs",
        )
        # 5e. CL4: `split_aliases` when legal suffix `Inc.` appears as a standalone split alias
        expect_fail(
            "cl4_split_aliases",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace('"five-roles-rule"', '"Inc."'),
            ),
            "split_aliases",
        )
        # 5f. CL3: Bare unquoted YAML inline alias and block-list bare alias both fail schema check
        expect_fail(
            "cl3_bare_inline_alias",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace('aliases: ["five-roles-rule"]', "aliases: [five-roles-rule]"),
            ),
            "aliases must be a non-empty list of double-quoted strings",
        )
        expect_fail(
            "cl3_bare_block_alias",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace(
                    'aliases: ["five-roles-rule"]',
                    "aliases:\n  - five-roles-rule",
                ),
            ),
            "aliases must be a non-empty list of double-quoted strings",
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
                read_lf(w(d) / "roles" / "five-roles.md").replace("[RAW-01#1.1", "[RAW-99#1.1"),
            ),
            ["unknown raw source 'RAW-99'", "skills/wiki/roles/five-roles.md:13:"],
        )
        # 9. Non-existent section RAW-01#9.9
        expect_fail(
            "missing_raw_section",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("[RAW-01#1.1", "[RAW-01#9.9"),
            ),
            "unknown section '9.9' in RAW-01",
        )
        # 10. Missing line-level provenance on `-`, `+`, and indented sub-bullet (`CM4`)
        expect_fail(
            "untagged_fact_bullet",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("## Related nodes", "- Uncited claim.\n\n## Related nodes"),
            ),
            ["lacks trailing compact provenance", "skills/wiki/roles/five-roles.md:17:"],
        )
        expect_fail(
            "cm4_plus_bullet_untagged",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("## Related nodes", "+ Plus bullet uncited.\n\n## Related nodes"),
            ),
            "lacks trailing compact provenance",
        )
        expect_fail(
            "cm4_indented_subbullet_untagged",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("## Related nodes", "  - Indented subbullet uncited.\n\n## Related nodes"),
            ),
            "lacks trailing compact provenance",
        )
        # 10b. CM5: departures.md deleting BOTH `> Source:` and `> License:` must fail
        expect_fail(
            "cm5_departures_missing_both_headers",
            lambda d: write_lf(
                w(d) / "architecture" / "departures.md",
                read_lf(w(d) / "architecture" / "departures.md")
                .replace("> Source: Scrum Guide Expansion Pack v2026.1\n", "")
                .replace("> License: CC BY-SA 4.0\n", ""),
            ),
            "departures.md quotes SGEP verbatim and must carry both '> Source:' and '> License:'",
        )
        # 11. Superseded 4-Gate / digit `4 gates with no gate before Test` + Mermaid/template gate checks (`CM3`)
        expect_fail(
            "superseded_4gate_regression",
            lambda d: write_lf(
                w(d) / "workflows" / "stage-gates.md",
                read_lf(w(d) / "workflows" / "stage-gates.md").replace(
                    "## Related nodes",
                    "- Sprint logs carry 4 gates with no gate before Test. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded 4-Gate",
        )
        expect_fail(
            "cm3_missing_mermaid_gate_in_stage_gates",
            lambda d: write_lf(
                w(d) / "workflows" / "stage-gates.md",
                read_lf(w(d) / "workflows" / "stage-gates.md").replace(
                    'G4{"Gate (Increment -> Test)"}',
                    'G4{"Ungated Handoff"}',
                ),
            ),
            "Mermaid flowchart must include explicit 'Gate (Increment -> Test)'",
        )
        expect_fail(
            "cm3_missing_template_pre_test_gate",
            lambda d: write_lf(
                d / "plugins" / "ideo-scrum" / "template" / "sprint-backlog-template.md",
                "# Sprint\n\n## 4. Increment\n\n## 5. Test\n",
            ),
            "sprint-backlog-template.md: missing 'Gate (Increment → Test)'",
        )
        # 12. Superseded blanket Workflow ban regression
        expect_fail(
            "superseded_workflow_ban",
            lambda d: write_lf(
                w(d) / "roles" / "context-protection.md",
                read_lf(w(d) / "roles" / "context-protection.md").replace(
                    "## Related nodes",
                    "- Always forbid unrequested multi-agent Workflow runs on briefs. [RAW-01#1.1]\n\n## Related nodes",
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
        # 15a–15h. CB3: Private token (ASCII + CJK-adjacent), Windows backslash, non-ASCII slash, MSYS /[a-z]/..., UNC, POSIX, file:///, github_pat_
        expect_fail(
            "private_sibling_repo_leak",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("Rule two", f"Learned in {fake_priv} repository"),
            ),
            "private username or sibling repository name leaked",
        )
        expect_fail(
            "cb3_cjk_adjacent_private_token_leak",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("Rule two", f"经验来自{fake_priv}项目的复盘"),
            ),
            "private username or sibling repository name leaked",
        )
        expect_fail(
            "local_win_backslash_path_leak",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("Rule two", r"Stored at C:\Users\alice\repo"),
            ),
            "local filesystem path leaked",
        )
        expect_fail(
            "cb3_nonascii_win_slash_path_leak",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("Rule two", "Stored at D:/资料/review.md"),
            ),
            "local filesystem path leaked",
        )
        expect_fail(
            "cb3_msys_drive_path_leak",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("Rule two", "Stored at /s/project-example/notes.md"),
            ),
            "local filesystem path leaked",
        )
        expect_fail(
            "cb3_unc_share_path_leak",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("Rule two", r"Stored at \\fileserver\teamshare\notes.md"),
            ),
            "local filesystem path leaked",
        )
        expect_fail(
            "local_posix_home_path_leak",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("Rule two", "Stored at /home/alice/repo"),
            ),
            "local filesystem path leaked",
        )
        expect_fail(
            "local_file_uri_path_leak",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("Rule two", "Opened file:///C:/Users/alice/repo in browser"),
            ),
            "local filesystem path leaked",
        )
        expect_fail(
            "cb3_github_pat_token_leak",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace(
                    "Rule two",
                    "Token " + "github_pat_" + "11ABCDEF0123456789_secretTokenValue",
                ),
            ),
            "credential, token, or email leaked",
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
        # 17. Legacy flat directory leftover
        expect_fail(
            "legacy_flat_dir",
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

        # 20. CB1 + B2: Ancestor guard, non-empty --out-dir preservation, transcript-input overlap guard, & broken worktree fail-closed
        cases_run += 1
        shutil.copytree(base, tmp_path / "b2_guard" / "nested_repo")
        b2_repo = tmp_path / "b2_guard" / "nested_repo"
        fake_projects_home = tmp_path / "fake_claude_projects"
        fake_projects_home.mkdir()
        for bad_target in (
            git_arena,
            b2_repo.parent,
            Path(b2_repo.resolve().anchor),
            fake_projects_home,
            fake_projects_home / "sub",
            fake_projects_home.parent,
        ):
            try:
                assert_external_out_dir(
                    bad_target,
                    wt_repo if bad_target == git_arena else b2_repo,
                    protected_inputs=[fake_projects_home],
                )
                failures.append(f"CB1/B2 guard failed to reject '{bad_target}'")
            except ValueError:
                pass

        # Non-empty --out-dir must be rejected WITHOUT deleting its existing file
        nonempty_out = tmp_path / "nonempty_out"
        nonempty_out.mkdir()
        precious = nonempty_out / "keep.txt"
        write_lf(precious, "do not delete\n")
        try:
            prepare_corpus(nonempty_out, b2_repo, projects_home=fake_projects_home)
            failures.append("CB1 prepare_corpus failed to reject non-empty --out-dir")
        except ValueError:
            if not precious.is_file():
                failures.append("CB1 non-empty --out-dir lost existing file!")

        # Broken linked worktree (.git file pointing nowhere) MUST fail closed
        broken_wt = tmp_path / "broken_wt"
        shutil.copytree(base, broken_wt)
        if (broken_wt / ".git").is_dir():
            shutil.rmtree(broken_wt / ".git")
        write_lf(broken_wt / ".git", "gitdir: /nonexistent_broken_worktree_gitdir\n")
        try:
            assert_external_out_dir(tmp_path / "fresh_out_for_broken_wt", broken_wt)
            failures.append("CB1 broken linked worktree (.git file) failed to fail-closed")
        except ValueError:
            pass

        # 21. B3 + CB5 + CM15: CRLF raws/01-*.md ID parse, per-archive headers, dynamic as-of, and strict <= max_batch_chars slicing
        cases_run += 1
        crlf_repo = tmp_path / "b3_crlf_repo"
        shutil.copytree(base, crlf_repo)
        (crlf_repo / "raws" / "01-core.md").write_bytes(
            (crlf_repo / "raws" / "01-core.md").read_bytes().replace(b"\n", b"\r\n")
        )
        # First verify tag-only staging when legacy archive dir is absent (RAW-11)
        tag_corpus_out = tmp_path / "raw11_tag_corpus"
        prepare_corpus(tag_corpus_out, crlf_repo, projects_home=fake_projects_home, max_batch_chars=2400)
        staged_tags = read_lf(tag_corpus_out / "docs" / "03_l2_sprint_tags.txt")
        if "[SOURCE: L2-SPRINT-TAGS |" not in staged_tags or "sprint-36-demo" not in staged_tags:
            failures.append(f"RAW-11 tag-only corpus staging missing sprint-36-demo: {staged_tags[:160]}")
        # Add legacy S29/S36 archives with an oversized single-paragraph archive to test CB5 + CM15 backward-compat slicing
        giant_para = "A" * 5500
        (crlf_repo / TOK_SPRINT_DIR).mkdir(parents=True, exist_ok=True)
        write_lf(crlf_repo / TOK_SPRINT_DIR / "sprint-29-early.md", f"# S29 (2026-12-09)\n\n{giant_para}\n")
        write_lf(crlf_repo / TOK_SPRINT_DIR / "sprint-36-demo.md", "# S36 (2026-12-12)\n")
        ext_corpus_out = tmp_path / "b3_external_corpus"
        summary_b3 = prepare_corpus(
            ext_corpus_out,
            crlf_repo,
            projects_home=fake_projects_home,
            max_batch_chars=2400,
        )
        staged_raw01 = read_lf(ext_corpus_out / "docs" / "01_l1_01-core.txt")
        staged_s29 = read_lf(ext_corpus_out / "docs" / "03_l2_s29_sprint-29-early.txt")
        staged_s36 = read_lf(ext_corpus_out / "docs" / "03_l2_s36_sprint-36-demo.txt")
        if not staged_raw01.startswith("[SOURCE: RAW-01 |") or "as-of: 2026-12-11]" not in staged_raw01.splitlines()[0]:
            failures.append(f"B3/CM15 RAW-01 header wrong: {staged_raw01.splitlines()[0]}")
        if not staged_s29.startswith("[SOURCE: S29 |") or "as-of: 2026-12-09]" not in staged_s29.splitlines()[0]:
            failures.append(f"CB5/CM15 S29 header wrong: {staged_s29.splitlines()[0]}")
        if not staged_s36.startswith("[SOURCE: S36 |") or "as-of: 2026-12-12]" not in staged_s36.splitlines()[0]:
            failures.append(f"CB5/CM15 S36 header wrong: {staged_s36.splitlines()[0]}")
        for b_info in summary_b3["batches"]:
            if b_info["chars"] > 2400 or b_info["path"].startswith("/") or ":" in b_info["path"]:
                failures.append(f"CB5/CB3 batch cap or relative path violated: {b_info}")
            for fn in b_info["files"]:
                p_txt = read_lf(ext_corpus_out / b_info["path"] / fn)
                if len(p_txt) > 2400:
                    failures.append(f"CB5 piece '{fn}' len {len(p_txt)} exceeded 2400")
                if "s29" in fn and not p_txt.startswith("[SOURCE: S29 |"):
                    failures.append(f"CB5 sliced S29 piece lost S29 header: {p_txt.splitlines()[0]}")

        # 22. CB2 + CB3 + CB4 + CM2: Transcript project isolation (`-mirror` excluded), per-turn S28 cutoff,
        # nested `<system-reminder>`, short-parent non-poisoning, 250-char shared prefix non-collision, lossless long turn, & opaque filenames
        cases_run += 1
        tr_projects = tmp_path / "tr_projects"
        main_slug = encode_claude_project_slug(base.resolve())
        p_main = tr_projects / main_slug
        p_wt = tr_projects / f"{main_slug}--claude-worktrees-sprint-30-demo"
        p_mirror = tr_projects / f"{main_slug}-mirror"
        for pd in (p_main, p_wt, p_mirror):
            pd.mkdir(parents=True)

        # Sibling `-mirror` transcript that MUST be ignored (`CB2`)
        mirror_lines = [
            json.dumps({
                "type": "user" if i % 2 == 0 else "assistant",
                "timestamp": f"2026-12-01T10:{i:02d}:00Z",
                "message": {"content": f"MIRROR_LEAK_MARKER turn {i} content text"},
            })
            for i in range(14)
        ]
        write_lf(p_mirror / "mirror-sess.jsonl", "\n".join(mirror_lines) + "\n")

        # Short unqualified parent (<12 turns) in p_main sharing 4 early PO decisions with child fork in p_wt (`CB4`)
        shared_prefix_250 = "Shared opening specification header " * 8  # > 250 chars
        shared_turns = [
            {
                "type": "user" if i % 2 == 0 else "assistant",
                "timestamp": f"2026-12-02T09:0{i}:00.111Z",
                "message": {"content": f"SOLE_PO_DECISION_{i}: keep exact fork history intact."},
            }
            for i in range(4)
        ]
        write_lf(p_main / "short-parent.jsonl", "\n".join(json.dumps(o) for o in shared_turns) + "\n")

        long_mid_marker = "MIDDLE_NEVER_TRIMMED_MARKER_XYZ"
        long_turn_body = ("Opening paragraph. " * 110) + long_mid_marker + (" Closing paragraph." * 110)
        child_objs = [
            # Pre-Sprint-28 turn that MUST be filtered out (`CB2`)
            {
                "type": "user",
                "timestamp": "2026-11-20T08:00:00Z",
                "message": {"content": "PRE_S28_RETIRED_TURN_MUST_NOT_APPEAR in output"},
            },
            # Nested `<system-reminder>` containing `<command-name>` + CJK-adjacent private token + github_pat + UNC + MSYS + non-ASCII slash (`CM2`, `CB3`)
            {
                "type": "user",
                "timestamp": "2026-12-02T09:05:00.222Z",
                "message": {
                    "content": (
                        "<system-reminder> Outer reminder <command-name>/master</command-name> "
                        "REMINDER_TAIL_MUST_BE_STRIPPED </system-reminder>"
                        f"在{fake_priv}里核对 D:/资料/review.md、/s/project-example/notes.md、"
                        r"\\corpserver\share\doc.md 与 github_pat_11ABCDEF0123456789_secretTokenValue"
                    )
                },
            },
            # Two distinct turns sharing >250-char prefix within same second (`CB4`)
            {
                "type": "user",
                "timestamp": "2026-12-02T09:06:00.100Z",
                "message": {"content": shared_prefix_250 + " DISTINCT_TAIL_ALPHA"},
            },
            {
                "type": "user",
                "timestamp": "2026-12-02T09:06:00.200Z",
                "message": {"content": shared_prefix_250 + " DISTINCT_TAIL_BETA"},
            },
            # Oversized >3200-char turn whose middle MUST survive verbatim (`CB4`)
            {
                "type": "assistant",
                "timestamp": "2026-12-02T09:07:00.000Z",
                "message": {"content": long_turn_body},
            },
            *shared_turns,
        ]
        for extra_i in range(6):
            child_objs.append({
                "type": "assistant" if extra_i % 2 == 0 else "user",
                "timestamp": f"2026-12-02T09:1{extra_i}:00.000Z",
                "message": {"content": f"Follow-up discussion turn number {extra_i} with substantive text."},
            })
        write_lf(p_wt / "child-fork.jsonl", "\n".join(json.dumps(o, ensure_ascii=False) for o in child_objs) + "\n")

        tr_out = tmp_path / "tr_sanitized_out"
        tr_sum = prepare_corpus(
            tr_out,
            base,
            transcripts_only=True,
            projects_home=tr_projects,
            extra_private_tokens=[fake_priv],
        )
        tr_files = list((tr_out / "docs").glob("10_tr_*.txt"))
        if tr_sum["transcripts_included"] != 1 or len(tr_files) != 1:
            failures.append(f"CB2/CB4 expected 1 qualifying transcript, got {tr_sum['transcripts_included']}")
        else:
            tr_name = tr_files[0].name
            tr_text = read_lf(tr_files[0])
            manifest_raw = read_lf(tr_out / "manifest.json")
            if "clean" in tr_name.lower() or "worktrees" in tr_name.lower():
                failures.append(f"CB3 transcript filename leaked directory slug: {tr_name}")
            if str(tmp_path.as_posix()) in manifest_raw or str(tmp_path) in manifest_raw:
                failures.append("CB3 manifest.json leaked absolute host path")
            for forbidden_sub in (
                "MIRROR_LEAK_MARKER",
                "PRE_S28_RETIRED_TURN_MUST_NOT_APPEAR",
                "REMINDER_TAIL_MUST_BE_STRIPPED",
                fake_priv,
                "D:/资料/review.md",
                "/s/project-example/notes.md",
                "corpserver",
                "github_pat_",
            ):
                if forbidden_sub in tr_text:
                    failures.append(f"CB2/CB3/CM2 leaked '{forbidden_sub}' into staged transcript")
            for required_sub in (
                "SOLE_PO_DECISION_0",
                "DISTINCT_TAIL_ALPHA",
                "DISTINCT_TAIL_BETA",
                long_mid_marker,
                "<PRIVATE_TOKEN>",
                "<LOCAL_PATH>",
                "<REDACTED_SECRET>",
            ):
                if required_sub not in tr_text:
                    failures.append(f"CB3/CB4 missing expected '{required_sub}' in staged transcript")

        # 23. Inline provenance token missing from frontmatter sources
        expect_fail(
            "inline_source_missing_from_frontmatter",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace(', "SG2020"', ""),
            ),
            "missing from frontmatter sources",
        )
        # 24. Optional inline `(was ... [RAW-99#1.1])` invalid compact provenance token caught by verify_source_token
        expect_fail(
            "inline_was_bad_provenance",
            lambda d: write_lf(
                w(d) / "workflows" / "stage-gates.md",
                read_lf(w(d) / "workflows" / "stage-gates.md").replace(
                    "until 2026-12-12)",
                    "until 2026-12-12, [RAW-99#1.1])",
                ),
            ),
            "unknown raw source 'RAW-99'",
        )
        # 25. Narrowed TEMPORAL_WAS_RE does not swallow post-semicolon active regression inside parentheses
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
        # 26. SKILL.md must route explicitly to `_index.md` outside fences (RAW-09)
        expect_fail(
            "skill_md_missing_index_route",
            lambda d: write_lf(
                w(d) / "SKILL.md",
                read_lf(w(d) / "SKILL.md").replace("`_index.md`", "the catalog"),
            ),
            "SKILL.md: must route to '_index.md'",
        )
        # 27. Dynamic post-v0.8 Sprint tag S39+ + untagged committed S45 resolution + dirty uncommitted S45 & missing S40 rejection
        cases_run += 1
        s39_repo = tmp_path / "s39_future_repo"
        shutil.copytree(base, s39_repo)
        subprocess.run(
            [
                "git",
                "-C",
                str(s39_repo),
                "-c",
                "user.name=selftest",
                "-c",
                "user.email=selftest@example.invalid",
                "-c",
                "tag.gpgsign=false",
                "tag",
                "-a",
                "sprint-39-future",
                "-m",
                "Sprint 39 future",
            ],
            capture_output=True,
            check=True,
        )
        write_lf(
            w(s39_repo) / "roles" / "five-roles.md",
            read_lf(w(s39_repo) / "roles" / "five-roles.md").replace("S36", "S39"),
        )
        r_s39 = check_wiki_repo(s39_repo, extra_private_tokens=[fake_priv])
        if not r_s39["ok"]:
            failures.append(f"S39 dynamic sprint tag unexpectedly failed: {r_s39['errors']}")

        # 27b. Uncommitted dirty working-tree scrum/sprint-45-*/SprintBacklog.md MUST NOT forge S45
        def _plant_dirty_uncommitted_s45(d: Path) -> None:
            (d / "scrum" / "sprint-45-dirty").mkdir(parents=True, exist_ok=True)
            write_lf(d / "scrum" / "sprint-45-dirty" / "SprintBacklog.md", "# Dirty S45\n")
            write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("S36", "S45"),
            )

        expect_fail(
            "dirty_uncommitted_s45_rejected",
            _plant_dirty_uncommitted_s45,
            "sprint tag or record for 'S45' not found",
        )

        # 27c. Committed then closed (deleted without git tag) scrum/sprint-45-*/SprintBacklog.md resolves S45 and stages into 03_l2_sprint_tags.txt
        cases_run += 1
        s45_repo = tmp_path / "s45_untagged_repo"
        shutil.copytree(base, s45_repo)
        (s45_repo / "scrum" / "sprint-45-untagged").mkdir(parents=True, exist_ok=True)
        write_lf(s45_repo / "scrum" / "sprint-45-untagged" / "SprintBacklog.md", "# Sprint 45 untagged\n")
        for git_args in (
            ["add", "scrum/sprint-45-untagged/SprintBacklog.md"],
            ["-c", "user.name=selftest", "-c", "user.email=selftest@example.invalid", "-c", "commit.gpgsign=false", "commit", "-m", "open sprint 45"],
        ):
            subprocess.run(["git", "-C", str(s45_repo), *git_args], capture_output=True, check=True)
        shutil.rmtree(s45_repo / "scrum" / "sprint-45-untagged")
        for git_args in (
            ["add", "-u", "scrum/sprint-45-untagged"],
            ["-c", "user.name=selftest", "-c", "user.email=selftest@example.invalid", "-c", "commit.gpgsign=false", "commit", "-m", "close sprint 45 without tag"],
        ):
            subprocess.run(["git", "-C", str(s45_repo), *git_args], capture_output=True, check=True)
        write_lf(
            w(s45_repo) / "roles" / "five-roles.md",
            read_lf(w(s45_repo) / "roles" / "five-roles.md").replace("S36", "S45"),
        )
        r_s45 = check_wiki_repo(s45_repo, extra_private_tokens=[fake_priv])
        if not r_s45["ok"]:
            failures.append(f"S45 untagged committed sprint unexpectedly failed: {r_s45['errors']}")
        s45_corpus_out = tmp_path / "s45_untagged_corpus"
        prepare_corpus(s45_corpus_out, s45_repo, projects_home=fake_projects_home, max_batch_chars=2400)
        s45_staged = read_lf(s45_corpus_out / "docs" / "03_l2_sprint_tags.txt")
        if "S45 | sprint-45-untagged (commit " not in s45_staged or "sprint-36-demo" not in s45_staged:
            failures.append(f"prepare_corpus missing untagged S45 or tagged S36 in 03_l2_sprint_tags.txt: {s45_staged}")

        expect_fail(
            "missing_future_s40_archive",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("S36", "S40"),
            ),
            "sprint tag or record for 'S40' not found",
        )
        # 28. Unused frontmatter source unreferenced in node body
        expect_fail(
            "unused_frontmatter_source",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace('"SG2020"]', '"SG2020", "Bootleg-2018"]'),
            ),
            "frontmatter source 'Bootleg-2018' is unreferenced in node body",
        )
        # 29. Oversized > 6,144 B SKILL.md rejected under RAW-09 slim entry contract
        expect_fail(
            "oversized_skill_md",
            lambda d: write_lf(
                w(d) / "SKILL.md",
                read_lf(w(d) / "SKILL.md") + ("\n" + ("Oversized SKILL entry padding. " * 220)) + "\n",
            ),
            "oversized",
        )
        # 30. RAW-09 active table-free How regression rejected outside `(was ... until ...)`
        expect_fail(
            "raw09_table_free_how_regression",
            lambda d: write_lf(
                w(d) / "workflows" / "sprint-execution.md",
                read_lf(w(d) / "workflows" / "sprint-execution.md").replace(
                    "## Related nodes",
                    "- Keep How strictly table-free. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded table-free How claim",
        )
        # 31. RAW-09 active `skip reading _index.md` regression rejected
        expect_fail(
            "raw09_skip_index_regression",
            lambda d: write_lf(
                w(d) / "SKILL.md",
                read_lf(w(d) / "SKILL.md") + "\n- Skip reading `_index.md` when loaded.\n",
            ),
            "superseded skip-reading-_index.md instruction",
        )
        # 32. RAW-09 / PBI-148 sprint-backlog-template.md missing 3-column Done | Slice | Actionable Plan table rejected
        expect_fail(
            "raw09_template_missing_slice_table",
            lambda d: write_lf(
                d / "plugins" / "ideo-scrum" / "template" / "sprint-backlog-template.md",
                "# Sprint\n\n## 3. How\n\nGate (How → Increment): <Pending>\n\n## 4. Increment\n\nGate (Increment → Test): <Pending>\n\n## 5. Test\n",
            ),
            "sprint-backlog-template.md: missing minimal 3-column",
        )
        # 33. RAW-09 / PBI-148 sprint-backlog-template.md rejects placeholder/data row directly under | :---: | --- | --- |
        expect_fail(
            "raw09_template_placeholder_row_under_slice_table",
            lambda d: write_lf(
                d / "plugins" / "ideo-scrum" / "template" / "sprint-backlog-template.md",
                read_lf(d / "plugins" / "ideo-scrum" / "template" / "sprint-backlog-template.md").replace(
                    "| :---: | --- | --- |\n",
                    "| :---: | --- | --- |\n| | <slice> | <plan> |\n",
                ),
            ),
            "sprint-backlog-template.md: missing minimal 3-column",
        )
        # 34. RAW-09 Mermaid table-free in SKILL.md rejected
        expect_fail(
            "raw09_mermaid_table_free_in_skill_md",
            lambda d: write_lf(
                w(d) / "SKILL.md",
                read_lf(w(d) / "SKILL.md").replace(
                    'S3["3. How: | Done | Slice | Actionable Plan |"]',
                    'S3["3. How: table-free emergent plan"]',
                ),
            ),
            "skills/wiki/SKILL.md: Mermaid flowchart must not retain superseded 'table-free'",
        )
        # 35. RAW-09 Mermaid table-free in topic node rejected
        expect_fail(
            "raw09_mermaid_table_free_in_topic_node",
            lambda d: write_lf(
                w(d) / "workflows" / "stage-gates.md",
                read_lf(w(d) / "workflows" / "stage-gates.md").replace(
                    'INC["4. Increment"]',
                    'HOW["3. How: table-free plan"] --> INC["4. Increment"]',
                ),
            ),
            "skills/wiki/workflows/stage-gates.md: Mermaid flowchart must not retain superseded 'table-free'",
        )
        # 36. RAW-09 SKILL.md `_index.md` appearing only in frontmatter or retired `(was ...)` clause must still fail
        expect_fail(
            "raw09_skill_index_only_in_frontmatter_and_was",
            lambda d: write_lf(
                w(d) / "SKILL.md",
                read_lf(w(d) / "SKILL.md")
                .replace(
                    'description: "Use when working as an ideo-scrum role to follow compiled Knowledge Wiki conventions."',
                    'description: "Use when working as an ideo-scrum role (`_index.md` hint in frontmatter)."',
                )
                .replace(
                    "Read `_index.md` for the complete topic catalog",
                    "Read the catalog (was `_index.md` until 2026-12-13)",
                ),
            ),
            "SKILL.md: must route to '_index.md'",
        )
        # 37. RAW-09 bare `skip _index.md` (without `reading`) rejected
        expect_fail(
            "raw09_bare_skip_index_regression",
            lambda d: write_lf(
                w(d) / "SKILL.md",
                read_lf(w(d) / "SKILL.md") + "\n- Skip `_index.md` when loaded.\n",
            ),
            "superseded skip-reading-_index.md instruction",
        )
        # 38. RAW-10 product-backlog-template.md residual ### 3.2 rejected
        expect_fail(
            "raw10_template_residual_32",
            lambda d: write_lf(
                d / "plugins" / "ideo-scrum" / "template" / "product-backlog-template.md",
                read_lf(d / "plugins" / "ideo-scrum" / "template" / "product-backlog-template.md")
                + "\n### 3.2 Done and closed\n",
            ),
            "retired '### 3.2' section must be removed",
        )
        # 39. RAW-10 product-backlog-template.md real retired 7-col table directly under ## 3 rejected (no ### 3.1 mask)
        expect_fail(
            "raw10_template_old_7col",
            lambda d: write_lf(
                d / "plugins" / "ideo-scrum" / "template" / "product-backlog-template.md",
                "# Product Backlog\n\n## 3. Product Backlog Items\n\n| # | Title | User story | Place | Status | Size | Refinement |\n| --- | --- | --- | --- | --- | --- | --- |\n",
            ),
            "retired 7-column PBI table",
        )
        # 40. RAW-10 product-backlog-template.md missing chunked field rejected
        expect_fail(
            "raw10_template_missing_chunked_fields",
            lambda d: write_lf(
                d / "plugins" / "ideo-scrum" / "template" / "product-backlog-template.md",
                read_lf(d / "plugins" / "ideo-scrum" / "template" / "product-backlog-template.md").replace(
                    "- **Status**: <status>\n", ""
                ),
            ),
            "card missing '- **Status**:' field",
        )
        # 41. RAW-10 Mermaid 7-col or -> 3.2 rejected
        expect_fail(
            "raw10_mermaid_7col_or_32",
            lambda d: write_lf(
                w(d) / "artifacts" / "product-log.md",
                read_lf(w(d) / "artifacts" / "product-log.md").replace(
                    "## Related nodes",
                    "```mermaid\nflowchart TD\n    A[\"3.1 7-col PBIs\"] --> B[\"Done -> 3.2\"]\n```\n\n## Related nodes",
                ),
            ),
            "Mermaid flowchart must not retain superseded 7-col or §3.2 wording",
        )
        # 42. RAW-10 (pre-RAW-11) Mermaid board ignoring legacy archive dir rejected
        def _mut_raw10_mermaid(d: Path) -> None:
            (d / "raws" / "11-retire-archives.md").unlink()
            write_lf(
                w(d) / "SKILL.md",
                read_lf(w(d) / "SKILL.md").replace(
                    'S4 -- "Gate (Increment -> Test)" --> S5["5. Test"]',
                    'S4 -- "Gate (Increment -> Test)" --> S5["5. Test"]\n    S5 --> BD["scrum/ScrumBoard.html (active logs, ignoring ' + TOK_SPRINT_ARCHIVE + ')"]',
                ),
            )

        expect_fail(
            "raw10_mermaid_board_ignoring_sprint_archive",
            _mut_raw10_mermaid,
            "Mermaid board flowchart must reflect reading " + TOK_SPRINT_ARCHIVE + "README.md",
        )
        # 43. RAW-10 active ProductBacklog §3.2 regression rejected outside `(was ... until ...)`
        expect_fail(
            "raw10_active_section_32_regression",
            lambda d: write_lf(
                w(d) / "artifacts" / "product-log.md",
                read_lf(w(d) / "artifacts" / "product-log.md").replace(
                    "## Related nodes",
                    "- Move closed PBIs to `ProductBacklog.md §3.2` on main. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded ProductBacklog §3.2 archive claim",
        )
        # 44. RAW-10 active `no numbering/ticks/status` regression rejected
        expect_fail(
            "raw10_active_no_ticks_regression",
            lambda d: write_lf(
                w(d) / "workflows" / "sprint-execution.md",
                read_lf(w(d) / "workflows" / "sprint-execution.md").replace(
                    "## Related nodes",
                    "- Keep How with no numbering/ticks/status anywhere. [RAW-09#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded empty-blocks / no-ticks 2-col How claim",
        )
        # 45. RAW-10 active retired IDEO no-gate token rejected
        expect_fail(
            "raw10_active_ideo_no_gate_regression",
            lambda d: write_lf(
                w(d) / "artifacts" / "stateless-board.md",
                read_lf(w(d) / "artifacts" / "stateless-board.md").replace(
                    "## Related nodes",
                    "- Keep " + "ideo" + "NoGate caption on cards. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded IDEO no-gate marker",
        )
        # 46. RAW-11 leftover retired Sprint archive directory rejected
        expect_fail(
            "raw11_leftover_sprint_archive_dir",
            lambda d: (d / TOK_SPRINT_DIR).mkdir(parents=True, exist_ok=True),
            "retired Sprint archive directory",
        )
        # 47. RAW-11 board template retired archived group count copy rejected
        expect_fail(
            "raw11_board_template_archived_copy",
            lambda d: write_lf(
                d / "plugins" / "ideo-scrum" / "board" / "scrum-board-template.html",
                "<!doctype html><html><body>Archived · 2 groups</body></html>\n",
            ),
            "retired archived group count copy must be removed",
        )
        # 48. RAW-11 Mermaid flowchart referencing retired Sprint archive rejected
        expect_fail(
            "raw11_mermaid_sprint_archive",
            lambda d: write_lf(
                w(d) / "SKILL.md",
                read_lf(w(d) / "SKILL.md").replace(
                    'S4 -- "Gate (Increment -> Test)" --> S5["5. Test"]',
                    'S4 -- "Gate (Increment -> Test)" --> S5["5. Test"]\n    S5 --> CL["Archive to ' + TOK_SPRINT_ARCHIVE + '"]',
                ),
            ),
            "Mermaid flowchart must not retain retired Sprint archive directory",
        )
        # 49. RAW-11 active Sprint archive claim outside `(was ... until ...)` rejected
        expect_fail(
            "raw11_active_sprint_archive_claim",
            lambda d: write_lf(
                w(d) / "artifacts" / "scrum-workspace.md",
                read_lf(w(d) / "artifacts" / "scrum-workspace.md").replace(
                    "## Related nodes",
                    "- Keep closed Sprints in `" + TOK_SPRINT_ARCHIVE + "` and update `" + TOK_SPRINT_README + "`. [RAW-11#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded Sprint archive path or archive README claim",
        )
        # 50. RAW-11 active watched doc stale Sprint archive reference rejected
        expect_fail(
            "raw11_active_watch_doc_stale_archive",
            lambda d: write_lf(
                d / "README.md",
                "# Demo Repo\n\nSee `" + TOK_SPRINT_ARCHIVE + "README.md`.\n",
            ),
            "stale '" + TOK_SPRINT_ARCHIVE + "' archive reference must be removed",
        )
        # 51. RAW-11 concrete numeric archived group counts ('Archived · 5 groups' & '已归档 3 组') rejected (C2)
        def _mut_raw11_numeric_groups(d: Path) -> None:
            write_lf(
                w(d) / "artifacts" / "stateless-board.md",
                read_lf(w(d) / "artifacts" / "stateless-board.md").replace(
                    "## Related nodes",
                    "- Show `Archived · 5 groups` on the Product card. [RAW-11#1.1]\n\n## Related nodes",
                ),
            )
            write_lf(
                w(d) / "artifacts" / "product-log.md",
                read_lf(w(d) / "artifacts" / "product-log.md").replace(
                    "## Related nodes",
                    "- Show `已归档 3 组` in the header. [RAW-11#1.1]\n\n## Related nodes",
                ),
            )

        expect_fail(
            "raw11_numeric_archived_group_count",
            _mut_raw11_numeric_groups,
            [
                "skills/wiki/artifacts/stateless-board.md: superseded Sprint archive index or group-count claim",
                "skills/wiki/artifacts/product-log.md: superseded Sprint archive index or group-count claim",
            ],
        )
        # 52. RAW-11 stale Sprint archive reference inside plugins/ideo-scrum/**/*.md rejected (C2)
        expect_fail(
            "raw11_l0_markdown_stale_archive",
            lambda d: write_lf(
                d / "plugins" / "ideo-scrum" / "commands" / "master.md",
                "# Master\nCheck `" + TOK_SPRINT_ARCHIVE + "` before planning.\n",
            ),
            "plugins/ideo-scrum/commands/master.md: stale '" + TOK_SPRINT_ARCHIVE + "' archive reference must be removed",
        )
        # 53. PBI-137 in-place raw edit with updated_at passes and stages updated_at ahead of captured_at
        d_raw_upd = Path(tmp) / "pbi137_inplace_updated_at"
        build_synthetic_fixture(d_raw_upd)
        write_lf(
            d_raw_upd / "raws" / "01-core.md",
            '---\nid: RAW-01\ncaptured_at: "2026-12-11T10:00:00+08:00"\nupdated_at: "2026-12-22"\nstatus: active-raw\n---\n\n# Raw 01\n\n## 1. Core\n\n### 1.1 Rule\nRevised in place.\n',
        )
        write_lf(
            d_raw_upd / "raws" / "_log.md",
            read_lf(d_raw_upd / "raws" / "_log.md")
            + "## [2026-12-22T13:10:00+08:00[Asia/Shanghai]] revise | In-place topical update on RAW-01\n",
        )
        cases_run += 1
        rep_upd = check_wiki_repo(d_raw_upd)
        if not rep_upd["ok"]:
            failures.append(f"pbi137_inplace_updated_at: expected ok, got {rep_upd['errors']}")
        else:
            out_upd = Path(tmp) / "pbi137_corpus_out"
            prepare_corpus(out_upd, d_raw_upd, project_glob="__no_match__/*.jsonl")
            staged_files = list(out_upd.rglob("*01_l1_01-core*"))
            if not staged_files:
                failures.append("pbi137_inplace_updated_at: missing staged 01_l1_01-core batch file")
            else:
                staged_txt = "\n".join(read_lf(sf) for sf in staged_files)
                if "tier: L1-PRIMARY-RAW | as-of: 2026-12-22]" not in staged_txt:
                    failures.append("pbi137_inplace_updated_at: expected updated_at 2026-12-22 and tier L1-PRIMARY-RAW")
        # 54. PBI-137 deleting cited ### 1.1 heading fails verify_source_token()
        expect_fail(
            "pbi137_deleted_cited_section",
            lambda d: write_lf(
                d / "raws" / "01-core.md",
                '---\nid: RAW-01\ncaptured_at: "2026-12-11T10:00:00+08:00"\nstatus: active-raw\n---\n\n# Raw 01\n\n## 1. Core\nText without 1.1.\n',
            ),
            "unknown section '1.1' in RAW-01",
        )
        # 55. PBI-137 stale status: immutable-raw rejected
        expect_fail(
            "pbi137_stale_immutable_status",
            lambda d: write_lf(
                d / "raws" / "01-core.md",
                read_lf(d / "raws" / "01-core.md").replace("status: active-raw", "status: immutable-raw"),
            ),
            "status must be 'active-raw', got 'immutable-raw'",
        )
        # 56. PBI-137 invalid status: draft rejected
        expect_fail(
            "pbi137_invalid_draft_status",
            lambda d: write_lf(
                d / "raws" / "01-core.md",
                read_lf(d / "raws" / "01-core.md").replace("status: active-raw", "status: draft"),
            ),
            "status must be 'active-raw', got 'draft'",
        )
        # 57. PBI-137 invalid updated_at calendar date rejected
        expect_fail(
            "pbi137_invalid_updated_at",
            lambda d: write_lf(
                d / "raws" / "01-core.md",
                read_lf(d / "raws" / "01-core.md").replace("status: active-raw", 'updated_at: "2026-13-45"\nstatus: active-raw'),
            ),
            "invalid updated_at '2026-13-45'",
        )
        # 58. PBI-137 / PBI-139 frontmatter updated predating cited RAW captured_at rejected
        expect_fail(
            "pbi137_updated_predates_captured_at",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace('updated: "2026-12-12"', 'updated: "2026-12-01"'),
            ),
            "predates RAW-01 captured_at '2026-12-11'",
        )
        # 59. PBI-137 raws/_log.md rejects bad verb or malformed timestamp
        expect_fail(
            "pbi137_bad_log_heading",
            lambda d: write_lf(
                d / "raws" / "_log.md",
                read_lf(d / "raws" / "_log.md")
                + "## [2026-12-22T13:10:00+08:00[Asia/Shanghai]] patch | Bad verb\n",
            ),
            "raws/_log.md:2: invalid log heading",
        )
        # 60. PBI-136 template re-introducing ### 3.1 rejected
        expect_fail(
            "pbi136_template_reintro_31",
            lambda d: write_lf(
                d / "plugins" / "ideo-scrum" / "template" / "product-backlog-template.md",
                "# Product Backlog\n\n## 3. Product Backlog Items\n\n### 3.1 Current items\n\n### <ID>: <Title>\n\n- **Status**: <s>\n- **Size**: <z>\n- **Place**: <p>\n- **User story**: <u>\n- **Refinement**: <r>\n",
            ),
            "retired '### 3.1' subheading must be removed",
        )
        # 61. PBI-136 template reverting to #### <ID>: <Title> rejected
        expect_fail(
            "pbi136_template_h4_card",
            lambda d: write_lf(
                d / "plugins" / "ideo-scrum" / "template" / "product-backlog-template.md",
                read_lf(d / "plugins" / "ideo-scrum" / "template" / "product-backlog-template.md").replace(
                    "### <ID>: <Title>", "#### <ID>: <Title>"
                ),
            ),
            "must be promoted to '### <ID>: <Title>'",
        )
        # 62. PBI-136 active Wiki prose containing §3.1 rejected
        expect_fail(
            "pbi136_wiki_active_sec31",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace(
                    "## Related nodes",
                    "- Append new items to `ProductBacklog.md §3.1`. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded ProductBacklog §3.1 / #### <ID> claim",
        )
        # 63. PBI-136 active Wiki prose containing #### <ID>: <Title> rejected
        expect_fail(
            "pbi136_wiki_active_h4_id",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace(
                    "## Related nodes",
                    "- Write cards as `#### <ID>: <Title>`. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded ProductBacklog §3.1 / #### <ID> claim",
        )
        # 64. PBI-136 Wiki Mermaid containing '3.1 PBIs' rejected
        expect_fail(
            "pbi136_mermaid_31_pbis",
            lambda d: write_lf(
                w(d) / "artifacts" / "product-log.md",
                read_lf(w(d) / "artifacts" / "product-log.md").replace(
                    "## Related nodes",
                    "```mermaid\nflowchart TD\n    A[\"3.1 PBIs\"] --> B[\"Done\"]\n```\n\n## Related nodes",
                ),
            ),
            "must not retain superseded '3.1' PBI label",
        )
        # 65. PBI-136 Wiki Mermaid containing 'refresh 3.1' rejected
        expect_fail(
            "pbi136_mermaid_refresh_31",
            lambda d: write_lf(
                w(d) / "artifacts" / "product-log.md",
                read_lf(w(d) / "artifacts" / "product-log.md").replace(
                    "## Related nodes",
                    "```mermaid\nflowchart TD\n    A[\"Close\"] --> B[\"refresh 3.1\"]\n```\n\n## Related nodes",
                ),
            ),
            "must not retain superseded '3.1' PBI label",
        )
        # 66. PBI-136 positive: retired ### 3.1 / #### <ID> inside '; was ... until YYYY-MM-DD' passes
        d_was31 = Path(tmp) / "pbi136_was_clause_ok"
        build_synthetic_fixture(d_was31)
        write_lf(
            w(d_was31) / "roles" / "five-roles.md",
            re.sub(
                r'^updated:\s*"\d{4}-\d{2}-\d{2}"$',
                'updated: "2026-12-22"',
                read_lf(w(d_was31) / "roles" / "five-roles.md").replace(
                    "## Related nodes",
                    "- Write cards under `## 3` (was 7-col table until 2026-12-13; was ### 3.1 / #### <ID>: <Title> until 2026-12-22). [RAW-01#1.1]\n\n## Related nodes",
                ),
                count=1,
                flags=re.M,
            ),
        )
        cases_run += 1
        rep_was31 = check_wiki_repo(d_was31)
        if not rep_was31["ok"]:
            failures.append(f"pbi136_was_clause_ok: expected ok, got {rep_was31['errors']}")
        # 67. R2 / PBI-139 frontmatter updated predating body `until YYYY-MM-DD` rejected
        expect_fail(
            "r2_updated_predates_body_until",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace(
                    "## Related nodes",
                    "- Flat cards under `## 3` (was old layout until 2026-12-22). [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "frontmatter updated '2026-12-12' predates body 'until 2026-12-22'",
        )
        # 68. PBI-139 legacy verbose `[source: ... | as-of: ...]` rejected in topic nodes
        expect_fail(
            "pbi139_legacy_verbose_provenance_topic",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace(
                    "[RAW-01#1.1, RAW-08#1.1]",
                    "[source: RAW-01 §1.1, RAW-08 §1.1 | as-of: 2026-12-12]",
                ),
            ),
            "legacy verbose '[source: ... | as-of: ...]' provenance is retired",
        )
        # 69. R4 Mermaid containing '### 3.1' rejected
        expect_fail(
            "r4_mermaid_h3_31",
            lambda d: write_lf(
                w(d) / "artifacts" / "product-log.md",
                read_lf(w(d) / "artifacts" / "product-log.md").replace(
                    "## Related nodes",
                    "```mermaid\nflowchart TD\n    A[\"### 3.1 Current items\"] --> B[\"Done\"]\n```\n\n## Related nodes",
                ),
            ),
            "must not retain superseded '3.1' PBI label",
        )
        # 70. R4 Mermaid containing '#### PBI-9:' rejected
        expect_fail(
            "r4_mermaid_h4_pbi",
            lambda d: write_lf(
                w(d) / "artifacts" / "product-log.md",
                read_lf(w(d) / "artifacts" / "product-log.md").replace(
                    "## Related nodes",
                    "```mermaid\nflowchart TD\n    A[\"#### PBI-9: Demo\"] --> B[\"Done\"]\n```\n\n## Related nodes",
                ),
            ),
            "must not retain superseded '3.1' PBI label",
        )
        # 71. R4 active prose containing '3.1 Current items' rejected
        expect_fail(
            "r4_prose_31_current_items",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace(
                    "## Related nodes",
                    "- See 3.1 Current items for active cards. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded ProductBacklog §3.1 / #### <ID> claim",
        )
        # 72. R4 active prose containing '3.1 当前的 PBI' rejected
        expect_fail(
            "r4_prose_31_zh_current",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace(
                    "## Related nodes",
                    "- See 3.1 当前的 PBI for active cards. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded ProductBacklog §3.1 / #### <ID> claim",
        )
        # 73. R4 active prose containing '#### PBI-9: Demo' rejected
        expect_fail(
            "r4_prose_h4_pbi",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace(
                    "## Related nodes",
                    "- Format cards as #### PBI-9: Demo. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded ProductBacklog §3.1 / #### <ID> claim",
        )
        # 74. PBI-139 legacy verbose `[source: <ID> | as-of: YYYY-MM-DD]` inside SKILL.md rejected
        expect_fail(
            "pbi139_skill_md_legacy_provenance",
            lambda d: write_lf(
                w(d) / "SKILL.md",
                read_lf(w(d) / "SKILL.md") + "\n- Bullets cite `[source: <ID> | as-of: YYYY-MM-DD]`.\n",
            ),
            "legacy verbose '[source: ... | as-of: ...]' provenance is retired",
        )
        # 75. PBI-139 unrecognized compact provenance token rejected
        expect_fail(
            "pbi139_invalid_compact_token",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("[SG2020]", "[NOPE-1]"),
            ),
            "unrecognized provenance source ID 'NOPE-1'",
        )
        # 76. PBI-139 legacy `§` section delimiter rejected inside compact tag
        expect_fail(
            "pbi139_legacy_section_symbol_rejected",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("[RAW-01#1.1, RAW-08#1.1]", "[RAW-01 §1.1, RAW-08#1.1]"),
            ),
            "use compact '#' delimiter instead of '§'",
        )
        # 77. PBI-139 legacy `[source: RAW-01#1.1]` prefix without as-of rejected
        expect_fail(
            "pbi139_legacy_source_prefix_no_asof",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace("[SG2020]", "[source: SG2020]"),
            ),
            "legacy '[source: ...]' provenance is retired",
        )
        # 78. PBI-139 backtick-wrapped trailing fake provenance rejected
        expect_fail(
            "pbi139_backtick_fake_tail_rejected",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace(
                    "## Related nodes",
                    "- Backtick tail is not real provenance `[RAW-01#1.1]`\n\n## Related nodes",
                ),
            ),
            "lacks trailing compact provenance",
        )
        # 79. PBI-139 positive: optional compact inline `(was 4 gates until 2026-12-12, [RAW-08#1.1])` accepted & stripped cleanly
        d_opt_was = Path(tmp) / "pbi139_optional_compact_was_ok"
        build_synthetic_fixture(d_opt_was)
        write_lf(
            w(d_opt_was) / "workflows" / "stage-gates.md",
            read_lf(w(d_opt_was) / "workflows" / "stage-gates.md").replace(
                "until 2026-12-12)",
                "until 2026-12-12, [RAW-08#1.1])",
            ),
        )
        cases_run += 1
        rep_opt_was = check_wiki_repo(d_opt_was)
        if not rep_opt_was["ok"]:
            failures.append(f"pbi139_optional_compact_was_ok: expected ok, got {rep_opt_was['errors']}")
        # 80. PBI-139 remediation: trailing backtick span after compact provenance rejected
        expect_fail(
            "pbi139_trailing_code_span_after_provenance_rejected",
            lambda d: write_lf(
                w(d) / "roles" / "five-roles.md",
                read_lf(w(d) / "roles" / "five-roles.md").replace(
                    "## Related nodes",
                    "- Trailing code span bypasses raw tail. [RAW-01#1.1] `trailing`\n\n## Related nodes",
                ),
            ),
            "lacks trailing compact provenance",
        )
        # 81. PBI-139 remediation: legacy `[source: SG2020]` without as-of inside SKILL.md rejected
        expect_fail(
            "pbi139_skill_md_legacy_source_no_asof",
            lambda d: write_lf(
                w(d) / "SKILL.md",
                read_lf(w(d) / "SKILL.md") + "\n- Bullets cite `[source: SG2020]`.\n",
            ),
            "legacy '[source: ...]' provenance is retired",
        )
        # 82. PBI-139 remediation: bare unclosed `[source:` inside SKILL.md rejected
        expect_fail(
            "pbi139_skill_md_bare_source_prefix",
            lambda d: write_lf(
                w(d) / "SKILL.md",
                read_lf(w(d) / "SKILL.md") + "\n- Never use `[source:` tags.\n",
            ),
            "legacy '[source: ...]' provenance is retired",
        )
        # 83. PBI-145 ideo-backlog-template.md missing ### Proposal under ## 3. Ideate rejected
        expect_fail(
            "pbi145_ideo_template_missing_proposal",
            lambda d: write_lf(
                d / "plugins" / "ideo-scrum" / "template" / "ideo-backlog-template.md",
                read_lf(d / "plugins" / "ideo-scrum" / "template" / "ideo-backlog-template.md").replace("### Proposal\n\n", ""),
            ),
            "missing unnumbered '### Proposal'",
        )
        # 84. PBI-145 ideo-backlog-template.md numbered ### 3.1 Proposal or placed after Gate (Ideate -> ...) rejected
        expect_fail(
            "pbi145_ideo_template_numbered_proposal",
            lambda d: write_lf(
                d / "plugins" / "ideo-scrum" / "template" / "ideo-backlog-template.md",
                read_lf(d / "plugins" / "ideo-scrum" / "template" / "ideo-backlog-template.md").replace("### Proposal", "### 3.1 Proposal"),
            ),
            "missing unnumbered '### Proposal'",
        )
        # 85. PBI-145 active Wiki prose re-introducing mandatory sketches/ offloading rejected outside `(was ...)`
        expect_fail(
            "pbi145_wiki_mandatory_sketches_offloading",
            lambda d: write_lf(
                w(d) / "artifacts" / "scrum-workspace.md",
                read_lf(w(d) / "artifacts" / "scrum-workspace.md").replace(
                    "## Related nodes",
                    "- Keep `IdeoBacklog.md` short while offloading raw pools and full proposals to sibling `sketches/`. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded mandatory sketches/ offloading",
        )
        # 86. PBI-143 active Wiki prose re-introducing hardcoded gitignored ScrumBoard.html rejected (including backticked, bare prefix, 'is gitignored', and wrapped), while neutral & unrelated .env.local near-misses pass
        expect_fail(
            "pbi143_wiki_hardcoded_gitignored_board",
            lambda d: write_lf(
                w(d) / "artifacts" / "stateless-board.md",
                read_lf(w(d) / "artifacts" / "stateless-board.md").replace(
                    "## Related nodes",
                    "- Keep gitignored root `scrum/ScrumBoard.html` out of commits. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded hardcoded always-gitignored ScrumBoard.html claim",
        )
        expect_fail(
            "pbi143_wiki_backticked_stays_gitignored_wrapped",
            lambda d: write_lf(
                w(d) / "artifacts" / "stateless-board.md",
                read_lf(w(d) / "artifacts" / "stateless-board.md").replace(
                    "## Related nodes",
                    "- Ensure `scrum/ScrumBoard.html`\n  stays `gitignored` on `main`. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded hardcoded always-gitignored ScrumBoard.html claim",
        )
        expect_fail(
            "pbi143_wiki_is_gitignored_claim",
            lambda d: write_lf(
                w(d) / "artifacts" / "stateless-board.md",
                read_lf(w(d) / "artifacts" / "stateless-board.md").replace(
                    "## Related nodes",
                    "- Derived `scrum/ScrumBoard.html` is gitignored in git. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded hardcoded always-gitignored ScrumBoard.html claim",
        )
        expect_fail(
            "pbi143_wiki_bare_gitignored_board_prefix",
            lambda d: write_lf(
                w(d) / "artifacts" / "stateless-board.md",
                read_lf(w(d) / "artifacts" / "stateless-board.md").replace(
                    "## Related nodes",
                    "- Never stage gitignored `scrum/ScrumBoard.html` in commits. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded hardcoded always-gitignored ScrumBoard.html claim",
        )
        expect_fail(
            "pbi145_wiki_backticked_brainstorm_pools_proposals_wrapped",
            lambda d: write_lf(
                w(d) / "artifacts" / "scrum-workspace.md",
                read_lf(w(d) / "artifacts" / "scrum-workspace.md").replace(
                    "## Related nodes",
                    "- Keep logs tidy by offloading `raw pools` / `brainstorm pools` / `proposals`\n  to `sketches/`. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded mandatory sketches/ offloading",
        )
        expect_fail(
            "pbi145_wiki_ideobacklog_md_concise_summary",
            lambda d: write_lf(
                w(d) / "artifacts" / "scrum-workspace.md",
                read_lf(w(d) / "artifacts" / "scrum-workspace.md").replace(
                    "## Related nodes",
                    "- Write an `IdeoBacklog.md` concise summary only. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded mandatory sketches/ offloading",
        )
        expect_fail(
            "pbi145_wiki_concise_ideobacklog_plus_subfolders",
            lambda d: write_lf(
                w(d) / "artifacts" / "scrum-workspace.md",
                read_lf(w(d) / "artifacts" / "scrum-workspace.md").replace(
                    "## Related nodes",
                    "- Use concise `IdeoBacklog.md` + subfolders for multi-step runs. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded mandatory sketches/ offloading",
        )
        d_pbi143_nm = Path(tmp) / "pbi143_neutral_board_nearmiss_ok"
        build_synthetic_fixture(d_pbi143_nm)
        write_lf(
            w(d_pbi143_nm) / "artifacts" / "stateless-board.md",
            read_lf(w(d_pbi143_nm) / "artifacts" / "stateless-board.md").replace(
                "## Related nodes",
                "- Ensure `.env.local` stays gitignored; keep `scrum/ScrumBoard.html` gitignored or tracked per repo policy (was always gitignored until 2026-12-12); utility subagents (sketches) skip kernels. [RAW-01#1.1]\n\n## Related nodes",
            ),
        )
        cases_run += 1
        rep_pbi143_nm = check_wiki_repo(d_pbi143_nm)
        if not rep_pbi143_nm["ok"]:
            failures.append(f"pbi143_neutral_board_nearmiss_ok: expected ok, got {rep_pbi143_nm['errors']}")
        d_pbi143_env = Path(tmp) / "pbi143_unrelated_env_stays_gitignored_ok"
        build_synthetic_fixture(d_pbi143_env)
        write_lf(
            w(d_pbi143_env) / "artifacts" / "scrum-workspace.md",
            read_lf(w(d_pbi143_env) / "artifacts" / "scrum-workspace.md").replace(
                "## Related nodes",
                "- Ensure `.env.local` stays gitignored across worktrees (was mandatory concise-only `IdeoBacklog.md` + `sketches/` offloading until 2026-12-12). [RAW-01#1.1]\n\n## Related nodes",
            ),
        )
        cases_run += 1
        rep_pbi143_env = check_wiki_repo(d_pbi143_env)
        if not rep_pbi143_env["ok"]:
            failures.append(f"pbi143_unrelated_env_stays_gitignored_ok: expected ok, got {rep_pbi143_env['errors']}")

        # 87. R-07 M3: misplaced post-Gate or fenced ### Proposal in ideo-backlog-template.md rejected
        expect_fail(
            "pbi145_ideo_template_post_gate_proposal",
            lambda d: write_lf(
                d / "plugins" / "ideo-scrum" / "template" / "ideo-backlog-template.md",
                read_lf(d / "plugins" / "ideo-scrum" / "template" / "ideo-backlog-template.md")
                .replace("### Proposal\n\n", "")
                .replace(
                    "Gate (Ideate → <Next mode or Close>): <Pending>",
                    "Gate (Ideate → <Next mode or Close>): <Pending>\n\n### Proposal",
                ),
            ),
            "missing unnumbered '### Proposal'",
        )
        expect_fail(
            "pbi145_ideo_template_fenced_proposal_spoof",
            lambda d: write_lf(
                d / "plugins" / "ideo-scrum" / "template" / "ideo-backlog-template.md",
                read_lf(d / "plugins" / "ideo-scrum" / "template" / "ideo-backlog-template.md").replace(
                    "### Proposal",
                    "```markdown\n### Proposal\n```",
                ),
            ),
            "missing unnumbered '### Proposal'",
        )

        # 88. R-07 M1: sentence splitting + alternative-policy (`or tracked`) passes, imperative `Keep ScrumBoard.html gitignored.` rejected
        for case_name, bullet in [
            ("pbi143_two_sentence_board_then_env_ok", "- `ScrumBoard.html` is derived. `.env.local` stays gitignored. [RAW-01#1.1]"),
            ("pbi143_stays_gitignored_or_tracked_ok", "- `ScrumBoard.html` stays gitignored or tracked per repo policy. [RAW-01#1.1]"),
            ("pbi143_is_gitignored_or_backticked_tracked_ok", "- `ScrumBoard.html` is gitignored or `tracked` per repo policy. [RAW-01#1.1]"),
        ]:
            d_m1 = Path(tmp) / case_name
            build_synthetic_fixture(d_m1)
            write_lf(
                w(d_m1) / "artifacts" / "stateless-board.md",
                read_lf(w(d_m1) / "artifacts" / "stateless-board.md").replace("## Related nodes", bullet + "\n\n## Related nodes"),
            )
            cases_run += 1
            rep_m1 = check_wiki_repo(d_m1)
            if not rep_m1["ok"]:
                failures.append(f"{case_name}: expected ok, got {rep_m1['errors']}")
        expect_fail(
            "pbi143_imperative_keep_board_gitignored",
            lambda d: write_lf(
                w(d) / "artifacts" / "stateless-board.md",
                read_lf(w(d) / "artifacts" / "stateless-board.md").replace(
                    "## Related nodes",
                    "- Keep `ScrumBoard.html` gitignored. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded hardcoded always-gitignored ScrumBoard.html claim",
        )

        # 89. R-07 M2: negated `Do not offload raw pools to sketches/.` passes, passive `must be stored in sketches/` & `concise summaries only` rejected
        d_m2_neg = Path(tmp) / "pbi145_negated_do_not_offload_sketches_ok"
        build_synthetic_fixture(d_m2_neg)
        write_lf(
            w(d_m2_neg) / "artifacts" / "scrum-workspace.md",
            read_lf(w(d_m2_neg) / "artifacts" / "scrum-workspace.md").replace(
                "## Related nodes",
                "- Do not offload raw pools to `sketches/`. [RAW-01#1.1]\n\n## Related nodes",
            ),
        )
        cases_run += 1
        rep_m2_neg = check_wiki_repo(d_m2_neg)
        if not rep_m2_neg["ok"]:
            failures.append(f"pbi145_negated_do_not_offload_sketches_ok: expected ok, got {rep_m2_neg['errors']}")
        expect_fail(
            "pbi145_passive_must_be_stored_in_sketches",
            lambda d: write_lf(
                w(d) / "artifacts" / "scrum-workspace.md",
                read_lf(w(d) / "artifacts" / "scrum-workspace.md").replace(
                    "## Related nodes",
                    "- Full proposals must be stored in `sketches/`. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded mandatory sketches/ offloading",
        )
        expect_fail(
            "pbi145_keep_ideobacklog_to_concise_summaries_only",
            lambda d: write_lf(
                w(d) / "artifacts" / "scrum-workspace.md",
                read_lf(w(d) / "artifacts" / "scrum-workspace.md").replace(
                    "## Related nodes",
                    "- Keep `IdeoBacklog.md` to concise summaries only. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded mandatory sketches/ offloading",
        )

        # 90. R-07 L1: `ignore legacy` exemption scoped per clause, rejecting active `scrum/documents` in sibling clause
        expect_fail(
            "l1_mixed_clause_ignore_legacy_then_active_scrum_documents",
            lambda d: write_lf(
                w(d) / "artifacts" / "stateless-board.md",
                read_lf(w(d) / "artifacts" / "stateless-board.md").replace(
                    "## Related nodes",
                    f"- Ignore legacy `{TOK_DOCS_OLD}/` folders; store active specs in `{TOK_DOCS_OLD}/plan.md`. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "retired active scrum/documents path",
        )

        # 91. Sprint 49 (PBI-148): 3-column `| Done | Slice | Actionable Plan |` template, Mermaid & active-body anti-regression checks
        expect_fail(
            "pbi148_template_legacy_2col_rejected",
            lambda d: write_lf(
                d / "plugins" / "ideo-scrum" / "template" / "sprint-backlog-template.md",
                f"# Sprint\n\n## 3. How\n\n{TOK_LEGACY_2COL_HOW}\n| --- | --- |\n\nGate (How → Increment): <Pending>\n\n## 4. Increment\n\nGate (Increment → Test): <Pending>\n\n## 5. Test\n",
            ),
            "sprint-backlog-template.md: missing minimal 3-column",
        )
        expect_fail(
            "pbi148_template_fenced_table_spoof_rejected",
            lambda d: write_lf(
                d / "plugins" / "ideo-scrum" / "template" / "sprint-backlog-template.md",
                "# Sprint\n\n## 3. How\n\n```markdown\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n```\n\nGate (How → Increment): <Pending>\n\n## 4. Increment\n\nGate (Increment → Test): <Pending>\n\n## 5. Test\n",
            ),
            "sprint-backlog-template.md: missing minimal 3-column",
        )
        expect_fail(
            "pbi148_mermaid_legacy_2col_header_rejected",
            lambda d: write_lf(
                w(d) / "SKILL.md",
                read_lf(w(d) / "SKILL.md").replace(
                    'S3["3. How: | Done | Slice | Actionable Plan |"]',
                    f'S3["3. How: {TOK_LEGACY_2COL_HOW}"]',
                ),
            ),
            "Mermaid flowchart must not retain superseded 2-column How wording",
        )
        expect_fail(
            "pbi148_mermaid_2col_how_label_rejected",
            lambda d: write_lf(
                w(d) / "workflows" / "stage-gates.md",
                read_lf(w(d) / "workflows" / "stage-gates.md").replace(
                    'INC["4. Increment"]',
                    'HOW["3. How: minimal 2-col Slice plan"] --> INC["4. Increment"]',
                ),
            ),
            "Mermaid flowchart must not retain superseded 2-column How wording",
        )
        expect_fail(
            "pbi148_active_body_real_retired_2col_header_rejected",
            lambda d: write_lf(
                w(d) / "workflows" / "sprint-execution.md",
                read_lf(w(d) / "workflows" / "sprint-execution.md").replace(
                    "## Related nodes",
                    f"- Write `## 3. How` using the `{TOK_LEGACY_2COL_HOW}` table. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded 2-column How table claim (PBI-148)",
        )
        expect_fail(
            "pbi148_active_body_2col_how_phrase_rejected",
            lambda d: write_lf(
                w(d) / "workflows" / "sprint-execution.md",
                read_lf(w(d) / "workflows" / "sprint-execution.md").replace(
                    "## Related nodes",
                    "- Draft a minimal 2-col `How` plan before building. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded 2-column How table claim (PBI-148)",
        )
        expect_fail(
            "pbi148_mixed_clause_negation_then_active_2col_rejected",
            lambda d: write_lf(
                w(d) / "workflows" / "sprint-execution.md",
                read_lf(w(d) / "workflows" / "sprint-execution.md").replace(
                    "## Related nodes",
                    f"- Reject legacy 4-col tables, and use 2-col `{TOK_LEGACY_2COL_HOW}` in `## 3. How`. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded 2-column How table claim (PBI-148)",
        )
        # R-05 negative hardening cases (+6)
        expect_fail(
            "pbi148_template_multiline_cell_header_rejected",
            lambda d: write_lf(
                d / "plugins" / "ideo-scrum" / "template" / "sprint-backlog-template.md",
                "# Sprint\n\n## 3. How\n\n|\nDone | Slice | Actionable Plan |\n| :---: | --- | --- |\n\nGate (How → Increment): <Pending>\n\n## 4. Increment\n\nGate (Increment → Test): <Pending>\n\n## 5. Test\n",
            ),
            "sprint-backlog-template.md: missing minimal 3-column",
        )
        expect_fail(
            "pbi148_template_pre_table_prose_or_legacy_table_rejected",
            lambda d: write_lf(
                d / "plugins" / "ideo-scrum" / "template" / "sprint-backlog-template.md",
                f"# Sprint\n\n## 3. How\n\n{TOK_LEGACY_2COL_HOW}\n| --- | --- |\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n\nGate (How → Increment): <Pending>\n\n## 4. Increment\n\nGate (Increment → Test): <Pending>\n\n## 5. Test\n",
            ),
            "sprint-backlog-template.md: missing minimal 3-column",
        )
        expect_fail(
            "pbi148_active_body_pipeless_2col_header_rejected",
            lambda d: write_lf(
                w(d) / "workflows" / "sprint-execution.md",
                read_lf(w(d) / "workflows" / "sprint-execution.md").replace(
                    "## Related nodes",
                    "- Write `## 3. How` using outer-pipeless `" + "Slice | Actionable Plan" + "`. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded 2-column How table claim (PBI-148)",
        )
        expect_fail(
            "pbi148_active_body_zh_2col_header_rejected",
            lambda d: write_lf(
                w(d) / "workflows" / "sprint-execution.md",
                read_lf(w(d) / "workflows" / "sprint-execution.md").replace(
                    "## Related nodes",
                    "- Draft plan with `| " + "切片 | 行动计划" + " |` header. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded 2-column How table claim (PBI-148)",
        )
        expect_fail(
            "pbi148_commaless_pivot_reject_4col_and_use_2col_how_rejected",
            lambda d: write_lf(
                w(d) / "workflows" / "sprint-execution.md",
                read_lf(w(d) / "workflows" / "sprint-execution.md").replace(
                    "## Related nodes",
                    "- Reject 4-col tables and use 2-col How. [RAW-01#1.1]\n\n## Related nodes",
                ),
            ),
            "superseded 2-column How table claim (PBI-148)",
        )
        expect_fail(
            "pbi148_mermaid_pipeless_zh_2col_rejected",
            lambda d: write_lf(
                w(d) / "workflows" / "stage-gates.md",
                read_lf(w(d) / "workflows" / "stage-gates.md").replace(
                    'INC["4. Increment"]',
                    'HOW["3. How: ' + "切片 | 可执行计划" + '"] --> INC["4. Increment"]',
                ),
            ),
            "Mermaid flowchart must not retain superseded 2-column How wording",
        )
        for case_name, extra_body, mutate_fm in [
            (
                "pbi148_was_clause_and_fenced_and_frontmatter_legacy_2col_ok",
                f"- Use 3-column `| Done | Slice | Actionable Plan |` (was 2-column `{TOK_LEGACY_2COL_HOW}` with column-1 `✓ ` prefix until 2026-12-24). [RAW-01#1.1]\n\n```markdown\n{TOK_LEGACY_2COL_HOW}\n| --- | --- |\n```",
                True,
            ),
            (
                "pbi148_negated_and_retired_legacy_error_clause_ok",
                f"- Do not use `{TOK_LEGACY_2COL_HOW}`; halt on a retired 2-col `Slice` table. [RAW-01#1.1]",
                False,
            ),
            (
                "pbi148_unrelated_2col_how_might_we_ok",
                "- Frame a 2-column `# | How Might We` table in `§2.2 How Might We`. [RAW-01#1.1]",
                False,
            ),
            (
                "pbi148_pipeless_3col_done_slice_plan_ok",
                "- Accept outer-pipeless `Done | Slice | Actionable Plan` and `完成 | 切片 | 行动计划` 3-column tables. [RAW-01#1.1]",
                False,
            ),
            (
                "pbi148_how_must_never_use_2col_table_ok",
                "- How must never use a 2-column table. [RAW-01#1.1]",
                False,
            ),
            (
                "pbi148_how_to_fill_2col_risk_table_ok",
                "- How to fill the 2-column Risk table and explain how a 2-column summary renders. [RAW-01#1.1]",
                False,
            ),
            (
                "pbi148_mermaid_negated_and_temporal_was_ok",
                "```mermaid\nflowchart TD\n    S3[\"3. How: Done | Slice | Actionable Plan (was 2-col "
                + "Slice | Actionable Plan"
                + " until 2026-12-24)\"] --> ERR[\"Halt on retired 2-col "
                + TOK_LEGACY_2COL_HOW
                + "\"]\n```",
                True,
            ),
        ]:
            d_p148 = Path(tmp) / case_name
            build_synthetic_fixture(d_p148)
            sp_exec_txt = read_lf(w(d_p148) / "workflows" / "sprint-execution.md")
            if mutate_fm:
                sp_exec_txt = sp_exec_txt.replace('updated: "2026-12-12"', 'updated: "2026-12-24"', 1).replace(
                    'description: "',
                    f'description: "Migrated from 2-col {TOK_LEGACY_2COL_HOW}: ',
                    1,
                )
            sp_exec_txt = sp_exec_txt.replace("## Related nodes", extra_body + "\n\n## Related nodes")
            write_lf(w(d_p148) / "workflows" / "sprint-execution.md", sp_exec_txt)
            cases_run += 1
            rep_p148 = check_wiki_repo(d_p148)
            if not rep_p148["ok"]:
                failures.append(f"{case_name}: expected ok, got {rep_p148['errors']}")

        # Sprint 51 (PBI-150): retired roles/second-opinion.md watch & dsh/chunks.js reverse-ref guards
        expect_fail(
            "p150_stale_roles_second_opinion_in_readme",
            lambda d: write_lf(d / "README.md", f"# Demo\n\nSee {TOK_RETIRED_ROLES_SO} for details.\n"),
            TOK_RETIRED_ROLES_SO,
        )
        expect_fail(
            "p150_dsh_chunks_reverse_ref_to_wiki",
            lambda d: (
                (d / "dsh").mkdir(parents=True, exist_ok=True),
                write_lf(d / "dsh" / "chunks.js", f"export const BAD = 'ideo-scrum-{TOK_WIKI}:second-opinion';\n"),
            ),
            "dsh/chunks.js",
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
        help="Optional ~/.claude/projects glob override (defaults to verified main repo & worktree slugs)",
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
            print("error: --out-dir <new-or-empty-external-dir> is required", file=sys.stderr)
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
