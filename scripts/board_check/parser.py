"""Markdown log parsers for commitments, headers, tables, gates, and ProductBacklog items."""
import pathlib
import re

from board_check.constants import (
    CHAPTER3_HEADING_RE,
    FULLWIDTH_HEADER_KEY_RE,
    GATE_HAS_WORD_RE,
    GATE_ISO_DATE_RE,
    GATE_REFUSE_LEAD_RE,
    HEADER_META_KEY_RE,
    IDEO_MODES,
    IDEO_MODE_MAP,
    LEGACY_SUBSEC_HEADING_RE,
    PBI_COL_RE,
    PBI_FIELD_CANON,
    PBI_FIELD_RES,
    PBI_HEADING_RE,
    PBI_PLACEHOLDER_HEADING_RE,
    PLACEHOLDER_VAL_RE,
    PRODUCT_NAME_SPLIT_RE,
    PURE_DASH_RE,
    REFINEMENT_SECTION_RE,
    SELECTED_PBIS_LINE_RE,
    SPRINT_GATE_MAP,
    SPRINT_GATE_SPECS,
    UNPROMOTED_PBI_RE,
    UNREGISTERED_NEW_RE,
    WHAT_OR_CH2_SECTION_RE,
    WORK_ITEM_COL_RE,
    _PENDING_PREFIX_RE,
    _parse_ideo_gate,
    _parse_sprint_gate,
    match_ideo_gate,
    match_pbi_field,
    match_sprint_gate,
)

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
                    else "product" if (
                        "product backlog" not in h
                        and "产品待办" not in h
                        and "产品日志" not in h
                        and ("product" in h or "产品" in h)
                    ) else "")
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


def _extract_selected_from_section(section_lines, ident):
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
        return items, warns, True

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
        return items, warns, True
    return [], [], False


def _slice_section_lines(unfenced, start_idx, stop_re):
    section_lines = []
    for line in unfenced[start_idx:]:
        if line is not None and stop_re.match(line):
            break
        section_lines.append("" if line is None else line)
    return section_lines


def sprint_selected_items(text, ident=""):
    """Extract selected PBI IDs from `## Refinement` / `## What` / legacy `## 2.` or `### 2.[12]` in priority order.

    1. First tries `## Refinement` / `## 精化`, then `## What` / `## 2.`, then unparented `### 2.[12]` (preserving B2).
    2. Within each candidate section, checks a GFM table with a `PBI` column first, then explicit `Selected PBIs:` / `选中条目：` lines.
    """
    unfenced = list(iter_unfenced(text))
    h2_stop = re.compile(r"^#{1,2}\s+")
    legacy_h3_stop = re.compile(r"^#{1,2}\s+(?!2(?:\b|\.))|^###\s+(?![2]\.)")

    candidates = []
    seen_starts = set()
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

    first_empty_hit = None
    for sec_lines in candidates:
        items, warns, matched = _extract_selected_from_section(sec_lines, ident)
        if items:
            return items, warns
        if matched and first_empty_hit is None:
            first_empty_hit = (items, warns)
    return first_empty_hit if first_empty_hit is not None else ([], [])


def is_gate_signed(val, checked=None):
    """Determine whether a Gate line represents an actual sign-off (checkbox or legacy colon decision)."""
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


def sprint_gates(text):
    """Extract the 5 canonical Sprint Gates outside code fences; last match wins per transition.
    Slot 0 accepts both new `Refinement -> What` (preferred when mixed, and default when absent)
    and legacy `Why -> What`, always returning exactly 5 gates."""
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


def ideo_gates(text):
    """Extract only the IDEO mode Gates present outside code fences; last match wins per mode."""
    by_mode = {}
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
