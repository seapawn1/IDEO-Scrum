"""Check public documentation for bilingual parity, versions, and working links.

    python -X utf8 -I scripts/check_docs.py
    python -X utf8 -I scripts/check_docs.py --selftest

The checker validates English/Chinese structure and commands, local links and heading anchors,
and the README version markers. It does not judge meaning.
"""
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAIRS = [
    ("README.md", "README.zh-CN.md"),
    ("docs/quick-start.md", "docs/quick-start.zh-CN.md"),
    ("docs/maintaining.md", "docs/maintaining.zh-CN.md"),
]
GLOSSARY = "docs/glossary.md"
SINGLES = [GLOSSARY]
GLOSSARY_TERMS = [
    "product log", "sprint log", "IDEO log", "PBI", "Commitment", "Increment",
    "role card", "Gate", "kernel", "board", "the five modes", "Product Owner",
    "Stakeholder",
]
PLUGIN_JSON = "plugins/ideo-scrum/.claude-plugin/plugin.json"

FENCE = re.compile(r"^\s*```(\w*)\s*$")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
LIST_ITEM = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+")
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
IMG_MD = re.compile(r"!\[[^\]]*\]\(([^)\s]+)\)")
IMG_HTML = re.compile(r"<img\b[^>]*\bsrc=\"([^\"]+)\"", re.I)
TRAILING_COMMENT = re.compile(r"\s+#\s.*$")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def slug(title: str) -> str:
    value = re.sub(r"[^\w\- ]", "", title.strip().lower(), flags=re.UNICODE)
    return value.replace(" ", "-")


def new_section(level: int, title: str) -> dict:
    return {"level": level, "title": title, "items": 0, "rows": 0, "blocks": 0,
            "sh": [], "slash": [], "links": [], "images": [], "table": []}


def parse(text: str) -> dict:
    sections = [new_section(0, "")]
    in_code = False
    lang = ""
    block: list[str] = []
    for line in text.split("\n"):
        match = FENCE.match(line)
        if match:
            if not in_code:
                in_code, lang, block = True, match.group(1), []
            else:
                in_code = False
                sections[-1]["blocks"] += 1
                lines = [TRAILING_COMMENT.sub("", item).rstrip() for item in block if item.strip()]
                if lang == "sh":
                    sections[-1]["sh"].append(lines)
                elif lang == "text" and lines and all(item.startswith("/") for item in lines):
                    sections[-1]["slash"].append(lines)
            continue
        if in_code:
            block.append(line)
            continue
        heading = HEADING.match(line)
        if heading:
            sections.append(new_section(len(heading.group(1)), heading.group(2)))
            continue
        section = sections[-1]
        if LIST_ITEM.match(line):
            section["items"] += 1
        if line.lstrip().startswith("|"):
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
                section["rows"] += 1
                section["table"].append(cells)
        section["links"] += LINK.findall(line)
        section["images"] += IMG_MD.findall(line) + IMG_HTML.findall(line)
    return {"sections": sections}


def headings(doc: dict) -> set:
    return {slug(section["title"]) for section in doc["sections"] if section["level"]}


def norm_term(cell: str) -> str:
    return re.sub(r"[`*]", "", cell).strip().lower()


def norm_target(target: str) -> str:
    if target.startswith("#"):
        return "#"
    return target.split("#", 1)[0].replace(".zh-CN.md", ".md")


