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
import json
import pathlib
import sys

# Bootstrap scripts/ onto sys.path so `python -X utf8 -I` and importlib.util.spec_from_file_location resolve board_check.*
# If another worktree/checkout's board_check package is already cached in sys.modules, evict stale entries to prevent
# cross-checkout contamination of HERE/TEMPLATE across multiple checkouts loaded in one Python process.
_HERE = pathlib.Path(__file__).resolve().parent
_SCRIPTS_DIR = str(_HERE.parent)
_existing_pkg = sys.modules.get("board_check")
_existing_file = getattr(_existing_pkg, "__file__", None)
if _existing_pkg is not None and (
    not _existing_file or pathlib.Path(_existing_file).resolve().parent != _HERE
):
    for _k in [k for k in sys.modules if k == "board_check" or k.startswith("board_check.")]:
        del sys.modules[_k]
if _SCRIPTS_DIR in sys.path:
    sys.path.remove(_SCRIPTS_DIR)
sys.path.insert(0, _SCRIPTS_DIR)

from board_check.constants import *  # noqa: F401,F403 — public facade re-export
from board_check.discovery import (  # noqa: F401
    _clean_git_env,
    _git_branches,
    _is_link_or_junction,
    _reject_json_constant,
    discover,
    find_product_log,
    git,
    git_raw,
    inspect_workspace_path,
    is_safe_folder_id,
    is_safe_ideo_id,
    norm_nl,
    read_log,
)
from board_check.parser import (  # noqa: F401
    _consume_pbi_tokens,
    _fence_close,
    _fence_open,
    commitments,
    extract_product_name,
    ideo_gates,
    ideo_header,
    is_gate_signed,
    is_table_sep_row,
    is_valid_table,
    iter_unfenced,
    map_labels,
    now_line,
    parse_product_items,
    parse_table_rows,
    resolve_ideo_target,
    split_header_segments,
    split_table_row,
    sprint_gates,
    sprint_header,
    sprint_selected_items,
    squash,
    table_after,
    waiting_line,
)
from board_check.how_table import (  # noqa: F401
    _has_single_unescaped_pipe,
    _how_slices_with_lines,
    _looks_like_how_table_line,
    _unescape_gfm_table_cell,
    attribute_slices_to_pbis,
    extract_how_table_blocks,
    how_slices,
    split_gfm_table_row,
    work_item_table,
)
from board_check.validator import (  # noqa: F401
    check_data,
    check_page,
    eq,
    expected_item_group,
    in_map,
    read_project,
    render_counts,
    split_page,
    stop_warnings,
)
from board_check.fixtures_helper import (  # noqa: F401
    ACME_SUMM,
    build_fixture,
    make_page,
    reference_data,
    run_node_dom,
)
from board_check.selftest_live import selftest  # noqa: F401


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
