#!/usr/bin/env python3
r"""Disposable learning prototype (v2, post-5.Test hardened) for `## 3. How` Plan A+ 3-column extraction.

Incorporates all 5 defects (`Δ-1`..`Δ-5`) uncovered during `5. Test` isolated sandbox trials:
- `Δ-1`: Prefix-family & known-ID scoped PBI matching (`UTF-8`, `Tier-2`, `fb-048`, `RAW-02` never misflagged; pure numeric IDs supported).
- `Δ-2`: `WatcherSnapshotState` protects against `0 B` `open(..., 'w')` truncate frames and mid-stream writes lacking closing `Gate (How` / `## 4.` anchors.
- `Δ-3`: Strict CommonMark fence rule (backtick info string cannot contain backticks), outer-pipeless GFM table support, and orphaned mid-table split detection.
- `Δ-4`: Odd/even backslash cell splitting (`(?<!\\)(?:\\\\)*\|`, incl. row-end `\\|`) and distinct `< 3` vs `> 3` column-count remediation hints.
- `Δ-5`: `_`-aware token boundaries matching `scrum-board-template.html:339`, range shorthand (`PBI-10..11`, `PBI-10, 11`) error diagnostics, col-2 post-tag `✓` detection, and 0-slice PBI coverage warning.
"""
from __future__ import annotations

import re
import sys

DONE_COL_RE = re.compile(r"^(?:done|完成)$", re.I)
SLICE_COL_RE = re.compile(r"^(?:slice|切片)$", re.I)
PLAN_COL_RE = re.compile(r"^(?:actionable[ \t]+plan|plan|行动计划|可执行计划)$", re.I)
WORK_ITEM_COL_RE = re.compile(r"^(?:work[ \t]+item|工作项)$", re.I)
DONE_WHEN_COL_RE = re.compile(r"^(?:done[ \t]+when|完成条件)$", re.I)

PLACEHOLDER_VAL_RE = re.compile(r"^<[^>\n]+>$")
PURE_DASH_RE = re.compile(r"^[-—–]+$")
SEP_CELL_RE = re.compile(r"^:?-+:?$")
CELL_PIPE_RE = re.compile(r"(?<!\\)(?:\\\\)*\|")
TRAILING_OUTER_PIPE_RE = re.compile(r"(?<!\\)(?:\\\\)*\|$")

# Catches legacy ticks at col-2 start OR right after a leading `(PBI-...)` / `[PBI-...]` tag
COL2_LEGACY_TICK_RE = re.compile(
    r"^(?:(?:\([^)\n]+\)|\[[^\]\n]+\])[ \t]*)?(?:✓|✔|✅|☑|\[[xX ]\])(?=[ \t]|$|\b)"
)
HOW_CLOSE_ANCHOR_RE = re.compile(r"^(?:Gate\s*\(\s*How\b|##\s*4\.)", re.M | re.I)


def _fence_open(line: str) -> tuple[str, int] | None:
    m = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
    if not m:
        return None
    fence, info = m.group(1), m.group(2)
    if fence[0] == "`" and "`" in info:
        return None
    return fence[0], len(fence)


def _fence_close(line: str, ch: str, flen: int) -> bool:
    m = re.match(r"^ {0,3}(" + re.escape(ch) + r"{3,})[ \t]*$", line)
    return bool(m and len(m.group(1)) >= flen)


def iter_unfenced(text: str):
    fence_ch = ""
    fence_len = 0
    for raw in text.splitlines():
        if not fence_ch:
            op = _fence_open(raw)
            if op:
                fence_ch, fence_len = op
                yield None
                continue
            yield raw
        else:
            if _fence_close(raw, fence_ch, fence_len):
                fence_ch = ""
                fence_len = 0
            yield None


def split_gfm_table_row(line: str) -> list[str]:
    """Split a GFM table row respecting even/odd backslash escapes (`\\\\|` splits; `\\|` escapes)."""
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
    return [c.replace(r"\|", "|").replace(r"\\", "\\").strip() for c in cells]


def _looks_like_table_line(stripped: str) -> bool:
    if not stripped:
        return False
    if stripped.startswith("|"):
        return True
    # Outer-pipeless GFM table line: contains at least one unescaped `|` and is not a blockquote/heading/gate
    if stripped[0] in (">", "#") or re.match(r"^Gate\s*\(", stripped, re.I):
        return False
    return bool(CELL_PIPE_RE.search(stripped))


