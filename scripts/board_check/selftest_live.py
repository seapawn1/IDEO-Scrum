"""Live/offline dual-mode board_check selftest suite, importlib facade contract test, and selftest orchestrator."""
import copy
import importlib.util
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

from board_check.constants import HERE, PRODUCT_LOG, REPO, TEMPLATE
from board_check.discovery import _clean_git_env, discover, read_log
from board_check.fixtures_helper import (
    ACME_SUMM,
    build_fixture,
    make_page,
    reference_data as _live_reference_data,
    run_node_dom,
)
from board_check.parser import ideo_header, resolve_ideo_target
from board_check.selftest_core import run_core
from board_check.selftest_rules import run_rules
from board_check.validator import check_page, read_project


def run_live(ctx):
    reference_data = ctx['reference_data']
    tpl = ctx['tpl']
    tmp = ctx['tmp']
    failures = ctx['failures']
    check = ctx['check']
    ideo_data = ctx['ideo_data']
    acme = ctx['acme']
    zh_ref = ctx['zh_ref']
    cases = 0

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

    # 8n. Sprint 53 (PBI-156): verify cold-start `python -X utf8 -I -B` importlib.util.spec_from_file_location
    # facade parity with stranger_test/{driver,verify}.py, full public API symbol inventory, and multi-worktree isolation.
    check_py = HERE / 'check.py'
    full_public_syms = (
        'HERE', 'REPO', 'TEMPLATE', 'PLACEHOLDER', 'LEGACY_DOCS_DIR', 'LEGACY_SPRINT_ARCHIVE_DIR',
        'BLOCK_RE', 'LOG_FILES', 'PRODUCT_LOG', 'PATHS', 'GROUPS', 'IDEO_MODES', 'SPRINT_GATE_SPECS',
        'ACME_SUMM', 'match_pbi_field', 'match_sprint_gate', 'match_ideo_gate', 'git', 'git_raw',
        'norm_nl', 'inspect_workspace_path', 'is_safe_folder_id', 'is_safe_ideo_id', 'discover',
        'read_log', 'find_product_log', 'iter_unfenced', 'is_table_sep_row', 'is_valid_table',
        'commitments', 'sprint_header', 'now_line', 'split_header_segments', 'waiting_line',
        'ideo_header', 'resolve_ideo_target', 'split_table_row', 'parse_table_rows', 'table_after',
        'sprint_selected_items', 'is_gate_signed', 'sprint_gates', 'ideo_gates', 'extract_product_name',
        'parse_product_items', 'split_gfm_table_row', 'extract_how_table_blocks', 'how_slices',
        'attribute_slices_to_pbis', 'work_item_table', 'map_labels', 'squash', 'read_project',
        'split_page', 'check_page', 'eq', 'expected_item_group', 'in_map', 'stop_warnings',
        'check_data', 'render_counts', 'reference_data', 'make_page', 'build_fixture', 'run_node_dom',
        'selftest', 'main',
    )
    alt_repo = pathlib.Path(tmp) / 'alt_worktree'
    alt_bc = alt_repo / 'scripts' / 'board_check'
    alt_bc.mkdir(parents=True, exist_ok=True)
    for py_file in HERE.glob('*.py'):
        shutil.copy2(py_file, alt_bc / py_file.name)
    cold_probe = (
        "import importlib.util, json, pathlib, sys\n"
        "check_py = pathlib.Path(sys.argv[1])\n"
        "alt_check_py = pathlib.Path(sys.argv[2])\n"
        "acme_dir = pathlib.Path(sys.argv[3])\n"
        "syms = json.loads(sys.argv[4])\n"
        "summ = json.loads(sys.argv[5])\n"
        "results = []\n"
        "loaded_mods = []\n"
        "for mod_name in ('bc', 'board_check_check'):\n"
        "    spec = importlib.util.spec_from_file_location(mod_name, check_py)\n"
        "    mod = importlib.util.module_from_spec(spec)\n"
        "    spec.loader.exec_module(mod)\n"
        "    loaded_mods.append(mod)\n"
        "    missing = [s for s in syms if not hasattr(mod, s)]\n"
        "    tpl_txt = mod.TEMPLATE.read_text(encoding='utf-8')\n"
        "    data = mod.reference_data(acme_dir, summ, generated='2026-12-13 18:00')\n"
        "    page = mod.make_page(data, tpl_txt)\n"
        "    errs, warns = mod.check_page(page, acme_dir, tpl_txt)\n"
        "    results.append({'mod': mod_name, 'missing': missing, 'errs': errs, 'warns': warns, 'here': str(mod.HERE.resolve())})\n"
        "spec_alt = importlib.util.spec_from_file_location('bc_alt', alt_check_py)\n"
        "mod_alt = importlib.util.module_from_spec(spec_alt)\n"
        "spec_alt.loader.exec_module(mod_alt)\n"
        "out = {\n"
        "    'results': results,\n"
        "    'main_here': str(loaded_mods[0].HERE.resolve()),\n"
        "    'alt_here': str(mod_alt.HERE.resolve()),\n"
        "    'alt_tpl': str(mod_alt.TEMPLATE.resolve()),\n"
        "    'main_tpl': str(loaded_mods[0].TEMPLATE.resolve()),\n"
        "}\n"
        "print(json.dumps(out))\n"
    )
    probe_proc = subprocess.run(
        [
            sys.executable, '-X', 'utf8', '-I', '-B', '-c', cold_probe,
            str(check_py), str(alt_bc / 'check.py'), str(acme),
            json.dumps(list(full_public_syms)), json.dumps(ACME_SUMM, ensure_ascii=False),
        ],
        cwd=tmp, capture_output=True, text=True, encoding='utf-8', env=_clean_git_env(),
    )
    cases += 1
    if probe_proc.returncode != 0:
        failures.append('Sprint 53 cold-start -I -B facade probe failed (rc=%s): %s' % (probe_proc.returncode, probe_proc.stderr))
    else:
        probe_out = json.loads(probe_proc.stdout)
        for item in probe_out['results']:
            cases += 1
            if item['missing']:
                failures.append('Sprint 53 cold-start facade (%s) missing symbols: %r' % (item['mod'], item['missing']))
            cases += 1
            if item['errs'] or item['warns']:
                failures.append('Sprint 53 cold-start facade (%s) round-trip failed: errs=%r warns=%r' % (item['mod'], item['errs'], item['warns']))
        cases += 1
        if (
            probe_out['main_here'] == probe_out['alt_here']
            or probe_out['alt_here'] != str(alt_bc.resolve())
            or probe_out['main_tpl'] == probe_out['alt_tpl']
        ):
            failures.append('Sprint 53 multi-worktree sys.modules isolation failed: %r' % probe_out)

    ctx['cases'] += cases


