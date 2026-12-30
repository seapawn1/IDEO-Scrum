"""Rule & schema board_check selftest suite: Sprint 40-49 chunked PB, R3/R7/R8, retained prototypes, and 3-col How."""
import copy
import json
import os
import pathlib
import re
import shutil
import subprocess

from board_check.constants import (
    ARCHITECTURE_HEADING_RE,
    CHAPTER3_HEADING_RE,
    HOW_SECTION_RE,
    LEGACY_SPRINT_ARCHIVE_DIR,
    PRODUCT_LOG,
    REFINEMENT_SECTION_RE,
    REPO,
    TEMPLATE,
)
from board_check.discovery import _clean_git_env, discover, find_product_log
from board_check.fixtures_helper import ACME_SUMM, build_fixture, make_page, run_node_dom
from board_check.how_table import attribute_slices_to_pbis, extract_how_table_blocks, how_slices, split_gfm_table_row
from board_check.parser import (
    ideo_gates,
    ideo_header,
    is_gate_signed,
    parse_product_items,
    sprint_gates,
    sprint_header,
    sprint_selected_items,
)
from board_check.validator import check_page, read_project


def run_rules(ctx):
    _live_ref = ctx['_live_ref']
    reference_data = ctx['reference_data']
    tpl = ctx['tpl']
    tmp = ctx['tmp']
    failures = ctx['failures']
    check = ctx['check']
    card_data = ctx['card_data']
    ideo_data = ctx['ideo_data']
    acme = ctx['acme']
    ref = ctx['ref']
    mutate = ctx['mutate']
    cases = 0

    # 8. Sprint 40/41 (PBI-129, PBI-131, PBI-132): chunked ProductBacklog, retired archive index, legacy migration errors, 5-Gate, IDEO 5-mode loop, Waiting, em-dash name, single-PBI rollup.
    # 8a. Unfilled product-backlog-template.md skips placeholder block cleanly (items=[], no closed key, 0 errors).
    utpl_proj = pathlib.Path(tmp) / "unfilledtpl"
    (utpl_proj / "scrum").mkdir(parents=True)
    (utpl_proj / "scrum/ProductBacklog.md").write_text(
        (REPO / "plugins/ideo-scrum/template/product-backlog-template.md").read_text(encoding="utf-8")
        .replace("<product statement>", "DemoApp — a lean CLI tool.")
        .replace("<Product Goal>", "Ship v1 cleanly."),
        encoding="utf-8",
    )
    utpl_ref = reference_data(utpl_proj, {})
    cases += 2
    if utpl_ref["items"] != [] or "closed" in utpl_ref["product"] or utpl_ref["product"]["name"] != "DemoApp":
        failures.append("Sprint 40/41 unfilled template / em-dash split failed: %r" % utpl_ref)
    check("Sprint 40/41 unfilled product-backlog-template.md passes without closed", utpl_ref, project=utpl_proj, forbid_warning=True)
    utpl_dom, _ = run_node_dom(tpl, utpl_ref)
    cases += 1
    if utpl_dom["closedText"] != "":
        failures.append("No .closed badge should render: %r" % utpl_dom["closedText"])

    # 8b. Full-width Chinese colons & bold-inside colons in flattened chapter 3 + Chinese em-dash product.name + single-PBI rollup + Waiting alert.
    s40_proj = pathlib.Path(tmp) / "s40zh"
    (s40_proj / "scrum/sprint-01-core").mkdir(parents=True)
    (s40_proj / "scrum/ideo-loop").mkdir(parents=True)
    (s40_proj / "scrum/ProductBacklog.md").write_text(
        "# Product Backlog — IDEO-Scrum\n\n"
        "## 1. 产品\n\n### 1.1 Product\n\n| 承诺 | IDEO-Scrum——面向单人与 AI 协同的方法论插件。 |\n| --- | --- |\n\n"
        "### 1.2 Product Goal\n\n| 承诺 | 轻薄产品日志与忠实看板。 |\n| --- | --- |\n\n"
        "## 3. Product Backlog Items\n\n"
        "### PBI-9：全角冒号标题\n\n"
        "- **状态**：在冲刺中\n"
        "- **规模：** M\n"
        "- **位置**：核心模块\n"
        "- **用户故事**：作为用户……\n"
        "- **精化**：支持中文全角冒号与加粗内置冒号。\n\n"
        "### PBI-10: 无估算待选条目\n\n"
        "- **Status**: next\n"
        "- **Size**:\n",
        encoding="utf-8",
    )
    (s40_proj / "scrum/sprint-01-core/SprintBacklog.md").write_text(
        "# Sprint Backlog — Sprint 01 (core)\n\n"
        "> Started: 2026-12-13 | Branch: sprint-01-core\n"
        "> Now: Increment\n"
        "> Waiting for PO: 请确认微决策 A/B\n\n"
        "## 1. Why\n\n### 1.1 Sprint Goal\n\n| 承诺 | 端到端闭环：全部切片完成。 |\n| --- | --- |\n\n"
        "Gate (Why → What): 2026-12-13T17:00:00+08:00 — Approved via timed-waiting\n\n"
        "## 2. What\n\n### 2.2 Refinement\n\n选中条目：PBI-9\n\n"
        "Gate (What → How): 2026-12-13T17:30:00+08:00 — PO 放行（git push 等待收官，节点 <= 6,144 B -> ok）\n\n"
        "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n"
        "| ✓ | 切片一 | 未标 PBI 号的单条目冲刺自动归因 |\n"
        "| ✓ | 切片二 | 全部完成点亮条目 |\n\n"
        "Gate (How → Increment): 2026-12-13T18:00:00+08:00 — Rejected by PO\n"
        "Gate (How → Increment): 2026-12-13T18:05:00+08:00 — PO 批准修订后放行\n\n"
        "## 4. Increment\n\nGate (Increment → Test): 2026-12-13T18:30:00+08:00 — 驳回返工\n\n"
        "## 5. Test\n\nGate (Test → Close): <Pending, or timestamp — decision>\n",
        encoding="utf-8",
    )
    (s40_proj / "scrum/ideo-loop/IdeoBacklog.md").write_text(
        "# IDEO Backlog — loop\n\n"
        "> Opened: 2026-12-13 | Question: 非线性回环门禁末次生效？ | For: ../sprint-01-core/SprintBacklog.md\n"
        "> Now: Prototype 第二轮\n"
        "> Waiting for PO: 选定原型方案\n\n"
        "## 1. Empathize\nGate (Empathize → Define): 2026-12-13 — Done\n"
        "## 2. Define\nGate (Define → Prototype): 2026-12-13 — Skipped Ideate\n"
        "## 4. Prototype\nGate (Prototype → Test): 2026-12-13T10:00:00+08:00 — Round 1\n"
        "Gate (Prototype → Test): Pending\n"
        "## 5. Test\nGate (Test → <Next mode or Close>): Pending\n",
        encoding="utf-8",
    )
    s40_ref = reference_data(s40_proj, {})
    cases += 8
    if s40_ref["product"]["name"] != "IDEO-Scrum" or "closed" in s40_ref["product"]:
        failures.append("Sprint 40/41 product.name em-dash or retired closed key failed: %r" % s40_ref["product"])
    if len(s40_ref["items"]) != 2 or s40_ref["items"][0]["size"] != "M" or s40_ref["items"][1]["size"] != "":
        failures.append("Sprint 40 full-width / bold-inside / blank size parse failed: %r" % s40_ref["items"])
    sp_g = s40_ref["sprints"][0]["gates"]
    if [g["signed"] for g in sp_g] != [True, True, True, False, False]:
        failures.append("Sprint 40 5-Gate timed-waiting/last-match-wins/refusal parse failed: %r" % sp_g)
    id_g = s40_ref["ideos"][0]["gates"]
    if ([(g["mode"], g["signed"], g["next"]) for g in id_g]
            != [("Empathize", True, "Define"), ("Define", True, "Prototype"),
                ("Prototype", False, "Test"), ("Test", False, "")]):
        failures.append("Sprint 40 IDEO cropped-mode Gate last-match-wins failed: %r" % id_g)
    check("Sprint 40 full zh/en chunked log + 5-Gate + IDEO loop passes", s40_ref, project=s40_proj, forbid_warning=True)
    mutate("Sprint 40 unsplit em-dash product.name rejected",
           lambda d: d["product"].update(name="IDEO-Scrum——面向单人与 AI 协同的方法论插件。"),
           "not split at the product statement delimiter", base=s40_ref, project=s40_proj)
    mutate("Sprint 40 sprint gate signed flip rejected",
           lambda d: d["sprints"][0]["gates"][0].update(signed=False),
           "sprint sprint-01-core gates", base=s40_ref, project=s40_proj)
    mutate("Sprint 40 sprint waiting tampered rejected",
           lambda d: d["sprints"][0].update(waiting="None"),
           "sprint sprint-01-core waiting", base=s40_ref, project=s40_proj)
    mutate("Sprint 40 IDEO gate tampered rejected",
           lambda d: d["ideos"][0]["gates"][0].update(next="Ideate"),
           "ideo ideo-loop gates", base=s40_ref, project=s40_proj)
    s40_dom, _ = run_node_dom(tpl, s40_ref)
    if (len(s40_dom["waitBoxes"]) != 2
            or "请确认微决策 A/B" not in s40_dom["waitBoxes"][0]
            or "选定原型方案" not in s40_dom["waitBoxes"][1]):
        failures.append("Sprint 40 Waiting for PO banners missing: %r" % s40_dom["waitBoxes"])
    if not s40_dom["routeItems"] or not s40_dom["routeItems"][0]["done"] or s40_dom["routeItems"][0]["progress"] != "✓ 2 / 2 切片":
        failures.append("Sprint 40 single-PBI rollup + .pn.done failed: %r" % s40_dom["routeItems"])
    if not s40_dom["spNodes"][0]["chips"][0]["full"] or "Gate 3/5" not in s40_dom["spNodes"][0]["metaText"]:
        failures.append("Sprint 40 overview single-PBI chip / Gate 3/5 badge failed: %r" % s40_dom["spNodes"][0])
    if len(s40_dom["gateStrips"]) != 2 or len(s40_dom["gateStrips"][0]) != 5 or len(s40_dom["gateStrips"][1]) != 4:
        failures.append("Sprint 40 Sprint/IDEO cropped-mode DOM strips count mismatch: %r" % s40_dom["gateStrips"])

    # 8c. Legacy unmigrated format hard errors (7-col directly under ## 3, inline 3.2, legacy 3.1, unpromoted ####, unnumbered subheads, 4-col How, 3-col Slice).
    leg7 = build_fixture("acme", pathlib.Path(tmp) / "leg7")
    (leg7 / "scrum/ProductBacklog.md").write_text(
        "## 1.1 Product\n| Commitment | X: y |\n| --- | --- |\n## 1.2 Product Goal\n| Commitment | G |\n| --- | --- |\n"
        "## 3. Product Backlog Items\n| # | Title | User story | Place | Status | Size | Refinement |\n| --- | --- | --- | --- | --- | --- | --- |\n| PBI-1 | Old | s | p | next | S | r |\n",
        encoding="utf-8",
    )
    check("Sprint 40/42 legacy 7-column table directly under ## 3 rejected with migration hint", ref, project=leg7,
          want_ok=False, expect="legacy table format")

    for tag_31, body_31 in (
        ("under_h2_en", "## 3. Product Backlog Items\n### 3.1 Current items\n#### PBI-1: Old\n- **Status**: next\n"),
        ("under_h2_zh", "## 3. Product Backlog Items\n### 3.1 当前的 PBI\n#### PBI-1: 旧项\n- **状态**: 待选\n"),
        ("standalone_h3", "### 3.1 Current items\n#### PBI-1: Old\n- **Status**: next\n"),
        ("standalone_h2", "## 3.1 Current items\n### PBI-1: Old\n- **Status**: next\n"),
    ):
        p31 = build_fixture("acme", pathlib.Path(tmp) / ("leg31_" + tag_31))
        (p31 / "scrum/ProductBacklog.md").write_text(
            "## 1.1 Product\n| Commitment | X: y |\n| --- | --- |\n## 1.2 Product Goal\n| Commitment | G |\n| --- | --- |\n" + body_31,
            encoding="utf-8",
        )
        check("Sprint 42 legacy 3.1 (%s) rejected with migration hint" % tag_31, ref, project=p31,
              want_ok=False, expect="legacy section 3.1")

    for tag_sub, h_sub in (
        ("en_cur", "### Current items"),
        ("en_done", "### Done and closed"),
        ("zh_cur", "### 当前的 PBI"),
        ("zh_cur_items", "### 当前条目"),
        ("zh_existing", "### 现有条目"),
    ):
        psub = build_fixture("acme", pathlib.Path(tmp) / ("legsub_" + tag_sub))
        (psub / "scrum/ProductBacklog.md").write_text(
            "## 1.1 Product\n| Commitment | X: y |\n| --- | --- |\n## 1.2 Product Goal\n| Commitment | G |\n| --- | --- |\n"
            "## 3. Product Backlog Items\n" + h_sub + "\n#### PBI-1: Old\n- **Status**: next\n",
            encoding="utf-8",
        )
        check("Sprint 42 residual unnumbered subheading (%s) rejected" % tag_sub, ref, project=psub,
              want_ok=False, expect="legacy subsection heading")

    ph4_only = build_fixture("acme", pathlib.Path(tmp) / "leg_h4_only")
    (ph4_only / "scrum/ProductBacklog.md").write_text(
        "## 1.1 Product\n| Commitment | X: y |\n| --- | --- |\n## 1.2 Product Goal\n| Commitment | G |\n| --- | --- |\n"
        "## 3. Product Backlog Items\n#### PBI-1: Unpromoted card\n- **Status**: next\n",
        encoding="utf-8",
    )
    check("Sprint 42 standalone unpromoted #### PBI card rejected", ref, project=ph4_only,
          want_ok=False, expect="unpromoted item heading")

    ph4_mix = build_fixture("acme", pathlib.Path(tmp) / "leg_h4_mix")
    (ph4_mix / "scrum/ProductBacklog.md").write_text(
        "## 1.1 Product\n| Commitment | X: y |\n| --- | --- |\n## 1.2 Product Goal\n| Commitment | G |\n| --- | --- |\n"
        "## 3. Product Backlog Items\n"
        "### PBI-1: Valid\n- **Status**: next\n"
        "#### PBI-2：漏升标题\n- **状态**：待选\n",
        encoding="utf-8",
    )
    check("Sprint 42 mixed ### PBI-1 + unpromoted #### PBI-2 rejected", ref, project=ph4_mix,
          want_ok=False, expect="unpromoted item heading")

    # R3: verify short-circuit suppresses secondary "the log lists []" noise and uses self-contained template reference
    r3_errs, _ = check_page(make_page(ref, tpl), ph4_only, template_text=tpl)
    cases += 1
    if any("the log lists []" in e for e in r3_errs) or not any("ideo-scrum's product-backlog-template.md" in e for e in r3_errs):
        failures.append("R3 format_errors short-circuit or self-contained template hint failed: %r" % r3_errs)

    # R3: Refinement #### 1：备选 / #### FB-014： / non-bold - 位置： stay valid; #### PBI-2 / bold Status rejected
    ref_ok = build_fixture("acme", pathlib.Path(tmp) / "r3_ref_ok")
    (ref_ok / "scrum/ProductBacklog.md").write_text(
        "# Product Backlog\n\n## 1.1 Product\n| Commitment | Bolt: fast widget |\n| --- | --- |\n"
        "## 1.2 Product Goal\n| Commitment | Ship clean |\n| --- | --- |\n"
        "## 3. Product Backlog Items\n"
        "### PBI-1: Alpha item\n"
        "- **状态**：在冲刺中\n- **规模**：S\n- **位置**：核心\n- **用户故事**：故事\n"
        "- **精化**：说明\n"
        "#### 1：备选路线\n- 位置：模块 A（非粗体）\n"
        "#### FB-014：用户反馈原文\n- 记录内容\n",
        encoding="utf-8",
    )
    (ref_ok / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
        "# Sprint 01\n> Now: Build | Waiting for PO: None\n\n"
        "### 1.1 Sprint Goal\n| Commitment | Fast delivery |\n| --- | --- |\n"
        "Gate (Why → What): 2026-12-22 — PO approved\n\n"
        "## 2. What\nSelected PBIs: PBI-1\n\n"
        "## 3. How\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | Step one (PBI-1) | done |\n",
        encoding="utf-8",
    )
    shutil.rmtree(ref_ok / "scrum/sprint-02-beta")
    shutil.rmtree(ref_ok / "scrum/ideo-checkout-flow")
    ref_ok_data = reference_data(ref_ok, {}, generated="2026-12-22 13:40")
    check("R3 Refinement #### 1：/#### FB-014：/non-bold - 位置： allowed", ref_ok_data, project=ref_ok, forbid_warning=True)

    ref_bad_pbi = build_fixture("acme", pathlib.Path(tmp) / "r3_ref_bad_pbi")
    (ref_bad_pbi / "scrum/ProductBacklog.md").write_text(
        (ref_ok / "scrum/ProductBacklog.md").read_text("utf-8") + "\n#### PBI-2：漏升标题\n",
        encoding="utf-8",
    )
    check("R3 Refinement #### PBI-2： without fields still rejected", ref_ok_data, project=ref_bad_pbi,
          want_ok=False, expect="unpromoted item heading")

    ref_bad_status = build_fixture("acme", pathlib.Path(tmp) / "r3_ref_bad_status")
    (ref_bad_status / "scrum/ProductBacklog.md").write_text(
        (ref_ok / "scrum/ProductBacklog.md").read_text("utf-8") + "\n#### CardX: 漏升卡片\n- **状态**：待选\n",
        encoding="utf-8",
    )
    check("R3 Refinement #### with bold Status rejected", ref_ok_data, project=ref_bad_status,
          want_ok=False, expect="unpromoted item heading")

    leg32 = build_fixture("acme", pathlib.Path(tmp) / "leg32")
    (leg32 / "scrum/ProductBacklog.md").write_text(
        (leg32 / "scrum/ProductBacklog.md").read_text(encoding="utf-8")
        + "\n## 3.2 Done and closed\n\n| # | Title | Result | Source |\n| --- | --- | --- | --- |\n",
        encoding="utf-8",
    )
    check("Sprint 40 legacy inline §3.2 rejected with migration hint", ref, project=leg32,
          want_ok=False, expect="legacy section 3.2")

    leg4h = build_fixture("acme", pathlib.Path(tmp) / "leg4h")
    (leg4h / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
        re.sub(
            r"## 3\. How[\s\S]*?(?=## 4\.)",
            "## 3. How\n\n| # | Work item | Output | Done when |\n| --- | --- | --- | --- |\n| 1 | Old | out | ✓ ok |\n\n",
            (leg4h / "scrum/sprint-01-alpha/SprintBacklog.md").read_text(encoding="utf-8"),
        ),
        encoding="utf-8",
    )
    check("Sprint 40 legacy 4-column How table rejected with migration hint", ref, project=leg4h,
          want_ok=False, expect="legacy 4-column Work item")

    bad3s = build_fixture("acme", pathlib.Path(tmp) / "bad3s")
    (bad3s / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
        re.sub(
            r"## 3\. How[\s\S]*?(?=## 4\.)",
            "## 3. How\n\n| Slice | Actionable Plan | Status |\n| --- | --- | --- |\n| A | plan | done |\n\n",
            (bad3s / "scrum/sprint-01-alpha/SprintBacklog.md").read_text(encoding="utf-8"),
        ),
        encoding="utf-8",
    )
    check("Sprint 40/49 invalid 3-column Slice | Actionable Plan | Status schema rejected", ref, project=bad3s,
          want_ok=False, expect="invalid Slice table schema")

    # 8d. Sprint 41 (PBI-132): even if a legacy uncleaned archive directory exists, board ignores it cleanly and template never renders .closed.
    s41_legacy = build_fixture("acme", pathlib.Path(tmp) / "s41_legacy_ign")
    (s41_legacy / LEGACY_SPRINT_ARCHIVE_DIR).mkdir(parents=True, exist_ok=True)
    (s41_legacy / LEGACY_SPRINT_ARCHIVE_DIR / "README.md").write_text("# Legacy free prose\n", encoding="utf-8")
    s41_ref = reference_data(s41_legacy, ACME_SUMM, generated="2026-12-14 21:00")
    cases += 2
    if "closed" in s41_ref["product"]:
        failures.append("Sprint 41 should not emit product.closed: %r" % s41_ref["product"])
    check("Sprint 41 ignores leftover legacy archive README cleanly", s41_ref, project=s41_legacy, forbid_warning=True)
    s41_dom_in = copy.deepcopy(s41_ref)
    s41_dom_in["product"]["closed"] = 5
    s41_dom, _ = run_node_dom(tpl, s41_dom_in)
    if s41_dom["closedText"] != "":
        failures.append("Sprint 41 template must not render .closed even with legacy closed field: %r" % s41_dom["closedText"])

    # 8f. R3: Role-prefixed & CJK/EN Gate refusals stay unsigned; signed PO approvals with 等待/timed-waiting stay signed.
    r3_unsigned = [
        "2026-12-13 — PO 驳回返工",
        "2026-12-13 — PO: 退回返工",
        "2026-12-13 — 退回返工",
        "2026-12-13 — 未通过",
        "2026-12-13 — 否决",
        "2026-12-13 — PO rejected",
        "2026-12-13 — Master returned for rework",
        "2026-12-13 — SM: rework needed",
        "2026-12-13 — PO驳回：缺测试",
    ]
    r3_signed = [
        "2026-12-13 — PO 放行（git push 等待收官）",
        "2026-12-13 — timed-waiting expired, Master advanced default",
        "2026-12-13 — 限时等待超时自动推进默认方案",
        "2026-12-13 — PO 批准（含 <= 6,144 B 与 ->）",
    ]
    cases += 1
    bad_r3 = [s for s in r3_unsigned if is_gate_signed(s)] + [s for s in r3_signed if not is_gate_signed(s)]
    if bad_r3:
        failures.append("R3 is_gate_signed misclassified: %r" % bad_r3)

    # 8g. R7: Paired-bold fields & Gates, ## 3 strict item_lvls (#### inside Refinement safe), optional Size, orphan field error,
    # numeric IDs with explicit delimiter, product.name colon check, Sprint full-width colon warning, and **None** waiting.
    r7_proj = build_fixture("acme", pathlib.Path(tmp) / "r7_ok")
    (r7_proj / "scrum/ProductBacklog.md").write_text(
        "# Product Backlog\n\n## 1.1 Product\n| Commitment | Bolt: fast widget |\n| --- | --- |\n"
        "## 1.2 Product Goal\n| Commitment | Ship clean |\n| --- | --- |\n"
        "## 3. Product Backlog Items\n\n"
        "### #1: Alpha item\n"
        "- **Status**: **next**\n"
        "- **Place**: Core\n"
        "- **Refinement**: notes\n"
        "#### Sub-note inside Refinement\n"
        "- bullet under sub-note\n\n"
        "### 2 — Beta item\n"
        "- **状态**：**在冲刺中**\n"
        "- **规模**：S\n",
        encoding="utf-8",
    )
    (r7_proj / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
        "# Sprint 01\n> Now: Build | Waiting for PO: **None**（施工中）\n\n"
        "### 1.1 Sprint Goal\n| Commitment | Fast delivery |\n| --- | --- |\n"
        "**Gate (Why → What)**: **2026-12-13 — PO approved**\n\n"
        "## 2. What\nSelected PBIs: 2\n\n"
        "## 3. How\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | Step one (2) | done |\n| | Step two | todo |\n",
        encoding="utf-8",
    )
    shutil.rmtree(r7_proj / "scrum/sprint-02-beta")
    shutil.rmtree(r7_proj / "scrum/ideo-checkout-flow")
    r7_ref = reference_data(r7_proj, {}, generated="2026-12-13 18:00")
    cases += 1
    r7_items = [(it["id"], it["status"], it["size"]) for it in r7_ref["items"]]
    if (r7_items != [("#1", "**next**", ""), ("2", "**在冲刺中**", "S")]
            or r7_ref["sprints"][0]["gates"][0]["text"] != "**2026-12-13 — PO approved**"
            or not r7_ref["sprints"][0]["gates"][0]["signed"]):
        failures.append("R7 paired-bold / strict item_lvls / optional Size / numeric ID failed: items=%r gates=%r" % (r7_items, r7_ref["sprints"][0]["gates"]))
    check("R7 paired-bold, strict H2->H3 item_lvls, optional Size, numeric IDs pass", r7_ref, project=r7_proj, forbid_warning=True)
    # Sprint 42 code-fence immunity: legacy 3.1 and #### PBI-99 inside fenced markdown block are ignored.
    cf_proj = build_fixture("acme", pathlib.Path(tmp) / "s42_fence")
    (cf_proj / "scrum/ProductBacklog.md").write_text(
        "# Product Backlog\n\n## 1.1 Product\n| Commitment | Bolt: fast widget |\n| --- | --- |\n"
        "## 1.2 Product Goal\n| Commitment | Ship clean |\n| --- | --- |\n"
        "## 2. Context\n```markdown\n### 3.1 Current items\n#### PBI-99: Example\n```\n"
        "## 3. Product Backlog Items\n"
        "### #1: Alpha item\n- **Status**: **next**\n- **Place**: Core\n"
        "- **Refinement**:\n```markdown\n### 3.1 Old\n#### PBI-99: Sample\n```\n"
        "#### Sub-note inside Refinement\n- bullet under sub-note\n\n"
        "### 2 — Beta item\n- **状态**：**在冲刺中**\n- **规模**：S\n",
        encoding="utf-8",
    )
    shutil.copytree(r7_proj / "scrum/sprint-01-alpha", cf_proj / "scrum/sprint-01-alpha", dirs_exist_ok=True)
    shutil.rmtree(cf_proj / "scrum/sprint-02-beta")
    shutil.rmtree(cf_proj / "scrum/ideo-checkout-flow")
    cf_ref = reference_data(cf_proj, {}, generated="2026-12-22 13:00")
    check("Sprint 42 fenced legacy 3.1 and #### PBI-99 ignored cleanly", cf_ref, project=cf_proj, forbid_warning=True)
    # R7: **None** waiting stays hidden in DOM; single-PBI mixed 1/2 slices NOT marked 100% done!
    r7_dom, _ = run_node_dom(tpl, r7_ref)
    cases += 1
    if r7_dom["waitBoxes"] or r7_dom["routeItems"][0]["done"] or r7_dom["routeItems"][0]["progress"] != "✓ 1 / 2":
        failures.append("R7/R8 **None** waiting or single-PBI mixed slice attribution failed: wait=%r route=%r" % (r7_dom["waitBoxes"], r7_dom["routeItems"]))

    # R7 negative: product.name containing colon delimiter rejected
    r7_bad_name = copy.deepcopy(r7_ref)
    r7_bad_name["product"]["name"] = "Bolt: fast widget"
    check("R7 product.name unsplit at colon rejected", r7_bad_name, project=r7_proj, want_ok=False, expect="was not split")

    # R7 negative: orphan field outside any item heading rejected; plain numeric space heading rejected
    r7_orphan = build_fixture("acme", pathlib.Path(tmp) / "r7_orphan")
    (r7_orphan / "scrum/ProductBacklog.md").write_text(
        "## 1.1 Product\n| Commitment | Bolt: x |\n| --- | --- |\n## 1.2 Product Goal\n| Commitment | G |\n| --- | --- |\n"
        "## 3. Product Backlog Items\n- **Status**: next\n",
        encoding="utf-8",
    )
    check("R7 orphan PBI field outside heading rejected", r7_ref, project=r7_orphan, want_ok=False, expect="orphan field")

    r7_bad_num = build_fixture("acme", pathlib.Path(tmp) / "r7_badnum")
    (r7_bad_num / "scrum/ProductBacklog.md").write_text(
        "## 1.1 Product\n| Commitment | Bolt: x |\n| --- | --- |\n## 1.2 Product Goal\n| Commitment | G |\n| --- | --- |\n"
        "## 3. Product Backlog Items\n### 2026 sprint notes\n- **Status**: next\n",
        encoding="utf-8",
    )
    check("R7 space-only numeric heading rejected as malformed", r7_ref, project=r7_bad_num, want_ok=False, expect="malformed item heading")

    # R7 Sprint header full-width colon warning + PBI-148 strict col-2 tick rejection
    r7_fw = build_fixture("acme", pathlib.Path(tmp) / "r7_fw")
    (r7_fw / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
        "# Sprint 01\n> Now：开发中 | Waiting for PO：选择方案\n\n"
        "### 1.1 Sprint Goal\n| 承诺 | 目标 |\n| --- | --- |\n"
        "## 2. What\n选中条目：PBI-1\n\n"
        "## 3. How\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | 正常切片 (PBI-1) | 计划 |\n",
        encoding="utf-8",
    )
    r7_fw_ref = reference_data(r7_fw, ACME_SUMM, generated="2026-12-13 18:00")
    check("R7 Sprint full-width header colon emits warning", r7_fw_ref, project=r7_fw, expect_warning="full-width colon")

    r8_col2_tick = build_fixture("acme", pathlib.Path(tmp) / "r8_col2_tick")
    (r8_col2_tick / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
        "# Sprint 01\n> Now: 开发中 | Waiting for PO: None\n\n"
        "### 1.1 Sprint Goal\n| 承诺 | 目标 |\n| --- | --- |\n"
        "## 2. What\n选中条目：PBI-1\n\n"
        "## 3. How\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | ✔ 近似勾号 (PBI-1) | 计划 |\n| | ✓无空格 (PBI-1) | 计划 |\n",
        encoding="utf-8",
    )
    check("PBI-148 near-miss/glued tick in Slice column rejected as format error", r7_fw_ref, project=r8_col2_tick,
          want_ok=False, expect="completion mark found in Slice title")

    # 8h. R8: .metro li.br.here emits combined class "br here" and default reference_data() stamps current UTC+8 time.
    br_data = copy.deepcopy(ref)
    br_data["product"]["map"] = [
        {"text": "下单", "here": ["sprint-01-alpha"]},
        {"text": "发货", "branch": True, "here": ["sprint-02-beta"]},
    ]
    br_dom, _ = run_node_dom(tpl, br_data)
    cases += 1
    if not any(m["cls"] == "br here" and "发货" in m["text"] for m in br_dom["metroStops"]):
        failures.append("R8 branch map stop with here missing combined 'br here' class: %r" % br_dom["metroStops"])
    live_gen = _live_ref(acme, ACME_SUMM)["generated"]
    cases += 1
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", live_gen):
        failures.append("R8 default reference_data() generated timestamp malformed: %r" % live_gen)

    # 8i. PBI-138: standalone scrum/ideo-*/ holding offloaded sibling subfolders (sketches/, prototype/) parses IdeoBacklog.md cleanly without noise.
    sub_ideo = build_fixture("acme", pathlib.Path(tmp) / "pbi138_sub_ideo")
    (sub_ideo / "scrum/ideo-summary-ext/sketches").mkdir(parents=True)
    (sub_ideo / "scrum/ideo-summary-ext/prototype").mkdir(parents=True)
    (sub_ideo / "scrum/ideo-summary-ext/IdeoBacklog.md").write_text(
        "# IDEO Backlog — Summary Only\n\n"
        "> Opened: 2026-12-22 | Question: 如何精简主日志并外置发散材料？ | For: ../ProductBacklog.md | Owner: SeaPawn | Now: Prototype 测试中 | Waiting for PO: None\n\n"
        "## 1. Empathize\n精简共情摘要（详稿见 `sketches/scan-cards.md`）。\n\n"
        "Gate (Empathize → Define): 2026-12-22 — PO 放行\n\n"
        "## 2. Define\n\n### 2.1 Point of View\n| User | Need | Insight |\n| --- | --- | --- |\n| PO | 一眼读清主日志 | 原始发散池淹没决策 |\n\n"
        "### 2.2 How Might We\n| # | How Might We |\n| --- | --- |\n| HMW-1 | 如何把候选方案全文外置同夹子目录？ |\n\n"
        "Gate (Define → Ideate): 2026-12-22 — PO 放行\n\n"
        "## 3. Ideate\n选定方向 A 进原型（候选全文见 `sketches/candidates.md`）。\n\n"
        "Gate (Ideate → Prototype): 2026-12-22 — PO 放行\n\n"
        "## 4. Prototype\n外置脚本见 `prototype/mock.py`。\n\n"
        "Gate (Prototype → Test): Pending\n\n"
        "## 5. Test\n\nGate (Test → Close): Pending\n",
        encoding="utf-8",
    )
    (sub_ideo / "scrum/ideo-summary-ext/sketches/scan-cards.md").write_text(
        "# Cross-Domain Reference Scan\n> Question: 子目录卡片不应覆盖主日志 Question | For: ../wrong\n",
        encoding="utf-8",
    )
    (sub_ideo / "scrum/ideo-summary-ext/sketches/candidates.md").write_text(
        "# Full Candidate Sketches\nGate (Prototype → Close): 2026-12-22 — 子目录伪造门禁不应被读取\n",
        encoding="utf-8",
    )
    (sub_ideo / "scrum/ideo-summary-ext/prototype/mock.py").write_text("print('disposable prototype')\n", encoding="utf-8")
    sub_ideo_ref = reference_data(sub_ideo, ACME_SUMM, generated="2026-12-22 16:45")
    sub_entry = ideo_data(sub_ideo_ref, "ideo-summary-ext")
    cases += 1
    if (
        not sub_entry
        or sub_entry["question"] != "如何精简主日志并外置发散材料？"
        or sub_entry["gates"][3]["signed"] is not False
        or any("sketches" in x["id"] or "prototype" in x["id"] for x in sub_ideo_ref["ideos"])
    ):
        failures.append("PBI-138 subfolder IDEO isolation failed: %r" % sub_entry)
    check("PBI-138 scrum/ideo-*/ with sketches/ and prototype/ subfolders passes cleanly", sub_ideo_ref, project=sub_ideo, forbid_warning=True)

    # 8j. Sprint 48 (PBI-145): IdeoBacklog.md with ### Proposal / ### 方案 passes (and logs without ### Proposal remain backward-compatible);
    # closing by deleting IdeoBacklog.md + merged local ideo-<suffix> branch while retaining unapplied scrum/ideo-<suffix>/prototype/*
    # emits 0 errors, 0 warnings, and 0 ghost ideos capsules (whereas leaving the unmerged/uncleaned branch alive resurrects the capsule).
    prop_proj = build_fixture("acme", pathlib.Path(tmp) / "pbi145_proposal_and_retained_proto")
    shutil.rmtree(prop_proj / "scrum/ideo-checkout-flow")
    (prop_proj / "scrum/ideo-active-prop/prototype").mkdir(parents=True)
    (prop_proj / "scrum/ideo-active-prop/IdeoBacklog.md").write_text(
        "# IDEO Backlog — Inline Proposal\n\n"
        "> Opened: 2026-12-24 | Question: 内联 ### Proposal 与保留未应用原型是否兼容？ | For: ../ProductBacklog.md | Owner: SeaPawn | Now: Ideate 收口 | Waiting for PO: None\n\n"
        "## 1. Empathize\n内联记录关键用户故事。\n\nGate (Empathize → Define): 2026-12-24 — PO 放行\n\n"
        "## 2. Define\n\n### 2.1 Point of View\n| User | Need | Insight |\n| --- | --- | --- |\n| PO | 内联读完探索脉络 | 跨多文件翻阅破坏心流 |\n\n"
        "### 2.2 How Might We\n| # | How Might We |\n| --- | --- |\n| HMW-1 | 如何在主日志内联呈现独立方案卡？ |\n\n"
        "Gate (Define → Ideate): 2026-12-24 — PO 放行\n\n"
        "## 3. Ideate\n跨领域先例与隔离发散碰撞品味底线。\n\n### Proposal\n- **Lane A (Rational choice)**: 纯骨架 `### Proposal`。\n- **Lane B (Most likely to delight)**: 原型留存免幽灵胶囊。\n\n"
        "Gate (Ideate → Prototype): 2026-12-24 — PO 选定合流方案\n\n"
        "## 4. Prototype\n原型位于 `prototype/card.html`。\n\nGate (Prototype → Test): Pending\n\n"
        "## 5. Test\n\nGate (Test → Close): Pending\n",
        encoding="utf-8",
    )
    (prop_proj / "scrum/ideo-active-prop/prototype/card.html").write_text("<!doctype html><title>Prototype</title>\n", encoding="utf-8")
    prop_ref = reference_data(prop_proj, ACME_SUMM, generated="2026-12-24 10:40")
    check("Sprint 48 IdeoBacklog.md with unnumbered ### Proposal passes cleanly", prop_ref, project=prop_proj, forbid_warning=True)

    p145_home = pathlib.Path(tmp) / "p145_home"
    p145_home.mkdir(parents=True, exist_ok=True)
    p145_env = _clean_git_env(p145_home)

    def git_p145(*a):
        subprocess.run(["git", "-C", str(prop_proj), *a], check=True, capture_output=True, env=p145_env)

    git_p145("init", "-q", "-b", "main")
    git_p145("config", "user.email", "t@t")
    git_p145("config", "user.name", "t")
    shutil.rmtree(prop_proj / "scrum/ideo-active-prop")
    git_p145("add", ".")
    git_p145("commit", "-qm", "base main")

    # Open standalone IDEO discovery on branch ideo-retained-proto with both IdeoBacklog.md and prototype/*
    git_p145("checkout", "-qb", "ideo-retained-proto", "main")
    (prop_proj / "scrum/ideo-retained-proto/prototype").mkdir(parents=True)
    (prop_proj / "scrum/ideo-retained-proto/IdeoBacklog.md").write_text(
        "# IDEO Backlog — Retained Prototype\n\n"
        "> Opened: 2026-12-24 | Question: 收口删日志留原型会否冒出幽灵胶囊？ | For: ../ProductBacklog.md | Now: Close | Waiting for PO: None\n\n"
        "## 3. Ideate\n\n### 方案\n保留 `prototype/experiment.html` 供后续冲刺参考。\n\nGate (Ideate → Close): 2026-12-24 — PO 拍板收口留存原型\n",
        encoding="utf-8",
    )
    (prop_proj / "scrum/ideo-retained-proto/prototype/experiment.html").write_text(
        "<!-- > Question: DECOY_PROTOTYPE_QUESTION | For: ../ProductBacklog.md -->\n<h1>Unapplied Prototype</h1>\n",
        encoding="utf-8",
    )
    (prop_proj / "scrum/ideo-retained-proto/prototype/README.md").write_text(
        "# Prototype Notes\n> Question: DECOY_MD_IN_PROTOTYPE\nGate (Prototype → Close): 2026-12-24 — decoy\n",
        encoding="utf-8",
    )
    git_p145("add", ".")
    git_p145("commit", "-qm", "ideo discovery with prototype")

    # Closeout on main: merge branch, delete closed IdeoBacklog.md while keeping scrum/ideo-retained-proto/prototype/*
    git_p145("checkout", "-q", "main")
    git_p145("merge", "--ff-only", "ideo-retained-proto")
    (prop_proj / "scrum/ideo-retained-proto/IdeoBacklog.md").unlink()
    git_p145("add", "-A", "scrum/ideo-retained-proto")
    git_p145("commit", "-qm", "close ideo-retained-proto keeping unapplied prototype")

    # Negative control: BEFORE deleting local branch ideo-retained-proto, branch scan resurrects the closed log
    pre_branch_del_ref = reference_data(prop_proj, ACME_SUMM, generated="2026-12-24 10:41")
    cases += 1
    if not any(x["id"] == "ideo-retained-proto" and x["source"].startswith("branch ideo-retained-proto @ ") for x in pre_branch_del_ref["ideos"]):
        failures.append("Sprint 48 negative control expected leftover local ideo branch to surface before git branch -d: %r" % pre_branch_del_ref["ideos"])

    # Delete merged local branch ideo-retained-proto with -d (proving merged-branch precondition) -> retained prototype/* on main produces 0 ghost ideos capsules, 0 errors, 0 warnings!
    git_p145("branch", "-d", "ideo-retained-proto")
    prev_git_dir = os.environ.get("GIT_DIR")
    os.environ["GIT_DIR"] = str(pathlib.Path(tmp) / "poisoned_caller_git_dir")
    try:
        post_close_ref = reference_data(prop_proj, ACME_SUMM, generated="2026-12-24 10:42")
    finally:
        if prev_git_dir is None:
            os.environ.pop("GIT_DIR", None)
        else:
            os.environ["GIT_DIR"] = prev_git_dir
    cases += 1
    if post_close_ref["ideos"] != [] or not (prop_proj / "scrum/ideo-retained-proto/prototype/experiment.html").is_file():
        failures.append("Sprint 48 retained prototype-only ideo-*/ emitted ghost ideos capsule or lost prototype: %r" % post_close_ref["ideos"])
    check("Sprint 48 closed IdeoBacklog.md + deleted branch + retained scrum/ideo-*/prototype/* passes with 0 warnings", post_close_ref, project=prop_proj, forbid_warning=True)

    # 8k. Sprint 49 (PBI-148): Hardened 3-column `| Done | Slice | Actionable Plan |` extraction & known-ID attribution matrix
    # (1) Empty skeleton, placeholder row, read-only `-`/`—` pending cells, outer-pipeless GFM, inline ```foo``` before Ch 3, even `\\|` backslash, and below-table backticked `| Slice | Actionable Plan |` bullets
    b_empty, e_empty, w_empty = how_slices("## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n", gate_how_signed=False)
    b_ph, e_ph, w_gate0 = how_slices(
        "## 3. How\n\n| Done | Slice | Actionable Plan |\n| --- | --- | --- |\n| | <Slice> | <Plan> |\n",
        gate_how_signed=True,
    )
    b_url_slice, e_url_slice, _ = how_slices(
        "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n"
        r"| | <https://example.org> | Verify `\\server\share` and `a \| b` redirect C:\foo\\|" "\n",
        gate_how_signed=True,
    )
    cases += 3
    if b_empty != [] or e_empty != [] or w_empty != []:
        failures.append("Sprint 49 empty 3-col skeleton failed: b=%r e=%r w=%r" % (b_empty, e_empty, w_empty))
    if b_ph != [] or e_ph != [] or len(w_gate0) != 1 or "0 extracted slices" not in w_gate0[0]:
        failures.append("Sprint 49 placeholder skip / signed-Gate 0-slice warning failed: b=%r e=%r w=%r" % (b_ph, e_ph, w_gate0))
    if e_url_slice != [] or b_url_slice != [("1", "<https://example.org>", False)]:
        failures.append("Sprint 49 R-04 <https://example.org> non-placeholder extraction failed: b=%r e=%r" % (b_url_slice, e_url_slice))
    unc_cells = split_gfm_table_row(r"| ✓ | Sync `\\server\share` and `a \| b` | Clean C:\foo\\|")
    cases += 1
    if unc_cells != ["✓", r"Sync `\\server\share` and `a | b`", r"Clean C:\foo" + "\\"]:
        failures.append("Sprint 49 R-04 inline-code backslash preservation failed: %r" % (unc_cells,))

    s49_pos = build_fixture("acme", pathlib.Path(tmp) / "s49_pos")
    shutil.rmtree(s49_pos / "scrum/sprint-02-beta")
    shutil.rmtree(s49_pos / "scrum/ideo-checkout-flow")
    (s49_pos / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
        "# Sprint 49\n> Started: 2026-12-24 | Branch: sprint-01-alpha | PO: SeaPawn | SM: Master | Dev: Dev\n"
        "> Now: Increment\n> Waiting for PO: None\n\n"
        "## 1. Why\n### 1.1 Sprint Goal\n| 承诺 | 三列表精准提取。 |\n| --- | --- |\n"
        "Gate (Why → What): 2026-12-24 — PO\n\n"
        "## 2. What\n```foo``` 行内三反引号绝不吞后续章节。\n\n选中条目：PBI-1, PBI-3\n\n"
        "Gate (What → How): 2026-12-24 — PO\n\n"
        "## 3. How\n\n"
        "```markdown\n| " "Slice | Actionable Plan |\n| --- | --- |\n| ✓ 围栏旧表 | 忽略 |\n```\n\n"
        "| 完成 | 切片 | 可执行计划 |\n"
        "| :---: | --- | --- |\n"
        r"| ✓ | (PBI-1) 修复 UTF-8 BOM 与 Tier-2 沙盒 (fb-048, RAW-02) | 支持 `a \| b` 转义竖线并清理 C:\foo\\|" "\n"
        "| — | (PBI-3) 补测 test_PBI-2_lock 与打印入口 | 只读破折号兼容未完 |\n"
        "| | (PBI-1, PBI-3) 联调收口 | 校验一致 |\n\n"
        "- **微决策**：表外圆点与散文提及旧 `" "| Slice | Actionable Plan |" "` 或 `a || b` 绝不误触发伪无外框表。\n"
        "迁移说明：正文提及 `" "| Slice | Actionable Plan |" "` 同样豁免。\n\n"
        "Gate (How → Increment): 2026-12-24 — Approved\n\n"
        "## 4. Increment\n\nGate (Increment → Test): Pending\n\n## 5. Test\n\nGate (Test → Close): Pending\n",
        encoding="utf-8",
    )
    s49_summ = {"map": [{"text": "下单", "here": ["sprint-01-alpha"]}, {"text": "发货"}]}
    s49_ref = reference_data(s49_pos, s49_summ, generated="2026-12-24 16:40")
    s49_blocks = card_data(s49_ref, "sprint-01-alpha")["blocks"]
    cases += 1
    if len(s49_blocks) != 3 or not s49_blocks[0]["done"] or s49_blocks[1]["done"] or s49_blocks[2]["done"]:
        failures.append("Sprint 49 positive extraction / UTF-8 / Tier-2 / test_PBI-2_lock / `\\\\|` failed: %r" % s49_blocks)
    check("Sprint 49 hardened 3-col extraction & known-ID attribution positive case passes", s49_ref, project=s49_pos, forbid_warning=True)

    # (2) Outer-pipeless GFM table (incl. `- | - | -` separator, `- | Second | Verify` pending row, and below-table indented `||` list continuations) & pure numeric PBI IDs `(10, 11)` vs `DECIMAL(10,2)` / prose `PBI-10, 50% rollout`
    b_pipeless, e_pipeless, _ = how_slices(
        "## 3. How\n\n"
        "Done | Slice | Actionable Plan\n"
        "- | - | -\n"
        "✓ | 无外框表切片一 | 正常提取\n"
        "- | 无外框表末行待办 | 绝不误判为圆点列表\n\n"
        "- **校验命令**：\n"
        "  npm test || exit 1\n"
        "  git log --oneline | head -n 5\n"
        "独立散文兜底：pytest -q || exit 1\n"
    )
    per_num, ae_num, _ = attribute_slices_to_pbis(
        [
            ("1", "(10) 列表骨架 Support DECIMAL(10,2) (含 5 项字段)", True, 5),
            ("2", "(10, 11) 联调", False, 6),
        ],
        ["10", "11", "2"],
        known_pbi_ids={"10", "11", "2", "99"},
    )
    per_prose_comma, ae_prose_comma, _ = attribute_slices_to_pbis(
        [
            ("1", "PBI-10, 50% rollout and (PBI-11, 2 files)", True, 8),
        ],
        ["PBI-10", "PBI-11"],
        known_pbi_ids={"PBI-10", "PBI-11"},
    )
    _, ae_auth_known, _ = attribute_slices_to_pbis(
        [("1", "(PBI-99) 伪造选中自证", True, 9)],
        ["PBI-1", "PBI-99"],
        known_pbi_ids={"PBI-1", "PBI-3"},
    )
    cases += 4
    if e_pipeless != [] or b_pipeless != [("1", "无外框表切片一", True), ("2", "无外框表末行待办", False)]:
        failures.append("Sprint 49 R-01 outer-pipeless `- | ...` & below-table `||` failed: b=%r e=%r" % (b_pipeless, e_pipeless))
    if ae_num != [] or per_num != {"10": {"t": 2, "d": 1}, "11": {"t": 1, "d": 0}, "2": {"t": 0, "d": 0}}:
        failures.append("Sprint 49 R-03 pure numeric PBI ID vs DECIMAL(10,2) failed: per=%r ae=%r" % (per_num, ae_num))
    if ae_prose_comma != [] or per_prose_comma != {"PBI-10": {"t": 1, "d": 1}, "PBI-11": {"t": 1, "d": 1}}:
        failures.append("Sprint 49 R-03 prose `PBI-10, 50% rollout` false-positive failed: per=%r ae=%r" % (per_prose_comma, ae_prose_comma))
    if len(ae_auth_known) < 2 or not any("do not exist in ProductBacklog.md ## 3" in e for e in ae_auth_known) or not any("line 9: slice #1" in e and "unknown PBI(s)" in e for e in ae_auth_known):
        failures.append("Sprint 49 R-02 authoritative known_pbi_ids / line NN: attribution error failed: %r" % (ae_auth_known,))

    # (3) Uncovered selected PBI on multi-PBI Sprint emits warning
    s49_uncov = build_fixture("acme", pathlib.Path(tmp) / "s49_uncov")
    shutil.rmtree(s49_uncov / "scrum/sprint-02-beta")
    shutil.rmtree(s49_uncov / "scrum/ideo-checkout-flow")
    (s49_uncov / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
        "# Sprint 49\n> Now: How | Waiting for PO: None\n\n"
        "### 1.1 Sprint Goal\n| 承诺 | 目标 |\n| --- | --- |\n"
        "## 2. What\n选中条目：PBI-1, PBI-3\n\n"
        "## 3. How\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | (PBI-1) 仅覆盖一 | 计划 |\n",
        encoding="utf-8",
    )
    s49_uncov_ref = reference_data(s49_uncov, s49_summ, generated="2026-12-24 16:40")
    check("Sprint 49 multi-PBI 0-slice uncovered PBI emits warning", s49_uncov_ref, project=s49_uncov, expect_warning="0 attributed slices")

    # (4) Full negative matrix through check_page: legacy 2-col, invalid col-1 tokens, col-2 post-tag tick, empty col-2, `< 3` trailing `\`, `> 3` unescaped `|`, mid-table split, missing separator, duplicate table, shorthand ranges, out-of-Sprint PBI, missing multi-PBI tag
    s49_neg_cases = [
        ("legacy_2col", "## 3. How\n\n| " "Slice | Actionable Plan |\n| --- | --- |\n| ✓ 旧两列 (PBI-1) | 计划 |\n", "legacy 2-column"),
        ("bad_done_checkbox_x", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| [x] | (PBI-1, PBI-3) 切片 | 计划 |\n", "invalid Done cell '[x]'"),
        ("bad_done_checkbox_blank", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| [ ] | (PBI-1, PBI-3) 切片 | 计划 |\n", "invalid Done cell '[ ]'"),
        ("bad_done_yes", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| Yes | (PBI-1, PBI-3) 切片 | 计划 |\n", "invalid Done cell 'Yes'"),
        ("bad_done_word", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| Done | (PBI-1, PBI-3) 切片 | 计划 |\n", "invalid Done cell 'Done'"),
        ("bad_done_emoji", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✅ | (PBI-1, PBI-3) 切片 | 计划 |\n", "invalid Done cell '✅'"),
        ("bad_done_heavy_check", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✔ | (PBI-1, PBI-3) 切片 | 计划 |\n", "invalid Done cell '✔'"),
        ("bad_done_triple_dash", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| --- | (PBI-1, PBI-3) 切片 | 计划 |\n", "invalid Done cell '---'"),
        ("bad_done_double_emdash", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| —— | (PBI-1, PBI-3) 切片 | 计划 |\n", "invalid Done cell '——'"),
        ("bad_done_endash", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| – | (PBI-1, PBI-3) 切片 | 计划 |\n", "invalid Done cell '–'"),
        ("bad_done_mixed_dash", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| -— | (PBI-1, PBI-3) 切片 | 计划 |\n", "invalid Done cell '-—'"),
        ("col2_post_tag_tick", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | (PBI-1, PBI-3) ✓ 标签后打勾 | 计划 |\n", "completion mark found in Slice title"),
        ("col2_multi_tag_tick", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | (PBI-1) (PBI-3) ✓ 多组标签后打勾 | Run checks |\n", "completion mark found in Slice title"),
        ("col2_empty_title", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | | 计划 |\n", "Slice title (column 2) must not be empty"),
        ("gt3_unescaped_pipe", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | (PBI-1, PBI-3) 筛选 | 用 `a || b` |\n", "escape literal '|'"),
        ("lt3_trailing_backslash", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n" + r"| ✓ | (PBI-1, PBI-3) 清理 C:\foo\| 删夹 |" + "\n", "trailing '\\'"),
        ("mid_table_blank_split", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | (PBI-1) 第一片 | 计划 |\n\n| | (PBI-3) 断表孤儿行 | 计划 |\n", "orphaned table rows"),
        ("missing_separator", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| ✓ | (PBI-1, PBI-3) 缺分隔行 | 计划 |\n", "malformed or missing separator row"),
        ("duplicate_how_table", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| --- | --- | --- |\n| ✓ | (PBI-1) 表一 | 计划 |\n\n| Done | Slice | Actionable Plan |\n| --- | --- | --- |\n| | (PBI-3) 表二 | 计划 |\n", "duplicate '| Done | Slice | Actionable Plan |' table"),
        ("shorthand_dots", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | (PBI-1..3) 区间简写 | 计划 |\n", "line 14: slice #1"),
        ("shorthand_full_id_range_dots", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | (PBI-1..PBI-3) 完整ID区间简写 | 计划 |\n", "uses PBI shorthand 'PBI-1..PBI-3'"),
        ("shorthand_full_id_range_endash", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | PBI-1–PBI-3 完整ID短横区间 | 计划 |\n", "uses PBI shorthand 'PBI-1–PBI-3'"),
        ("shorthand_full_id_range_emdash", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | PBI-1—PBI-3 完整ID长横区间 | 计划 |\n", "uses PBI shorthand 'PBI-1—PBI-3'"),
        ("shorthand_slash", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | (PBI-1/3) 斜杠简写 | 计划 |\n", "uses PBI shorthand"),
        ("shorthand_comma_digit", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | (PBI-1, 3) 省略前缀简写 | 计划 |\n", "uses PBI shorthand"),
        ("shorthand_endash", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | (PBI-1–3) 短横线简写 | 计划 |\n", "uses PBI shorthand"),
        ("out_of_sprint_pbi", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | (PBI-1, PBI-4) 引用未入选条目 | 计划 |\n", "line 14: slice #1"),
        ("unknown_pbi_99", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | (PBI-1, PBI-99) 引用未知条目 | 计划 |\n", "not in Sprint selected PBIs"),
        ("multi_pbi_missing_tag", "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | 多条目漏写归属标签 | 计划 |\n", "line 14: slice #1"),
    ]
    for neg_id, how_block, expect_msg in s49_neg_cases:
        neg_proj = build_fixture("acme", pathlib.Path(tmp) / ("s49_neg_" + neg_id))
        shutil.rmtree(neg_proj / "scrum/sprint-02-beta")
        shutil.rmtree(neg_proj / "scrum/ideo-checkout-flow")
        (neg_proj / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
            "# Sprint 49\n> Now: How | Waiting for PO: None\n\n"
            "### 1.1 Sprint Goal\n| 承诺 | 目标 |\n| --- | --- |\n"
            "## 2. What\n选中条目：PBI-1, PBI-3\n\n"
            + how_block,
            encoding="utf-8",
        )
        check("Sprint 49 negative guard " + neg_id, s49_ref, project=neg_proj, want_ok=False, expect=expect_msg)

    # 8m. Sprint 55 (PBI-155): Checkbox Gates, P1-3 cross-parser parity, zero-blank-line How table boundary, and DOM tooltip.
    import importlib.util as _ilu

    _sbs_path = REPO / "plugins/ideo-scrum/board/scrum-board-server.py"
    _sbs_spec = _ilu.spec_from_file_location("_sbs_parity_s55", _sbs_path)
    _sbs_mod = _ilu.module_from_spec(_sbs_spec)
    _sbs_spec.loader.exec_module(_sbs_mod)

    # (1) P1-3 direct is_gate_signed parity across legacy (None), checked (True), unchecked (False)
    s55_sign_matrix = [
        ("", None, False),
        ("", True, True),
        ("", False, False),
        ("Pen", None, False),
        ("Pen", True, False),
        ("Pen", False, False),
        ("Pend", None, False),
        ("Pend", True, False),
        ("P", None, False),
        ("P", True, False),
        ("2026-12-30 — Pen", None, False),
        ("2026-12-30 — Pen", True, False),
        ("PO", None, True),
        ("PO", True, True),
        ("PO", False, False),
        ("2026-12-30 — PO", None, True),
        ("2026-12-30 — PO", True, True),
        ("2026-12-30", None, True),
        ("2026-12-30", True, True),
        ("2026-12-30", False, False),
        ("驳回返工", True, False),
        ("PO: 退回返工", True, False),
        ("未通过", True, False),
        ("否决", True, False),
        ("Rejected by PO", True, False),
        ("rework needed", True, False),
        ("<Pending>", True, False),
        ("<Pending, or timestamp — decision>", True, False),
        ("2026-12-30 — 驳回", True, False),
        ("2026-12-30 — PO 放行（git push 等待收官）", True, True),
        ("Approved via timed-waiting", True, True),
        ("Approved by PO", False, False),
    ]
    cases += len(s55_sign_matrix)
    for val_s, chk_s, want_s in s55_sign_matrix:
        got_bc = is_gate_signed(val_s, checked=chk_s)
        got_sbs = _sbs_mod.is_gate_signed(val_s, checked=chk_s)
        if got_bc is not want_s or got_sbs is not want_s or got_bc is not got_sbs:
            failures.append(
                "Sprint 55 P1-3 is_gate_signed parity failed for (%r, %r): want=%r bc=%r sbs=%r"
                % (val_s, chk_s, want_s, got_bc, got_sbs)
            )

    # (2) P1-3 direct full-array parity for Sprint Gates (bare, [X], bold, bold-colon-inside, double sep, pipe note adjacent to How table)
    s55_sprint_doc_a = (
        "# Sprint 55 Parity A\n\n"
        "## 1. Why\n- [x] Gate (Why → What)\n\n"
        "## 2. What\n- [X] **Gate (What → How)**\n\n"
        "## 3. How\n\n"
        "| Done | Slice | Actionable Plan |\n"
        "| :---: | --- | --- |\n"
        "| ✓ | (PBI-1) Slice 1 | Build parser |\n"
        "- [x] **Gate (How → Increment):** scope: local | no push\n\n"
        "## 4. Increment\n- [x] Gate (Increment → Test): — 2026-12-30 — PO\n\n"
        "## 5. Test\n- [ ] Gate (Test → Close) — : 2026-12-30\n"
    )
    bc_sp_a = sprint_gates(s55_sprint_doc_a)
    sbs_sp_a = _sbs_mod.sprint_gates(s55_sprint_doc_a)
    bc_how_a, bc_he_a, _ = how_slices(s55_sprint_doc_a)
    sbs_how_raw, sbs_he_a, _ = _sbs_mod._how_slices_with_lines(s55_sprint_doc_a)
    sbs_how_a = [(b[0], b[1], b[2]) for b in sbs_how_raw]
    want_sp_a = [
        {"id": "why-what", "signed": True, "text": ""},
        {"id": "what-how", "signed": True, "text": ""},
        {"id": "how-increment", "signed": True, "text": "scope: local | no push"},
        {"id": "increment-test", "signed": True, "text": "2026-12-30 — PO"},
        {"id": "test-close", "signed": False, "text": "2026-12-30"},
    ]
    cases += 2
    if bc_sp_a != want_sp_a or sbs_sp_a != want_sp_a:
        failures.append("Sprint 55 P1-3 Sprint parity A failed: bc=%r sbs=%r" % (bc_sp_a, sbs_sp_a))
    if bc_he_a != [] or sbs_he_a != [] or bc_how_a != [("1", "(PBI-1) Slice 1", True)] or sbs_how_a != bc_how_a:
        failures.append(
            "Sprint 55 zero-blank-line pipe-note Gate swallowed How table: bc=(%r,%r) sbs=(%r,%r)"
            % (bc_how_a, bc_he_a, sbs_how_a, sbs_he_a)
        )

    # (3) P1-3 Sprint mixed legacy + checkbox last-match-wins, refusals, Pen, placeholder, Chinese 阶段门
    s55_sprint_doc_b = (
        "# Sprint 55 Parity B\n\n"
        "Gate (Why → What): 2026-12-30 — PO\n"
        "- [ ] Gate (Why → What)\n"
        "- [x] 阶段门（What → How）— 2026-12-30 — PO\n"
        "- [ ] 阶段门（What → How）— Approved by PO\n"
        "- [x] Gate (How → Increment) — 驳回返工\n"
        "- [x] Gate (Increment → Test) — Pen\n"
        "- [x] Gate (Test → Close) — <Pending>\n"
    )
    bc_sp_b = sprint_gates(s55_sprint_doc_b)
    sbs_sp_b = _sbs_mod.sprint_gates(s55_sprint_doc_b)
    want_sp_b = [
        {"id": "why-what", "signed": False, "text": ""},
        {"id": "what-how", "signed": False, "text": "Approved by PO"},
        {"id": "how-increment", "signed": False, "text": "驳回返工"},
        {"id": "increment-test", "signed": False, "text": "Pen"},
        {"id": "test-close", "signed": False, "text": "<Pending>"},
    ]
    s55_sprint_doc_c = (
        "Gate (Why → What): 2026-12-30 — 驳回返工\n"
        "- [x] Gate (Why → What)\n"
        "- [ ] Gate (What → How)\n"
        "Gate (What → How): 2026-12-30 — PO\n"
    )
    bc_sp_c = sprint_gates(s55_sprint_doc_c)
    sbs_sp_c = _sbs_mod.sprint_gates(s55_sprint_doc_c)
    cases += 2
    if bc_sp_b != want_sp_b or sbs_sp_b != want_sp_b:
        failures.append("Sprint 55 P1-3 Sprint parity B (last-match-wins/refusal/Pen) failed: bc=%r sbs=%r" % (bc_sp_b, sbs_sp_b))
    if bc_sp_c != sbs_sp_c or not (bc_sp_c[0]["signed"] and bc_sp_c[1]["signed"] and not bc_sp_c[2]["signed"]):
        failures.append("Sprint 55 P1-3 Sprint parity C (refusal->checked / legacy override) failed: bc=%r sbs=%r" % (bc_sp_c, sbs_sp_c))

    # (4) P1-3 IDEO full-array parity (bare, [X] + bold + double sep + pipe, checked placeholder fail-closed, checked refusal, unchecked positive, mixed last-match-wins)
    s55_ideo_doc = (
        "# IDEO 55 Parity\n\n"
        "## 1. Empathize\nGate (Empathize → Define): 2026-12-30 — Signed\n- [ ] Gate (Empathize → Define)\n"
        "## 2. Define\n- [X] **Gate (Define → Ideate)** — : note | extra\n"
        "## 3. Ideate\n- [x] Gate (Ideate → <Next mode or Close>)\n"
        "## 4. Prototype\n- [x] Gate (Prototype → Test) — 退回返工\n"
        "## 5. Test\n- [ ] Gate (Test → Close) — PO Approved\n"
    )
    bc_id = ideo_gates(s55_ideo_doc)
    sbs_id = _sbs_mod.ideo_gates(s55_ideo_doc)
    want_id = [
        {"mode": "Empathize", "signed": False, "next": "Define", "text": ""},
        {"mode": "Define", "signed": True, "next": "Ideate", "text": "note | extra"},
        {"mode": "Ideate", "signed": False, "next": "", "text": ""},
        {"mode": "Prototype", "signed": False, "next": "Test", "text": "退回返工"},
        {"mode": "Test", "signed": False, "next": "Close", "text": "PO Approved"},
    ]
    cases += 1
    if bc_id != want_id or sbs_id != want_id:
        failures.append("Sprint 55 P1-3 IDEO parity failed: bc=%r sbs=%r" % (bc_id, sbs_id))

    # (5) Node DOM tooltip & badge verification (zh & en) for empty-text checkbox Gates
    for lang_key, pb_stmt, want_signed_tip, want_pending_tip in (
        ("zh", "测试产品——极简复选框门禁验证。", "已放行", "待放行"),
        ("en", "DemoProduct — Minimal checkbox gate check.", "Signed", "Pending"),
    ):
        s55_proj = pathlib.Path(tmp) / ("s55_dom_" + lang_key)
        (s55_proj / "scrum/sprint-55-demo").mkdir(parents=True)
        (s55_proj / "scrum/ideo-demo").mkdir(parents=True)
        (s55_proj / "scrum/ProductBacklog.md").write_text(
            "# Product Backlog — Demo\n\n"
            "## 1. Product\n\n### 1.1 Product\n\n| Commitment | %s |\n| --- | --- |\n\n"
            "### 1.2 Product Goal\n\n| Commitment | Clear gates. |\n| --- | --- |\n\n"
            "## 3. Product Backlog Items\n\n"
            "### PBI-1: Gate simplify\n\n- **Status**: in-sprint\n- **Size**: S\n" % pb_stmt,
            encoding="utf-8",
        )
        (s55_proj / "scrum/sprint-55-demo/SprintBacklog.md").write_text(
            "# Sprint Backlog — Sprint 55 (demo)\n\n"
            "> Started: 2026-12-30 | Branch: sprint-55-demo\n> Now: Increment\n> Waiting for PO: None\n\n"
            "## 1. Why\n### 1.1 Sprint Goal\n| Commitment | Clear gates. |\n| --- | --- |\n\n"
            "- [x] Gate (Why → What)\n\n"
            "## 2. What\n### 2.2 Refinement\nSelected PBIs: PBI-1\n\n"
            "- [x] Gate (What → How)\n\n"
            "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n"
            "| ✓ | (PBI-1) Slice 1 | Checkbox gates |\n"
            "- [x] Gate (How → Increment) — scope: local | no push\n\n"
            "## 4. Increment\n\n- [ ] Gate (Increment → Test)\n\n"
            "## 5. Test\n\n- [ ] Gate (Test → Close)\n",
            encoding="utf-8",
        )
        (s55_proj / "scrum/ideo-demo/IdeoBacklog.md").write_text(
            "# IDEO Backlog — demo\n\n"
            "> Opened: 2026-12-30 | Question: Gate clarity? | For: ../ProductBacklog.md\n"
            "> Now: Define\n> Waiting for PO: None\n\n"
            "## 1. Empathize\nNotes.\n\n- [x] Gate (Empathize → Define)\n\n"
            "## 2. Define\nNotes.\n\n- [ ] Gate (Define → <Next mode or Close>)\n",
            encoding="utf-8",
        )
        s55_ref = reference_data(s55_proj, {}, generated="2026-12-30 08:15")
        check("Sprint 55 checkbox board (" + lang_key + ") passes validator", s55_ref, project=s55_proj, forbid_warning=True)
        s55_dom, _ = run_node_dom(tpl, s55_ref)
        cases += 2
        if len(s55_dom["gateStrips"]) != 2:
            failures.append("Sprint 55 DOM (%s) expected 2 gateStrips: %r" % (lang_key, s55_dom["gateStrips"]))
        else:
            sp_strip, id_strip = s55_dom["gateStrips"][0], s55_dom["gateStrips"][1]
            sp_expect = [
                (True, want_signed_tip),
                (True, want_signed_tip),
                (True, "scope: local | no push"),
                (False, want_pending_tip),
                (False, want_pending_tip),
            ]
            sp_got = [(x["ok"], x["title"]) for x in sp_strip]
            id_expect = [(True, want_signed_tip), (False, want_pending_tip)]
            id_got = [(x["ok"], x["title"]) for x in id_strip]
            if sp_got != sp_expect:
                failures.append("Sprint 55 DOM (%s) Sprint gate tooltip mismatch: got=%r want=%r" % (lang_key, sp_got, sp_expect))
            if id_got != id_expect:
                failures.append("Sprint 55 DOM (%s) IDEO gate tooltip mismatch: got=%r want=%r" % (lang_key, id_got, id_expect))

    # 8m. Sprint 56 (PBI-160 P0-1/P0-2/P0-3): unnumbered S1 template + legacy 5-chapter dual compatibility parity
    # (1) P0-1 + P1-1: HOW_SECTION_RE rejects "## How Might We" / "## How-to" / "## How to ..." / "## 3. What" / "## 3. How-to" and matches Chinese unnumbered/numbered headings
    s56_how_pos = [
        "## How", "## How   ", "## How (Slices)", "## How: Plan", "## How — Plan", "## How / 方案",
        "## How - Plan", "## How 方案", "## 3. How", "## 3. 方案", "## 4. How",
        "## 如何做", "## 如何做：切片", "## 方案", "## 方案（切片）", "## 4. 如何做", "## 4. 方案",
    ]
    s56_how_neg = [
        "## How Might We", "## How to use", "## How-to", "## How-to Guide", "## How-To", "## How -to",
        "## However", "## How2", "## 3. What", "## 3. Refinement", "## 3. HMW", "## 3. How Might We", "## 3. How-to",
    ]
    cases += 4
    for h in s56_how_pos:
        if not HOW_SECTION_RE.match(h) or not _sbs_mod.HOW_SECTION_RE.match(h):
            failures.append("Sprint 56 P0-1/P1-1 HOW_SECTION_RE missed valid heading %r" % (h,))
    for h in s56_how_neg:
        if HOW_SECTION_RE.match(h) or _sbs_mod.HOW_SECTION_RE.match(h):
            failures.append("Sprint 56 P0-1/P1-1 HOW_SECTION_RE false-matched %r" % (h,))

    # P1-1 Chinese unnumbered ## 如何做 / ## 增量 & decoy ## How-to before ## How
    s56_zh_how_doc = (
        "## 如何做\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n"
        "| ✓ | (PBI-1) 中文无序号切片 | 落地 |\n\n## 增量\n"
    )
    s56_howto_decoy_doc = (
        "## How-to setup\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n"
        "| ✓ | (PBI-1) Decoy How-to | Ignored |\n\n"
        "## How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n"
        "| ✓ | (PBI-1) Real How | Kept |\n\n## Increment\n"
    )
    for tag, doc_text, want_slice in (
        ("zh_unnumbered_how", s56_zh_how_doc, [("1", "(PBI-1) 中文无序号切片", True)]),
        ("howto_decoy", s56_howto_decoy_doc, [("1", "(PBI-1) Real How", True)]),
    ):
        bc_h, bc_e, _ = how_slices(doc_text)
        sbs_h_raw, sbs_e, _ = _sbs_mod._how_slices_with_lines(doc_text)
        sbs_h = [(b[0], b[1], b[2]) for b in sbs_h_raw]
        if bc_e or sbs_e or bc_h != want_slice or sbs_h != want_slice:
            failures.append("Sprint 56 P1-1 %s failed: bc=(%r,%r) sbs=(%r,%r)" % (tag, bc_h, bc_e, sbs_h, sbs_e))

    # P1-2: REFINEMENT_SECTION_RE matches ## 2. Refinement / ## 2. 精化 and prioritizes over ## 2. What
    for rh in ("## Refinement", "## 2. Refinement", "## 2.Refinement", "## 2 Refinement", "## 精化", "## 2. 精化", "## 2. 精化：说明"):
        if not REFINEMENT_SECTION_RE.match(rh) or not _sbs_mod.REFINEMENT_SECTION_RE.match(rh):
            failures.append("Sprint 56 P1-2 REFINEMENT_SECTION_RE missed %r" % (rh,))
    for p12_tag, p12_doc, want_pbi in (
        ("2_dot_ref_priority", "## 2. What\nSelected PBIs: PBI-8\n\n## 2. Refinement\nSelected PBIs: PBI-3\n", ["PBI-3"]),
        ("2_dot_zh_ref_priority", "## 2. What\nSelected PBIs: PBI-8\n\n## 2. 精化\n选中条目：PBI-4\n", ["PBI-4"]),
    ):
        bc_p12, bc_p12_w = sprint_selected_items(p12_doc, "sprint-56-p12")
        sbs_p12, sbs_p12_w = _sbs_mod.sprint_selected_items(p12_doc, "sprint-56-p12")
        if bc_p12 != want_pbi or sbs_p12 != want_pbi or bc_p12_w or sbs_p12_w:
            failures.append("Sprint 56 P1-2 %s failed: bc=(%r,%r) sbs=(%r,%r)" % (p12_tag, bc_p12, bc_p12_w, sbs_p12, sbs_p12_w))

    # (2) P0-1 + P0-2 + P0-3: S1 unnumbered doc with decoy "## How Might We", empty ## Refinement -> populated ## What fallback,
    #     mixed Why->What + Refinement->What staying 5 gates (refinement-what wins), and empty doc defaulting to refinement-what.
    s56_empty_ref_doc = (
        "# Sprint Backlog — Sprint 56 (s1)\n\n"
        "> Started: 2026-12-30 | Branch: sprint-56-s1\n> Now: How\n> Waiting for PO: None\n\n"
        "## Why\n### Sprint Goal\n| Commitment | Smooth front-end. |\n| --- | --- |\n\n"
        "## Refinement\n\nJust notes, no PBI list here yet.\n\n"
        "- [x] Gate (Refinement → What)\n\n"
        "## What\n\n### Map\n\nSelected PBIs: PBI-1, PBI-2\n\n"
        "## How Might We\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | (PBI-1) Decoy HMW | Must be ignored |\n\n"
        "- [x] Gate (What → How)\n\n"
        "## How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n"
        "| ✓ | (PBI-1) Real slice | Actual plan |\n"
        "| | (PBI-2) Second slice | Follow-up |\n\n"
        "- [x] Gate (How → Increment)\n\n"
        "## Increment\n\n- [ ] Gate (Increment → Test)\n\n"
        "## Test\n\n- [ ] Gate (Test → Close)\n"
    )
    bc_sel_fb, bc_sel_w = sprint_selected_items(s56_empty_ref_doc, "sprint-56-s1")
    sbs_sel_fb, sbs_sel_w = _sbs_mod.sprint_selected_items(s56_empty_ref_doc, "sprint-56-s1")
    bc_how_s56, bc_he_s56, _ = how_slices(s56_empty_ref_doc)
    sbs_how_s56_raw, sbs_he_s56, _ = _sbs_mod._how_slices_with_lines(s56_empty_ref_doc)
    sbs_how_s56 = [(b[0], b[1], b[2]) for b in sbs_how_s56_raw]
    bc_g_s56 = sprint_gates(s56_empty_ref_doc)
    sbs_g_s56 = _sbs_mod.sprint_gates(s56_empty_ref_doc)
    cases += 5
    if bc_sel_fb != ["PBI-1", "PBI-2"] or sbs_sel_fb != bc_sel_fb or bc_sel_w or sbs_sel_w:
        failures.append("Sprint 56 P0-2 empty ## Refinement -> ## What fallback failed: bc=(%r,%r) sbs=(%r,%r)" % (bc_sel_fb, bc_sel_w, sbs_sel_fb, sbs_sel_w))
    if bc_he_s56 or sbs_he_s56 or bc_how_s56 != [("1", "(PBI-1) Real slice", True), ("2", "(PBI-2) Second slice", False)] or sbs_how_s56 != bc_how_s56:
        failures.append("Sprint 56 P0-1 decoy ## How Might We leaked into How slices: bc=(%r,%r) sbs=(%r,%r)" % (bc_how_s56, bc_he_s56, sbs_how_s56, sbs_he_s56))
    want_g_s56 = [
        {"id": "refinement-what", "signed": True, "text": ""},
        {"id": "what-how", "signed": True, "text": ""},
        {"id": "how-increment", "signed": True, "text": ""},
        {"id": "increment-test", "signed": False, "text": ""},
        {"id": "test-close", "signed": False, "text": ""},
    ]
    if bc_g_s56 != want_g_s56 or sbs_g_s56 != want_g_s56:
        failures.append("Sprint 56 P0-3 S1 sprint_gates parity failed: bc=%r sbs=%r" % (bc_g_s56, sbs_g_s56))

    # P0-2 Chinese ## 精化 & NEW warning preservation; P0-3 mixed Why->What + Refinement->What & empty doc default
    s56_zh_ref_items, s56_zh_ref_warns = sprint_selected_items("## 精化\n\n选中条目：PBI-9、NEW\n\n## What\n", "sprint-56-zh")
    s56_zh_sbs_items, s56_zh_sbs_warns = _sbs_mod.sprint_selected_items("## 精化\n\n选中条目：PBI-9、NEW\n\n## What\n", "sprint-56-zh")
    if s56_zh_ref_items != ["PBI-9"] or s56_zh_sbs_items != ["PBI-9"] or len(s56_zh_ref_warns) != 1 or s56_zh_sbs_warns != s56_zh_ref_warns:
        failures.append("Sprint 56 P0-2 Chinese ## 精化 extraction failed: bc=(%r,%r) sbs=(%r,%r)" % (s56_zh_ref_items, s56_zh_ref_warns, s56_zh_sbs_items, s56_zh_sbs_warns))
    s56_mixed_g = "- [x] Gate (Why → What)\n- [ ] Gate (Refinement → What)\n- [x] Gate (What → How)\n"
    bc_mix, sbs_mix = sprint_gates(s56_mixed_g), _sbs_mod.sprint_gates(s56_mixed_g)
    bc_emp, sbs_emp = sprint_gates("# Empty Sprint\n"), _sbs_mod.sprint_gates("# Empty Sprint\n")
    if (len(bc_mix) != 5 or bc_mix != sbs_mix or bc_mix[0] != {"id": "refinement-what", "signed": False, "text": ""}
            or len(bc_emp) != 5 or bc_emp != sbs_emp or bc_emp[0]["id"] != "refinement-what"):
        failures.append("Sprint 56 P0-3 mixed/empty 5-gate contract failed: mix=(%r,%r) emp=(%r,%r)" % (bc_mix, sbs_mix, bc_emp, sbs_emp))

    # (3) P0-3 Node DOM pill label check (zh & en) for S1 refinement-what ("Ref→What") alongside legacy why-what ("Why→What")
    for lang_key, pb_stmt in (("zh", "无序号验证——精简冲刺前段。"), ("en", "UnnumberedCheck — Smooth front-end.")):
        s56_proj = pathlib.Path(tmp) / ("s56_dom_" + lang_key)
        (s56_proj / "scrum/sprint-56-new").mkdir(parents=True)
        (s56_proj / "scrum/ProductBacklog.md").write_text(
            "# Product Backlog — Demo\n\n## 1. Product\n### 1.1 Product\n| Commitment | %s |\n| --- | --- |\n\n"
            "### 1.2 Product Goal\n| Commitment | Smooth S1. |\n| --- | --- |\n\n"
            "## 3. Product Backlog Items\n### PBI-1: Unnumbered\n- **Status**: in-sprint\n- **Size**: S\n" % pb_stmt,
            encoding="utf-8",
        )
        (s56_proj / "scrum/sprint-56-new/SprintBacklog.md").write_text(
            "# Sprint Backlog — Sprint 56 (new)\n\n"
            "> Started: 2026-12-30 | Branch: sprint-56-new\n> Now: Increment\n> Waiting for PO: None\n\n"
            "## Why\n### Sprint Goal\n| Commitment | Smooth S1. |\n| --- | --- |\n\n"
            "## Refinement\nSelected PBIs: PBI-1\n\n- [x] Gate (Refinement → What)\n\n"
            "## What\n### Map\n### HMW\n\n- [x] Gate (What → How)\n\n"
            "## How\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | (PBI-1) S1 | Ship S1 |\n\n"
            "- [x] Gate (How → Increment)\n\n"
            "## Increment\n\n- [ ] Gate (Increment → Test)\n\n## Test\n\n- [ ] Gate (Test → Close)\n",
            encoding="utf-8",
        )
        s56_ref = reference_data(s56_proj, {}, generated="2026-12-30 20:15")
        check("Sprint 56 S1 unnumbered board (" + lang_key + ") passes validator", s56_ref, project=s56_proj, forbid_warning=True)
        s56_dom, _ = run_node_dom(tpl, s56_ref)
        cases += 1
        sp_labels = [x["label"] for x in s56_dom["gateStrips"][0]] if s56_dom["gateStrips"] else []
        if sp_labels != ["Ref→What", "What→How", "How→Inc", "Inc→Test", "Test→Close"]:
            failures.append("Sprint 56 DOM (%s) S1 gate labels mismatch: %r" % (lang_key, sp_labels))

    # 8n. Sprint 57 (PBI-164): unnumbered ProductBacklog.md & IdeoBacklog.md (EN & ZH, Architecture map, Chinese Ch3 stops, cropped/nested IDEO)
    s57_arch_pos = ["### Architecture", "## Architecture", "### Architecture: Flow", "### Architecture ###", "### 架构", "## 架构", "### 架构（全局）", "### 2.2 Architecture", "## 2.2 架构"]
    s57_arch_neg = ["### Architectural notes", "### Architecture Decision Record", "### 架构说明", "### 架构 原则讨论", "### PBI-5: Architecture", "#### Architecture"]
    s57_ch3_pos = ["## Product Backlog Items", "## Product Backlog Items (Active)", "## Backlog Items", "## 3. Product Backlog Items", "# 三、Product Backlog Items", "## 产品待办", "## 产品待办事项", "## 产品待办列表", "## 产品日志条目", "## 待办", "## 待办/事项", "## 待办事项：高优", "## 待办列表"]
    s57_ch3_neg = ["# 产品待办 — 甲乙", "## 待办状态说明", "## 待办 说明", "## Backlog Items Policy", "## Product Backlog Items Notes", "## Context"]
    cases += 4
    for h in s57_arch_pos:
        if not ARCHITECTURE_HEADING_RE.match(h) or not _sbs_mod.ARCHITECTURE_HEADING_RE.match(h):
            failures.append("Sprint 57 ARCHITECTURE_HEADING_RE missed %r" % (h,))
    for h in s57_arch_neg:
        if ARCHITECTURE_HEADING_RE.match(h) or _sbs_mod.ARCHITECTURE_HEADING_RE.match(h):
            failures.append("Sprint 57 ARCHITECTURE_HEADING_RE false-matched %r" % (h,))
    for h in s57_ch3_pos:
        if not CHAPTER3_HEADING_RE.match(h) or not _sbs_mod.CHAPTER3_HEADING_RE.match(h):
            failures.append("Sprint 57 CHAPTER3_HEADING_RE missed %r" % (h,))
    for h in s57_ch3_neg:
        if CHAPTER3_HEADING_RE.match(h) or _sbs_mod.CHAPTER3_HEADING_RE.match(h):
            failures.append("Sprint 57 CHAPTER3_HEADING_RE false-matched %r" % (h,))
    # Prose decoy headings before real Architecture / Product Backlog Items must not steal map or items
    s57_decoy_pb = (
        "# Product Backlog — DecoyGuard\n\n"
        "## Product\n\n### Product\n| Commitment | DecoyGuard — real headings win. |\n| --- | --- |\n\n"
        "### Product Goal\n| Commitment | Prose decoys never steal sections. |\n| --- | --- |\n\n"
        "## Context\n\n"
        "### Architecture Decision Record\n\n```mermaid\nflowchart TD\n    X[\"Decoy A\"] --> Y[\"Decoy B\"]\n```\n\n"
        "### Architecture\n\n```mermaid\nflowchart TD\n    A[\"① Alpha\"] --> B[\"② Beta\"]\n```\n\n"
        "## Backlog Items Policy\n\n### PBI-99: Policy Decoy\n- **Status**: next\n\n"
        "## Product Backlog Items (Active)\n\n### PBI-1: Real Item\n- **Status**: next\n- **Size**: S\n"
    )
    s57_decoy_proj = pathlib.Path(tmp) / "s57_prose_decoy"
    (s57_decoy_proj / "scrum").mkdir(parents=True)
    (s57_decoy_proj / "scrum/ProductBacklog.md").write_text(s57_decoy_pb, encoding="utf-8")
    s57_decoy_bc = read_project(s57_decoy_proj)
    s57_decoy_sbs_items, s57_decoy_sbs_errs = _sbs_mod.parse_product_items(s57_decoy_pb)
    s57_decoy_stops = [m["text"] for m in _sbs_mod.extract_backbone_map(s57_decoy_pb)]
    cases += 1
    if (
        s57_decoy_stops != ["Alpha", "Beta"]
        or s57_decoy_bc["product"]["map_labels"] != ["① Alpha", "② Beta"]
        or [x[0] for x in s57_decoy_bc["product"]["items"]] != ["PBI-1"]
        or [x[0] for x in s57_decoy_sbs_items] != ["PBI-1"]
        or s57_decoy_sbs_errs
    ):
        failures.append(
            "Sprint 57 prose decoy stole map/items: stops=%r bc_map=%r bc_items=%r sbs_items=%r errs=%r"
            % (s57_decoy_stops, s57_decoy_bc["product"]["map_labels"], [x[0] for x in s57_decoy_bc["product"]["items"]], [x[0] for x in s57_decoy_sbs_items], s57_decoy_sbs_errs)
        )

    for lang_key, pb_doc, id_doc, want_stops, want_name in (
        (
            "en",
            "# Product Backlog — UnifiedApp\n\n"
            "## Product\n\n### Product\n\n| Commitment | UnifiedApp — unnumbered templates everywhere. |\n| --- | --- |\n\n"
            "### Product Goal\n\n| Commitment | Three logs share one unnumbered style. |\n| --- | --- |\n\n"
            "### Definition of Done\n\n**Output Done**\n\n| Guardrail | Standard |\n| --- | --- |\n| Parity | Checks pass |\n\n"
            "## Context\n\n### Stakeholders\n\n| Who | What they want | When to summon |\n| --- | --- | --- |\n\n"
            "### Architecture\n\n```mermaid\nflowchart TD\n"
            '    A["① Draft"] --> B["② Check"] --> C["③ Ship"]\n```\n\n'
            "## Product Backlog Items\n\n"
            "### PBI-1: Unify templates\n\n- **Status**: in-sprint\n- **Size**: S\n- **Place**: ①\n",
            "# IDEO Backlog — unnum-en\n\n"
            "> Opened: 2026-12-30 | Question: Does unnumbered IDEO parse cleanly? | For: ../SprintBacklog.md | Owner: PO\n"
            "> Now: Ideate\n> Waiting for PO: None\n\n"
            "## Empathize\n\nNotes.\n\n- [x] Gate (Empathize → Define)\n\n"
            "## Define\n\n### Point of View\n\n| User | Need | Insight |\n| --- | --- | --- |\n\n"
            "### How Might We\n\n| # | How Might We |\n| --- | --- |\n\n"
            "- [x] Gate (Define → Ideate)\n\n"
            "## Ideate\n\n### Proposal\n\nDraft.\n\n- [ ] Gate (Ideate → <Next mode or Close>)\n",
            ["Draft", "Check", "Ship"],
            "UnifiedApp",
        ),
        (
            "zh",
            "# 产品日志 — 统一应用\n\n"
            "## 产品\n\n### 产品\n\n| 承诺 | 统一应用——三模板无序号同步。 |\n| --- | --- |\n\n"
            "### 产品目标\n\n| 承诺 | 新旧中英文日志开箱双兼容。 |\n| --- | --- |\n\n"
            "## 背景\n\n### 架构\n\n```mermaid\nflowchart TD\n"
            '    A["① 摸底"] --> B["② 校验"]\n```\n\n'
            "## 产品待办\n\n"
            "### PBI-1：统一模板\n\n- **状态**：在冲刺中\n- **规模**：S\n- **位置**：①\n",
            "# IDEO Backlog — unnum-zh\n\n"
            "> Opened: 2026-12-30 | Question: 中文无序号 IDEO 能否正常解析？ | For: ../SprintBacklog.md | Owner: PO\n"
            "> Now: 原型\n> Waiting for PO: None\n\n"
            "## 共情\n\n观察记录。\n\n- [x] 阶段门（Empathize → Prototype）\n\n"
            "## 原型\n\n低保真草图。\n\n- [ ] 阶段门（Prototype → <Next mode or Close>）\n",
            ["摸底", "校验"],
            "统一应用",
        ),
    ):
        s57_proj = pathlib.Path(tmp) / ("s57_unnum_" + lang_key)
        (s57_proj / "scrum/sprint-57-demo/ideo-nested").mkdir(parents=True)
        (s57_proj / "scrum/ProductBacklog.md").write_text(pb_doc, encoding="utf-8")
        (s57_proj / "scrum/sprint-57-demo/SprintBacklog.md").write_text(
            "# Sprint Backlog — Sprint 57 (demo)\n\n"
            "> Started: 2026-12-30 | Branch: sprint-57-demo\n> Now: Increment\n> Waiting for PO: None\n\n"
            "## Why\n### Sprint Goal\n| Commitment | Unify all three templates. |\n| --- | --- |\n\n"
            "## Refinement\nSelected PBIs: PBI-1\n\n- [x] Gate (Refinement → What)\n\n"
            "## What\n\n- [x] Gate (What → How)\n\n"
            "## How\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| ✓ | (PBI-1) Unify | Done |\n\n"
            "- [x] Gate (How → Increment)\n\n"
            "## Increment\n\n- [ ] Gate (Increment → Test)\n\n## Test\n\n- [ ] Gate (Test → Close)\n",
            encoding="utf-8",
        )
        (s57_proj / "scrum/sprint-57-demo/ideo-nested/IdeoBacklog.md").write_text(id_doc, encoding="utf-8")
        s57_ref = reference_data(s57_proj, {"map": [{"text": s} for s in want_stops]}, generated="2026-12-30 21:40")
        check("Sprint 57 unnumbered PB + Architecture map + nested IDEO (" + lang_key + ") passes validator", s57_ref, project=s57_proj, forbid_warning=True)
        s57_sbs_stops = [m["text"] for m in _sbs_mod.extract_backbone_map(pb_doc)]
        s57_dom, _ = run_node_dom(tpl, s57_ref)
        cases += 2
        if s57_ref["product"]["name"] != want_name or s57_sbs_stops != want_stops:
            failures.append("Sprint 57 (%s) product name/map mismatch: name=%r stops=%r" % (lang_key, s57_ref["product"]["name"], s57_sbs_stops))
        if len(s57_dom["gateStrips"]) != 2:
            failures.append("Sprint 57 DOM (%s) expected 2 gateStrips: %r" % (lang_key, s57_dom["gateStrips"]))


    ctx['cases'] += cases