def extract_how_table_blocks(text: str) -> list[list[tuple[int, str]]]:
    unfenced = list(iter_unfenced(text))
    start_idx = None
    for i, line in enumerate(unfenced):
        if line is not None and re.match(r"^##\s*3\.", line):
            start_idx = i + 1
            break
    if start_idx is None:
        return []

    tables: list[list[tuple[int, str]]] = []
    cur: list[tuple[int, str]] = []
    for lineno in range(start_idx, len(unfenced)):
        line = unfenced[lineno]
        if line is None:
            if cur:
                tables.append(cur)
                cur = []
            continue
        if re.match(r"^##\s+", line) and not re.match(r"^###", line):
            break
        stripped = line.strip()
        if _looks_like_table_line(stripped):
            cur.append((lineno + 1, stripped))
        elif cur:
            tables.append(cur)
            cur = []
    if cur:
        tables.append(cur)
    return tables


def parse_how_slices_a_plus(
    text: str, ident: str = "", gate_how_signed: bool = False
) -> tuple[list[dict], list[str], list[str]]:
    """Parse Plan A+ 3-column `| Done | Slice | Actionable Plan |` table with zero silent fallback."""
    prefix = f"sprint {ident}: " if ident else ""
    tables = extract_how_table_blocks(text)
    errors: list[str] = []
    warnings: list[str] = []
    parsed_blocks: list[dict] | None = None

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
                    f"{prefix}line {hdr_ln}: malformed or missing separator row under Slice table header {header!r}"
                )
            elif parsed_blocks is not None and tbl[0][1].startswith("|"):
                errors.append(
                    f"{prefix}line {hdr_ln}: orphaned table rows after Slice table "
                    "(check for an accidental blank line or a row missing its '|' inside the Slice table)"
                )
            continue

        if is_legacy_4col:
            errors.append(
                f"{prefix}line {hdr_ln}: legacy 4-column Work item / Done when table in ## 3. How is retired; "
                "migrate to 3-column '| Done | Slice | Actionable Plan |' with '✓' in column 1"
            )
            continue

        if len(header) == 2 and SLICE_COL_RE.fullmatch(header[0]) and PLAN_COL_RE.fullmatch(header[1]):
            errors.append(
                f"{prefix}line {hdr_ln}: legacy 2-column '| Slice | Actionable Plan |' table in ## 3. How is retired; "
                "add a leading '| Done |' column ('| Done | Slice | Actionable Plan |') and move '✓' into column 1"
            )
            continue

        if has_slice_col and not is_target_3col:
            errors.append(
                f"{prefix}line {hdr_ln}: invalid Slice table schema {header!r} in ## 3. How; "
                "expected strictly 3 columns '| Done | Slice | Actionable Plan |'"
            )
            continue

        if not is_target_3col:
            continue

        if parsed_blocks is not None:
            errors.append(
                f"{prefix}line {hdr_ln}: duplicate '| Done | Slice | Actionable Plan |' table in ## 3. How; "
                "keep all Sprint slices in a single contiguous table"
            )
            continue

        blocks: list[dict] = []
        seq = 0
        for row_ln, cells in rows[2:]:
            if len(cells) > 3:
                errors.append(
                    f"{prefix}line {row_ln}: Slice table row has {len(cells)} columns, expected 3 "
                    "(escape literal '|' as '\\|' or move shell/code pipe details to bullets below the table)"
                )
                continue
            if len(cells) < 3:
                errors.append(
                    f"{prefix}line {row_ln}: Slice table row has {len(cells)} column(s), expected 3 "
                    "(row is incomplete or a trailing '\\' before '|' escaped the cell separator — wrap paths in backticks or add a space)"
                )
                continue
            done_raw, slice_raw, plan_raw = cells[0].strip(), cells[1].strip(), cells[2].strip()
            if not done_raw and not slice_raw and not plan_raw:
                continue
            if (
                (not done_raw or PLACEHOLDER_VAL_RE.fullmatch(done_raw))
                and PLACEHOLDER_VAL_RE.fullmatch(slice_raw)
            ):
                continue
            if not slice_raw or PURE_DASH_RE.fullmatch(slice_raw):
                errors.append(f"{prefix}line {row_ln}: Slice title (column 2) must not be empty")
                continue
            if COL2_LEGACY_TICK_RE.match(slice_raw):
                errors.append(
                    f"{prefix}line {row_ln}: completion mark found in Slice title {slice_raw[:40]!r}; "
                    "put '✓' in column 1 (Done) and keep column 2 for the clean Slice title only"
                )
                continue

            if done_raw == "✓":
                done_bool = True
            elif done_raw == "":
                done_bool = False
            elif PURE_DASH_RE.fullmatch(done_raw):
                done_bool = False
            else:
                errors.append(
                    f"{prefix}line {row_ln}: invalid Done cell {done_raw!r}; "
                    "use '✓' for completed or leave column 1 blank for pending"
                )
                continue

            seq += 1
            blocks.append({"n": str(seq), "title": slice_raw, "done": done_bool})
        parsed_blocks = blocks

    out_blocks = parsed_blocks or []
    if gate_how_signed and not out_blocks and not errors:
        warnings.append(
            f"{prefix}Gate (How -> Increment) is signed but ## 3. How contains 0 extracted slices"
        )
    return out_blocks, errors, warnings