def selftest():
    _live_ref = _live_reference_data

    def reference_data(r, s, generated='2026-12-13 18:00'):
        return _live_ref(r, s, generated=generated)

    tpl = TEMPLATE.read_text(encoding='utf-8')
    tmp = tempfile.mkdtemp(prefix='board-selftest-')
    failures = []
    ctx = {
        '_live_ref': _live_ref,
        'reference_data': reference_data,
        'tpl': tpl,
        'tmp': tmp,
        'failures': failures,
        'cases': 0,
    }

    def check(label, data=None, page=None, project=None, want_ok=True, expect='', expect_warning='', forbid_warning=False):
        ctx['cases'] += 1
        p = page if page is not None else make_page(data, tpl)
        errs, warns = check_page(p, project, tpl)
        ok = not errs
        if ok != want_ok:
            failures.append('%s: expected ok=%s, got ok=%s (errors=%s)' % (label, want_ok, ok, errs))
        elif expect and not any(expect in e for e in errs):
            failures.append('%s: expected error containing %r, got %s' % (label, expect, errs))
        elif expect_warning and not any(expect_warning in w for w in warns):
            failures.append('%s: expected warning containing %r, got %s' % (label, expect_warning, warns))
        elif forbid_warning and warns:
            failures.append('%s: expected 0 warnings, got %s' % (label, warns))

    def card_data(data, ident):
        return next(c for c in data['sprints'] if c['id'] == ident)

    def ideo_data(data, ident):
        return next(c for c in data['ideos'] if c['id'] == ident)

    ctx['check'] = check
    ctx['card_data'] = card_data
    ctx['ideo_data'] = ideo_data

    try:
        run_core(ctx)
        run_rules(ctx)
        run_live(ctx)
    finally:
        if os.name == 'nt':
            jpath = pathlib.Path(tmp) / 'm10link/scrum/ideo-outside'
            if jpath.exists() or os.path.lexists(jpath):
                subprocess.run(['cmd', '/c', 'rmdir', str(jpath)], capture_output=True)
        shutil.rmtree(tmp, ignore_errors=True)
    print(json.dumps({'selftest': 'ok' if not failures else 'FAILED', 'cases': ctx['cases'], 'failures': failures}, ensure_ascii=False, indent=1))
    return 0 if not failures else 1