def check(root: Path) -> dict:
    errors: list[str] = []
    docs: dict[str, dict] = {}
    link_count = 0
    names = [name for pair in PAIRS for name in pair] + SINGLES

    for name in names:
        path = root / name
        if not path.is_file():
            errors.append(f"missing: {name}")
            continue
        docs[name] = parse(read(path))

    for english, chinese in PAIRS:
        if english not in docs or chinese not in docs:
            continue
        left, right = docs[english]["sections"], docs[chinese]["sections"]
        if [section["level"] for section in left] != [section["level"] for section in right]:
            errors.append(f"{chinese}: heading levels differ from {english}")
            continue
        for a, b in zip(left, right):
            where = f"{chinese} section {b['title'] or '(top)'!r} (English: {a['title'] or '(top)'!r})"
            for key, label in (("items", "list items"), ("rows", "table rows"), ("blocks", "code blocks")):
                if a[key] != b[key]:
                    errors.append(f"{where}: {label} {b[key]} vs {a[key]}")
            if a["sh"] != b["sh"]:
                errors.append(f"{where}: the sh blocks differ")
            if a["slash"] != b["slash"]:
                errors.append(f"{where}: the slash-command blocks differ")
            left_links = sorted(norm_target(target) for target in a["links"] + a["images"])
            right_links = sorted(norm_target(target) for target in b["links"] + b["images"])
            if left_links != right_links:
                errors.append(f"{where}: links differ: {right_links} vs {left_links}")

    for name, doc in docs.items():
        base = (root / name).parent
        own = headings(doc)
        for section in doc["sections"]:
            for target in section["links"] + section["images"]:
                link_count += 1
                if re.match(r"[a-z][a-z0-9+.-]*:", target, re.I):
                    continue
                path_part, _, fragment = target.partition("#")
                if not path_part:
                    if fragment and fragment not in own:
                        errors.append(f"{name}: no heading for #{fragment}")
                    continue
                dest = (base / path_part).resolve()
                if not dest.exists():
                    errors.append(f"{name}: dead link {target}")
                    continue
                if fragment and dest.suffix.lower() == ".md" and fragment not in headings(parse(read(dest))):
                    errors.append(f"{name}: {path_part} has no heading for #{fragment}")

    plugin = root / PLUGIN_JSON
    if not plugin.is_file():
        errors.append(f"missing: {PLUGIN_JSON}")
    else:
        version = json.loads(read(plugin))["version"]
        for name in ("README.md", "README.zh-CN.md"):
            if name in docs:
                head = "\n".join(read(root / name).split("\n")[:12])
                found = re.findall(r"\*\*v(\d+\.\d+\.\d+)\*\*", head)
                if found != [version]:
                    errors.append(f"{name}: version {found} is not the plugin's {version}")

    if GLOSSARY in docs:
        seen: list[str] = []
        for section in docs[GLOSSARY]["sections"]:
            for row in section["table"]:
                if row and row[0].strip().lower() == "term":
                    continue
                if len(row) != 4 or not all(cell.strip() for cell in row):
                    errors.append(f"{GLOSSARY}: a row without four filled cells: {row[0] if row else ''!r}")
                if row:
                    seen.append(norm_term(row[0]))
        if not seen:
            errors.append(f"{GLOSSARY}: no glossary terms found")
        for term in GLOSSARY_TERMS:
            if norm_term(term) not in seen:
                errors.append(f"{GLOSSARY}: missing term {term!r}")
        for term in sorted({t for t in seen if seen.count(t) > 1}):
            errors.append(f"{GLOSSARY}: term listed twice: {term!r}")

    return {"documents": sorted(docs), "links_checked": link_count, "errors": errors}


def copy_target(root: Path, dest: Path, source: Path) -> None:
    try:
        rel = source.resolve().relative_to(root.resolve())
    except ValueError:
        return
    if not source.is_file():
        return
    target = dest / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists():
        shutil.copy2(source, target)


def build_copy(dest: Path) -> None:
    names = [name for pair in PAIRS for name in pair] + SINGLES
    for name in names + [PLUGIN_JSON]:
        source, target = ROOT / name, dest / name
        target.parent.mkdir(parents=True, exist_ok=True)
        if source.is_file():
            shutil.copy2(source, target)
    for name in names:
        source = dest / name
        if not source.is_file():
            continue
        for section in parse(read(source))["sections"]:
            for link in section["links"] + section["images"]:
                path_part = link.partition("#")[0]
                if path_part and not re.match(r"[a-z][a-z0-9+.-]*:", path_part, re.I):
                    copy_target(ROOT, dest, (ROOT / name).parent / path_part)