def attribute_slices_to_pbis(
    blocks: list[dict],
    selected_pbis: list[str],
    known_pbi_ids: set[str] | None = None,
) -> tuple[dict[str, dict[str, int]], list[str], list[str]]:
    """Attribute slices using prefix-family + known-ID matching and `_`-aware boundaries (`scrum-board-template.html:339`)."""
    per = {pid: {"t": 0, "d": 0} for pid in selected_pbis}
    errors: list[str] = []
    warnings: list[str] = []
    selected_set = set(selected_pbis)
    all_known = set(known_pbi_ids or ()) | selected_set

    prefixes: set[str] = set()
    has_numeric_ids = False
    for pid in all_known:
        m = re.match(r"^([A-Za-z]+-)\d+$", pid)
        if m:
            prefixes.add(m.group(1))
        elif re.fullmatch(r"\d+", pid):
            has_numeric_ids = True
    if not prefixes and not has_numeric_ids:
        prefixes.add("PBI-")

    # Build shorthand trap regex for active prefixes, e.g. `PBI-10..11`, `PBI-10/11`, `(PBI-10, 11)`
    shorthand_re = None
    if prefixes:
        pfx_union = "|".join(re.escape(p) for p in sorted(prefixes, key=len, reverse=True))
        shorthand_re = re.compile(
            r"(?<![A-Za-z0-9_-])(?:" + pfx_union + r")\d+[ \t]*(?:\.\.+|~|/|,[ \t]*(?=\d+\b))[ \t]*\d+\b",
            re.I,
        )

    # Candidate token patterns: exact prefix families (`PBI-\d+`) + exact known IDs + bracketed numeric IDs `(10)`
    cand_parts: list[str] = []
    if prefixes:
        pfx_union = "|".join(re.escape(p) for p in sorted(prefixes, key=len, reverse=True))
        cand_parts.append(r"(?:" + pfx_union + r")\d+")
    for kid in sorted(all_known, key=len, reverse=True):
        if not re.fullmatch(r"\d+", kid):
            cand_parts.append(re.escape(kid))
    token_re = (
        re.compile(r"(?<![A-Za-z0-9_-])(" + "|".join(cand_parts) + r")(?![A-Za-z0-9_-])", re.I)
        if cand_parts
        else None
    )
    # Canonical case map so `pbi-10` normalizes to `PBI-10` if in `all_known`
    canon_map = {k.upper(): k for k in all_known}

    for b in blocks:
        title = b["title"]
        if shorthand_re:
            sm = shorthand_re.search(title)
            if sm:
                errors.append(
                    f"slice #{b['n']} ({title!r}) uses PBI shorthand {sm.group(0)!r}; "
                    "write out each full PBI ID explicitly (e.g. '(PBI-10, PBI-11)')"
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
            # Pure numeric PBIs match only dedicated numeric tag parentheses like `(10)` or `(10, 11)`, never prose `(含 5 项字段)`
            for grp in re.findall(r"\(\s*(\d+(?:[ \t]*[,/，、;；][ \t]*\d+)*)\s*\)", title):
                for nm in re.finditer(r"\d+", grp):
                    tok = nm.group(0)
                    if tok not in mentioned:
                        mentioned.append(tok)

        unknown = [tok for tok in mentioned if tok not in selected_set]
        if unknown:
            errors.append(
                f"slice #{b['n']} ({title!r}) cites PBI(s) {unknown!r} not in Sprint selected PBIs {selected_pbis!r}"
            )
            continue

        if not mentioned:
            if len(selected_pbis) == 1:
                only = selected_pbis[0]
                per[only]["t"] += 1
                if b["done"]:
                    per[only]["d"] += 1
            elif len(selected_pbis) > 1:
                errors.append(
                    f"slice #{b['n']} ({title!r}) omits '(PBI-xxx)' attribution on a multi-PBI Sprint {selected_pbis!r}"
                )
            else:
                errors.append(
                    f"slice #{b['n']} ({title!r}) cannot be attributed because Sprint selected PBIs set is empty"
                )
        else:
            for pid in mentioned:
                per[pid]["t"] += 1
                if b["done"]:
                    per[pid]["d"] += 1

    if blocks and len(selected_pbis) > 1 and not errors:
        uncovered = [pid for pid in selected_pbis if per[pid]["t"] == 0]
        if uncovered:
            warnings.append(f"selected PBI(s) {uncovered!r} have 0 attributed slices in ## 3. How")

    return per, errors, warnings


class WatcherSnapshotState:
    """Hardened `fb-048` watcher state holder: resists `0 B` truncate frames & unclosed mid-stream writes."""

    def __init__(self) -> None:
        self.last_good_blocks: list[dict] = []
        self.stale_parse_error: str | None = None

    def ingest(self, text: str) -> dict:
        if not text or not text.strip():
            self.stale_parse_error = "transient empty file during non-atomic save"
            return {"blocks": list(self.last_good_blocks), "stale": True, "error": self.stale_parse_error}
        if self.last_good_blocks and not HOW_CLOSE_ANCHOR_RE.search(text):
            self.stale_parse_error = "transient partial write (closing Gate (How -> Increment) / ## 4. anchor missing)"
            return {"blocks": list(self.last_good_blocks), "stale": True, "error": self.stale_parse_error}
        blocks, errs, _ = parse_how_slices_a_plus(text)
        if errs:
            self.stale_parse_error = errs[0]
            return {"blocks": list(self.last_good_blocks), "stale": True, "error": self.stale_parse_error}
        self.last_good_blocks = blocks
        self.stale_parse_error = None
        return {"blocks": list(self.last_good_blocks), "stale": False, "error": None}


def selftest() -> int:
    failures: list[str] = []

    def check_case(name: str, cond: bool, detail: str = "") -> None:
        if not cond:
            failures.append(f"{name}: {detail}")

    # 1. Empty skeleton & placeholder row
    b, e, _ = parse_how_slices_a_plus("## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n")
    check_case("1_empty_skeleton", b == [] and e == [], f"b={b} e={e}")
    b, e, _ = parse_how_slices_a_plus(
        "## 3. How\n\n| Done | Slice | Actionable Plan |\n| --- | --- | --- |\n| <blank or ✓> | <Slice> | <Plan> |\n"
    )
    check_case("2_placeholder_skip", b == [] and e == [], f"b={b} e={e}")

    # 3. Valid bilingual + inline triple-backtick span before ## 3. How + trailing `\\|` escaped backslash (`Δ-3`, `Δ-4`)
    sample_ok = (
        "## 2. What\n\n```foo``` 行内三反引号绝不能把后续章节吞进假围栏。\n\n"
        "## 3. How\n\n"
        "```markdown\n| Done | Slice | Actionable Plan |\n| --- | --- | --- |\n| ✓ | 围栏假切片 | 忽略 |\n```\n\n"
        "| 完成 | 切片 | 行动计划 |\n"
        "| --- | --- | --- |\n"
        r"| ✓ | (PBI-1) 修复 UTF-8 BOM 与 Tier-2 沙盒 (fb-048, RAW-02) | 支持 `a \| b` 转义竖线并清理 C:\foo\\|" "\n"
        "|   | (PBI-10) 补测 test_PBI-1_lock 与打印入口 | 接入两步打印动作 |\n"
        "|   | (PBI-1, PBI-10) 联调收口 | 校验筛选后打印一致 |\n\n"
        "Gate (How → Increment): Pending\n"
    )
    b, e, _ = parse_how_slices_a_plus(sample_ok)
    check_case(
        "3_valid_with_inline_backticks_and_even_backslash",
        e == []
        and len(b) == 3
        and b[0]["done"] is True
        and b[1]["done"] is False,
        f"b={b} e={e}",
    )

    # 4. `Δ-1` + `Δ-5`: `UTF-8`, `Tier-2`, `fb-048`, `RAW-02`, and `test_PBI-1_lock` (`_` boundary) never misfire!
    per, ae, aw = attribute_slices_to_pbis(b, ["PBI-1", "PBI-10"])
    check_case(
        "4_attribution_no_utf8_false_positive_and_underscore_parity",
        ae == [] and aw == [] and per == {"PBI-1": {"t": 2, "d": 1}, "PBI-10": {"t": 2, "d": 0}},
        f"per={per} ae={ae} aw={aw}",
    )

    # 5. Pure numeric PBI IDs (`10`, `11`) supported inside `(...)` (`Δ-1`)
    per_num, ae_num, _ = attribute_slices_to_pbis(
        [{"n": "1", "title": "(10) 列表骨架 (含 5 项字段)", "done": True}, {"n": "2", "title": "(10, 11) 联调", "done": False}],
        ["10", "11"],
    )
    check_case(
        "5_numeric_pbi_ids",
        ae_num == [] and per_num == {"10": {"t": 2, "d": 1}, "11": {"t": 1, "d": 0}},
        f"per_num={per_num} ae_num={ae_num}",
    )

    # 6. `Δ-5`: PBI range/shorthand `(PBI-10..11)` / `(PBI-10, 11)` rejected explicitly instead of dropping `PBI-11`
    for sh in ("(PBI-10..11) 切片", "(PBI-10/11) 切片", "(PBI-10, 11) 切片"):
        _, ae_sh, _ = attribute_slices_to_pbis([{"n": "1", "title": sh, "done": False}], ["PBI-10", "PBI-11"])
        check_case(f"6_shorthand_rejected_{sh}", len(ae_sh) == 1 and "shorthand" in ae_sh[0], f"ae={ae_sh}")

    # 7. Single-PBI rollup vs out-of-Sprint explicit PBI error & 0-slice uncovered PBI warning
    per_s, ae_s, _ = attribute_slices_to_pbis([{"n": "1", "title": "无标签切片", "done": True}], ["PBI-1"])
    _, ae_bad, _ = attribute_slices_to_pbis([{"n": "1", "title": "误标 (PBI-99)", "done": True}], ["PBI-1"])
    _, ae_unc, aw_unc = attribute_slices_to_pbis([{"n": "1", "title": "(PBI-1) 只做了 1", "done": True}], ["PBI-1", "PBI-2"])
    check_case(
        "7_attribution_bounds_and_uncovered_warn",
        ae_s == [] and per_s["PBI-1"]["d"] == 1 and len(ae_bad) == 1 and ae_unc == [] and len(aw_unc) == 1,
        f"ae_bad={ae_bad} aw_unc={aw_unc}",
    )

    # 8. Invalid col-1 tokens & col-2 ticks (both leading and post-`(PBI-10) ✓`!) rejected (`Δ-5`)
    for bad_tok in ("[x]", "[ ]", "Done", "Yes", "✅", "✔"):
        _, e_tok, _ = parse_how_slices_a_plus(
            f"## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| {bad_tok} | 切片 | 计划 |\n"
        )
        check_case(f"8_bad_done_{bad_tok}", len(e_tok) == 1 and "invalid Done cell" in e_tok[0], f"e={e_tok}")
    for bad_s in ("✓ 旧行首打勾", "(PBI-10) ✓ 标签后打勾"):
        _, e_c2, _ = parse_how_slices_a_plus(
            f"## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n|   | {bad_s} | 计划 |\n"
        )
        check_case(f"8_col2_tick_{bad_s}", len(e_c2) == 1 and "found in Slice title" in e_c2[0], f"e={e_c2}")

    # 9. `Δ-4`: `> 3` unescaped pipe vs `< 3` trailing `\` before `|` produce distinct remediation hints
    _, e_gt3, _ = parse_how_slices_a_plus(
        "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | 筛选 | 用 `a || b` |\n"
    )
    _, e_lt3, _ = parse_how_slices_a_plus(
        "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n" + r"| ✓ | 清理 C:\foo\| 删夹 |" + "\n"
    )
    check_case(
        "9_distinct_col_count_hints",
        len(e_gt3) == 1
        and "escape literal '|'" in e_gt3[0]
        and len(e_lt3) == 1
        and "trailing '\\'" in e_lt3[0],
        f"gt3={e_gt3} lt3={e_lt3}",
    )

    # 10. `Δ-3`: Mid-table blank line split & outer-pipeless GFM table
    _, e_split, _ = parse_how_slices_a_plus(
        "## 3. How\n\n| Done | Slice | Actionable Plan |\n| --- | --- | --- |\n| ✓ | 第一片 | 计划 |\n\n|   | 被空行切断的第二片 | 计划 |\n"
    )
    b_pipeless, e_pipeless, _ = parse_how_slices_a_plus(
        "## 3. How\n\nDone | Slice | Actionable Plan\n:---: | --- | ---\n✓ | 无外框表切片 | 正常提取\n"
    )
    check_case(
        "10_mid_table_split_and_pipeless_gfm",
        len(e_split) == 1 and "orphaned table rows" in e_split[0] and e_pipeless == [] and len(b_pipeless) == 1,
        f"e_split={e_split} b_pipeless={b_pipeless} e_pipeless={e_pipeless}",
    )

    # 11. Corrupted separator, duplicate table, legacy 2-col & 4-col, and post-Gate 0-slice warning
    _, e_sep, _ = parse_how_slices_a_plus("## 3. How\n\n| Done | Slice | Actionable Plan |\n| ✓ | 缺分隔行 | 计划 |\n")
    _, e_dup, _ = parse_how_slices_a_plus(
        "## 3. How\n\n| Done | Slice | Actionable Plan |\n| --- | --- | --- |\n| ✓ | 表一 | 计划 |\n\n"
        "| Done | Slice | Actionable Plan |\n| --- | --- | --- |\n|   | 表二 | 计划 |\n"
    )
    _, e_2c, _ = parse_how_slices_a_plus("## 3. How\n\n| Slice | Actionable Plan |\n| --- | --- |\n| ✓ 旧表 | 计划 |\n")
    _, e_4c, _ = parse_how_slices_a_plus(
        "## 3. How\n\n| # | Work item | Plan | Done when |\n| --- | --- | --- | --- |\n| 1 | 旧项 | 计划 | ✓ |\n"
    )
    _, _, w_gate = parse_how_slices_a_plus(
        "## 3. How\n\n| Done | Slice | Actionable Plan |\n| --- | --- | --- |\n", gate_how_signed=True
    )
    check_case(
        "11_structural_and_legacy_guards",
        len(e_sep) == 1 and len(e_dup) == 1 and len(e_2c) == 1 and len(e_4c) == 1 and len(w_gate) == 1,
        f"sep={e_sep} dup={e_dup} 2c={e_2c} 4c={e_4c} w_gate={w_gate}",
    )

    # 12. `Δ-2`: Watcher survives `0 B` truncate, mid-header flush without closing Gate, and half-row write!
    watcher = WatcherSnapshotState()
    s1 = watcher.ingest(sample_ok)
    s_zero = watcher.ingest("")
    s_unclosed = watcher.ingest("## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n")
    s_halfrow = watcher.ingest("## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | 半行\nGate (How → Increment): Pending\n")
    s_recover = watcher.ingest(sample_ok)
    check_case(
        "12_watcher_zero_byte_and_unclosed_resilience",
        not s1["stale"]
        and len(s1["blocks"]) == 3
        and s_zero["stale"]
        and len(s_zero["blocks"]) == 3
        and s_unclosed["stale"]
        and len(s_unclosed["blocks"]) == 3
        and s_halfrow["stale"]
        and len(s_halfrow["blocks"]) == 3
        and not s_recover["stale"]
        and len(s_recover["blocks"]) == 3,
        f"zero={s_zero} unclosed={s_unclosed} half={s_halfrow}",
    )

    if failures:
        for f in failures:
            print("FAIL:", f, file=sys.stderr)
        return 1
    print("PASS: how_parser_proto v2 selftest (24 assertions across 12 scenario groups)")
    return 0


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        raise SystemExit(selftest())
    target = sys.argv[1] if len(sys.argv) > 1 else ""
    if not target:
        print("Usage: python how_parser_proto.py --selftest | <markdown-file>")
        raise SystemExit(0)
    with open(target, encoding="utf-8") as fh:
        blocks, errs, warns = parse_how_slices_a_plus(fh.read(), ident=target)
    print("BLOCKS:", blocks)
    print("ERRORS:", errs)
    print("WARNINGS:", warns)
    raise SystemExit(1 if errs else 0)
