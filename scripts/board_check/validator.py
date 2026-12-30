"""Project log loader, ScrumBoard.html page/data validator, and headless browser count check."""
import json
import os
import pathlib
import re
import subprocess

from board_check.constants import (
    ARCHITECTURE_HEADING_RE,
    BLOCK_RE,
    BROWSERS,
    GROUPS,
    IDEO_MODES,
    LATER_STATUS_RE,
    PLACEHOLDER,
    PRODUCT_NAME_SPLIT_RE,
    SPRINT_GATE_SPECS,
)
from board_check.discovery import (
    _reject_json_constant,
    discover,
    find_product_log,
    is_safe_folder_id,
    is_safe_ideo_id,
    norm_nl,
    read_log,
)
from board_check.how_table import _how_slices_with_lines, attribute_slices_to_pbis
from board_check.parser import (
    commitments,
    extract_product_name,
    ideo_gates,
    ideo_header,
    map_labels,
    parse_product_items,
    resolve_ideo_target,
    sprint_gates,
    sprint_header,
    sprint_selected_items,
    squash,
)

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
                    "map_labels": map_labels(text, ARCHITECTURE_HEADING_RE), "source": product_source}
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
