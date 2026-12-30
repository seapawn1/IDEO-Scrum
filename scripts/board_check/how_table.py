"""GFM 3-column How table extraction and slice-to-PBI attribution."""
import re

from board_check.constants import (
    CELL_PIPE_RE,
    COL2_LEGACY_TICK_RE,
    DONE_COL_RE,
    DONE_WHEN_COL_RE,
    GATE_LEAD_RE,
    HOW_SECTION_RE,
    INLINE_CODE_SPAN_RE,
    LIST_MARKER_RE,
    NUMERIC_PAREN_PBI_RE,
    PLACEHOLDER_VAL_RE,
    PLAN_COL_RE,
    PURE_DASH_RE,
    SEP_CELL_RE,
    SLICE_COL_RE,
    TRAILING_OUTER_PIPE_RE,
    WORK_ITEM_COL_RE,
)
from board_check.parser import is_table_sep_row, iter_unfenced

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
        if line is not None and HOW_SECTION_RE.match(line):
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