def selftest() -> int:
    current_version = json.loads(read(ROOT / PLUGIN_JSON))["version"]
    stale_version = "0.0.1" if current_version != "0.0.1" else "0.0.2"
    cases = [
        ("a Chinese heading removed", "README.zh-CN.md", "## 反馈\n", "", "heading levels differ"),
        ("a Chinese command changed", "docs/maintaining.zh-CN.md", "python -X utf8 -I scripts/check_docs.py\n",
         "python -X utf8 -I scripts/check_doc.py\n", "sh blocks differ"),
        ("a Chinese list item removed", "docs/quick-start.zh-CN.md", "- 使用 Git 仓库，以便从提交历史回溯冲刺并检查编号不重用。如尚未初始化，可让 Scrum Master 运行 `git init`。\n",
         "", "list items"),
        ("a Chinese table row removed", "README.zh-CN.md", "| `plugins/ideo-scrum/` | Claude Code 插件：三个角色命令、Stakeholder Agent、三个内核、模板、看板与 hook |\n",
         "", "table rows"),
        ("a stale version", "README.md", f"**v{current_version}**", f"**v{stale_version}**", "version"),
        ("a dead link", "README.md", "[Glossary](docs/glossary.md)", "[Glossary](docs/missing.md)", "dead link"),
        ("a missing heading", "README.md", "[Quick start](docs/quick-start.md)",
         "[Quick start](docs/quick-start.md#missing-heading)", "no heading for #missing-heading"),
        ("a Chinese link retargeted", "README.zh-CN.md", "[词汇表](docs/glossary.md)",
         "[词汇表](CHANGELOG.md)", "links differ"),
        ("a Chinese quick-start list item removed", "docs/quick-start.zh-CN.md",
         "- 想知道进展时，问 Scrum Master；它会读取冲刺日志的 `Now` 和 `Waiting for PO`。\n", "", "list items"),
        ("a Chinese role command changed", "docs/quick-start.zh-CN.md", "/ideo-scrum:master\n",
         "/ideo-scrum:developer\n", "slash-command blocks differ"),
        ("a maintaining heading changed", "docs/maintaining.zh-CN.md", "## 校验\n", "### 校验\n",
         "heading levels differ"),
        ("a glossary link broken", "docs/glossary.md", "skills/ideo-kernel/SKILL.md",
         "skills/ideo-kernel/missing.md", "dead link"),
        ("an empty glossary", "docs/glossary.md",
         read(ROOT / GLOSSARY), "# Glossary 词汇表\n\n| Term | 中文 | Meaning / 含义 | Source |\n| --- | --- | --- | --- |\n",
         "no glossary terms found"),
        ("a glossary term missing", "docs/glossary.md",
         "| Gate | 阶段门 | An explicit permission to move from one stage to the next. / 从一个阶段进入下一阶段的明确放行。 | [Sprint template](../plugins/ideo-scrum/template/sprint-backlog-template.md) |\n",
         "", "missing term 'Gate'"),
        ("a glossary row with blank cell", "docs/glossary.md",
         "| Gate | 阶段门 |", "| Gate |  |", "without four filled cells"),
        ("a duplicate glossary term", "docs/glossary.md",
         "| Stakeholder | Stakeholder |", "| Gate | 阶段门 |", "term listed twice"),
    ]
    failures = []
    base = Path(tempfile.mkdtemp(prefix="check-docs-"))
    try:
        build_copy(base)
        clean = check(base)["errors"]
        if clean:
            failures.append(f"the copy without defects reports errors: {clean}")
        for label, name, old, new, expected in cases:
            work = Path(tempfile.mkdtemp(prefix="check-docs-case-"))
            try:
                build_copy(work)
                path = work / name
                text = read(path)
                if old not in text:
                    failures.append(f"{label}: planted text not found in {name}")
                    continue
                path.write_text(text.replace(old, new, 1), encoding="utf-8")
                errors = check(work)["errors"]
                if not any(expected in error for error in errors):
                    failures.append(f"{label}: expected {expected!r}, got {errors}")
            finally:
                shutil.rmtree(work, ignore_errors=True)
    finally:
        shutil.rmtree(base, ignore_errors=True)
    print(json.dumps({"selftest": "failed" if failures else "ok", "cases": len(cases) + 1,
                      "failures": failures}, ensure_ascii=False, indent=2))
    return 1 if failures else 0


def main(argv: list[str]) -> int:
    if "--selftest" in argv:
        return selftest()
    result = check(ROOT)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if result["errors"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
