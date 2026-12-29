"""Core board_check selftest suite: fixtures, discovery, DOM sandbox, and Sprint 33 regressions."""
import copy
import json
import os
import pathlib
import re
import shutil
import stat
import subprocess
import sys

from board_check.constants import (
    HERE,
    IDEO_MODES,
    LEGACY_DOCS_DIR,
    LEGACY_SPRINT_ARCHIVE_DIR,
    PLACEHOLDER,
    PRODUCT_LOG,
    REPO,
    TEMPLATE,
)
from board_check.discovery import _clean_git_env, _is_link_or_junction, discover, find_product_log, read_log
from board_check.fixtures_helper import ACME_SUMM, build_fixture, make_page, run_node_dom
from board_check.how_table import how_slices
from board_check.parser import (
    commitments,
    ideo_gates,
    ideo_header,
    parse_product_items,
    resolve_ideo_target,
    sprint_gates,
    sprint_header,
    sprint_selected_items,
    table_after,
)
from board_check.validator import check_page, read_project


def run_core(ctx):
    reference_data = ctx['reference_data']
    tpl = ctx['tpl']
    tmp = ctx['tmp']
    failures = ctx['failures']
    check = ctx['check']
    card_data = ctx['card_data']
    ideo_data = ctx['ideo_data']
    cases = 0

    # Case 1 (also covers regression ①: Sprint-attached IDEO with 0 warnings)
    acme = build_fixture("acme", pathlib.Path(tmp) / "acme")
    ref = reference_data(acme, ACME_SUMM)
    check("acme reference passes (with Sprint-attached IDEO)", ref, project=acme, forbid_warning=True)
    cases += 1
    if len(ref["ideos"]) != 1 or ref["ideos"][0]["target"] != "sprint-01-alpha":
        failures.append("acme Sprint-attached IDEO target mismatch: %r" % ref["ideos"])

    # Regression ⑤: Zero-IDEO blank project + 0 IDEO DOM elements
    blank = build_fixture("blank", pathlib.Path(tmp) / "blank")
    blank_ref = reference_data(blank, {})
    check("blank project passes (zero IDEO)", blank_ref, project=blank, forbid_warning=True)
    cases += 1
    b_dom, _ = run_node_dom(tpl, blank_ref)
    if b_dom["prodIdeosCount"] or b_dom["sprintIdeosCount"] or b_dom["ideoPills"] or b_dom["ideoRows"]:
        failures.append("zero-IDEO blank rendered unexpected IDEO DOM elements: %r" % b_dom)

    # Updated legacy/archive discovery test: design-* silently ignored, active ideo-* discovered, legacy archive folders excluded.
    legacy = build_fixture("acme", pathlib.Path(tmp) / "legacy")
    (legacy / "scrum/design-old").mkdir(parents=True)
    (legacy / "scrum/design-old/DesignBacklog.md").write_text(
        "# Design Backlog — old\n\n### 1.2 Design goal\n\n| 承诺 | 旧设计目标 |\n| --- | --- |\n", encoding="utf-8")
    (legacy / "scrum/ideo-notes").mkdir(parents=True)
    (legacy / "scrum/ideo-notes/IdeoBacklog.md").write_text(
        "# IDEO Backlog — notes\n\n> Question: 店员如何一眼区分加急单？\n> For: ../sprint-01-alpha/SprintBacklog.md\n> Now: Empathize\n",
        encoding="utf-8")
    (legacy / LEGACY_SPRINT_ARCHIVE_DIR).mkdir(parents=True, exist_ok=True)
    (legacy / LEGACY_SPRINT_ARCHIVE_DIR / "sprint-98-archived.md").write_text("# Archived Sprint 98\n", encoding="utf-8")
    (legacy / LEGACY_SPRINT_ARCHIVE_DIR / "sprint-98-dir").mkdir(parents=True, exist_ok=True)
    shutil.copy(legacy / "scrum/sprint-01-alpha/SprintBacklog.md", legacy / LEGACY_SPRINT_ARCHIVE_DIR / "sprint-98-dir/SprintBacklog.md")
    legacy_docs = legacy / "scrum" / LEGACY_DOCS_DIR
    (legacy_docs / "ideo").mkdir(parents=True)
    (legacy_docs / "ideo/ideo-archived.md").write_text("# Archived IDEO\n", encoding="utf-8")
    (legacy_docs / "ideo-99-old").mkdir(parents=True)
    (legacy_docs / "ideo-99-old/IdeoBacklog.md").write_text(
        "# Archived IDEO folder\n\n> Question: old\n> For: ../ProductBacklog.md\n> Now: Closed\n", encoding="utf-8")
    archived = legacy_docs / "sprint-99-old"
    archived.mkdir(parents=True)
    shutil.copy(legacy / "scrum/sprint-01-alpha/SprintBacklog.md", archived / "SprintBacklog.md")
    l_disc = discover(legacy)
    lref = reference_data(legacy, ACME_SUMM)
    cases += 2
    if any(k == "design" or "design" in ident for k, ident in l_disc):
        failures.append("legacy design-* was not ignored: %r" % list(l_disc))
    if ("ideo", "ideo-notes") not in l_disc or any("98" in ident or "99" in ident or "archived" in ident for _, ident in l_disc):
        failures.append("IDEO / legacy archive discovery mismatch: %r" % list(l_disc))
    check("legacy design-* and legacy archive folders silently ignored while active ideo-* passes", lref, project=legacy, forbid_warning=True)

    # Sprint 36 (PBI-126): §2.1 pure Map (zero HMW table) + §2.2 Forecast PBI table OR free-form Selected PBIs: line.
    s36_proj = build_fixture("acme", pathlib.Path(tmp) / "pbi126what")
    (s36_proj / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
        "# Sprint Backlog — Sprint 01 (alpha)\n\n"
        "> Started: 2026-12-12 | Branch: sprint-01-alpha | PO: SeaPawn | SM: Master | Dev: Dev\n"
        "> Now: Increment\n"
        "> Waiting for PO: None\n\n"
        "## 1. Why\n\n### 1.1 Sprint Goal\n\n| 承诺 | 订单一眼看清：列表上直接看到每笔订单的状态。 |\n| --- | --- |\n\n"
        "Gate (Why → What): 2026-12-12 — PO\n\n"
        "## 2. What\n\n### 2.1 Map\n\n```mermaid\nflowchart TD\n    A[\"Actor\"] --> B[\"Outcome (PBI-1)\"]\n```\n\n"
        "### 2.2 Refinement\n\n#### Forecast\n\n"
        "| PBI | Theme | Size | Acceptance Criteria |\n"
        "| --- | --- | --- | --- |\n"
        "| `PBI-1` | 列表展示 | S | AC-1 |\n"
        "| `PBI-3` | 导出报表 | M | AC-3 |\n\n"
        "Gate (What → How): 2026-12-12 — PO\n\n"
        "## 3. How\n\n轻量方案，无固定 4 列表。\n\nGate (How → Increment): 2026-12-12 — PO (local commit)\n\n"
        "## 4. Increment\n\nGate (Increment → Test): Pending\n\n## 5. Test\n\nGate (Test → Close): Pending\n",
        encoding="utf-8",
    )
    (s36_proj / "scrum/sprint-02-beta/SprintBacklog.md").write_text(
        "# Sprint Backlog — Sprint 02 (beta)\n\n"
        "> Started: 2026-12-12 | Branch: sprint-02-beta | PO: SeaPawn | SM: Master | Dev: Dev\n"
        "> Now: What\n"
        "> Waiting for PO: None\n\n"
        "## 1. Why\n\n### 1.1 Sprint Goal\n\n| 承诺 | 发货单自动同步。 |\n| --- | --- |\n\n"
        "## 2. What\n\n### 2.1 Map\n\n无图。\n\n### 2.2 Refinement\n\n"
        "- **选中条目**：`PBI-2`（Size M）、`PBI-4` 与 —；NEW\n"
        "- 范围红线：不改数据库。\n\n"
        "## 3. How\n\n## 4. Increment\n\n## 5. Test\n",
        encoding="utf-8",
    )
    s36_ref = reference_data(s36_proj, ACME_SUMM)
    cases += 2
    if card_data(s36_ref, "sprint-01-alpha")["items"] != ["PBI-1", "PBI-3"] or card_data(s36_ref, "sprint-01-alpha")["blocks"] != []:
        failures.append("PBI-126 §2.2 Forecast table extraction failed: %r" % card_data(s36_ref, "sprint-01-alpha"))
    if card_data(s36_ref, "sprint-02-beta")["items"] != ["PBI-2", "PBI-4"]:
        failures.append("PBI-126 §2.2 free-form 选中条目 line extraction failed: %r" % card_data(s36_ref, "sprint-02-beta"))
    check("PBI-126 §2.2 Forecast table and free-form Selected PBIs line pass (with NEW warning)",
          s36_ref, project=s36_proj, want_ok=True, expect_warning="unregistered placeholder")

    # B2 regressions on sprint_selected_items:
    # 1) no outer `## 2.` heading + `### 2.1` / `### 2.2` + `#### Forecast` subheading before PBI table;
    # 2) bold colon-inside `- **Selected PBIs:**` / `**选中条目：**` without emitting fake `**` token;
    # 3) prose `- **Forecast**: Sprint 38 builds PBI-109...` must not split English words into fake PBI tokens.
    b2_h4_items, b2_h4_warns = sprint_selected_items(
        "### 2.1 Map\n\nNo map.\n\n### 2.2 Refinement\n\n#### Forecast\n\n"
        "| PBI | Title |\n| --- | --- |\n| `PBI-1` | One |\n| `PBI-3` | Three |\n\n### 3. How\n",
        "sprint-b2-h4",
    )
    b2_bold_items, b2_bold_warns = sprint_selected_items(
        "## 2. What\n\n### 2.2 Refinement\n\n"
        "- **Forecast**: Sprint 38 builds PBI-109 and PBI-111 for cutover.\n"
        "- **Selected PBIs:** `PBI-1`, **PBI-2**\n"
        "**选中条目：** `PBI-2`、`PBI-4`、**—**\n\n## 3. How\n",
        "sprint-b2-bold",
    )
    b2_prose_only_items, _ = sprint_selected_items(
        "## 2. What\n\n### 2.2 Refinement\n\n"
        "- **Forecast**: Sprint 38 builds PBI-109 and PBI-111 for cutover.\n\n## 3. How\n",
        "sprint-b2-prose",
    )
    cases += 3
    if b2_h4_items != ["PBI-1", "PBI-3"] or b2_h4_warns:
        failures.append("B2 #### Forecast subheading without outer ## 2. failed: %r / %r" % (b2_h4_items, b2_h4_warns))
    if b2_bold_items != ["PBI-1", "PBI-2", "PBI-4"] or b2_bold_warns:
        failures.append("B2 bold colon-inside Selected PBIs / Forecast prose coexistence failed: %r / %r" % (b2_bold_items, b2_bold_warns))
    if b2_prose_only_items != []:
        failures.append("B2 Forecast prose without explicit Selected PBIs leaked fake tokens: %r" % (b2_prose_only_items,))

    # Regression ② & ③ & table_after code-fence guard:
    # Product-attached (with trailing `| Branch: ...` and backticked For), inline backtick pipe in Question,
    # orphan For -> closed Sprint, missing For (with body-only `> For:`), and fenced pipe inside 2.1 Map.
    hdr_proj = build_fixture("acme", pathlib.Path(tmp) / "hdrcase")
    # Add pipe inside 2.1 mermaid fence in sprint-01-alpha to test table_after fence skipping
    hs1 = hdr_proj / "scrum/sprint-01-alpha/SprintBacklog.md"
    hs1.write_text(
        hs1.read_text(encoding="utf-8").replace(
            "flowchart TD\n",
            "flowchart TD\n    %% | fake | fenced | row |\n",
            1,
        ),
        encoding="utf-8",
    )
    (hdr_proj / "scrum/ideo-prod").mkdir(parents=True)
    (hdr_proj / "scrum/ideo-prod/IdeoBacklog.md").write_text(
        "# IDEO — Prod\n\n"
        "> Opened: 2026-11-15 | For: `../ProductBacklog.md` | Branch: ideo-prod | Product Owner: SeaPawn\n"
        "> Question: 比较 `a | For: ../sprint-02-beta/SprintBacklog.md` 语法是否干扰头部解析？\n"
        "> Now: Define：结论已收束，待归档\n\n"
        "## 1. Empathize\n\n> For: ../sprint-02-beta/SprintBacklog.md\n> Question: 正文引用不应覆盖头部\n",
        encoding="utf-8",
    )
    (hdr_proj / "scrum/ideo-orphan").mkdir(parents=True)
    (hdr_proj / "scrum/ideo-orphan/IdeoBacklog.md").write_text(
        "# IDEO — Orphan\n\n"
        "> Question: 指向已关闭冲刺的遗留探索如何显示？ | For: ../sprint-99-closed/SprintBacklog.md\n"
        "> Now: Test：已完成验证\n",
        encoding="utf-8",
    )
    (hdr_proj / "scrum/ideo-bodyonly").mkdir(parents=True)
    (hdr_proj / "scrum/ideo-bodyonly/IdeoBacklog.md").write_text(
        "# IDEO — Missing header For\n\n"
        "> Question: 头部未填 For 时如何回退？\n"
        "> Now: Empathize：访谈中\n\n"
        "## 1. Empathize\n\n> For: ../ProductBacklog.md\n",
        encoding="utf-8",
    )
    hdr_ref = reference_data(hdr_proj, ACME_SUMM)
    cases += 4
    if card_data(hdr_ref, "sprint-01-alpha")["items"] != ["PBI-1"]:
        failures.append("table_after code-fence guard failed: %r" % card_data(hdr_ref, "sprint-01-alpha")["items"])
    iprod = ideo_data(hdr_ref, "ideo-prod")
    if (iprod["target"] != "product"
            or iprod["for"] != "`../ProductBacklog.md`"
            or iprod["question"] != "比较 `a | For: ../sprint-02-beta/SprintBacklog.md` 语法是否干扰头部解析？"):
        failures.append("Product-attached / inline-backtick IDEO header parse failed: %r" % iprod)
    iorphan = ideo_data(hdr_ref, "ideo-orphan")
    if iorphan["target"] != "unattached":
        failures.append("orphan IDEO expected unattached, got %r" % iorphan)
    ibody = ideo_data(hdr_ref, "ideo-bodyonly")
    if ibody["for"] != "" or ibody["target"] != "unattached":
        failures.append("body-only For leaked into IDEO header: %r" % ibody)
    check("orphan For emits warning while page passes", hdr_ref, project=hdr_proj, expect_warning="not an open Sprint")

    # M1 regressions: ① unquoted Chinese `| 方案二：...` / `| 备选 B：...` in Question/Now is NOT truncated;
    # ② misused full-width `Question：` / `| For：` emits explicit full-width colon warning.
    m1_ok_proj = build_fixture("acme", pathlib.Path(tmp) / "m1cnpipe")
    (m1_ok_proj / "scrum/ideo-cn-pipe").mkdir(parents=True)
    (m1_ok_proj / "scrum/ideo-cn-pipe/IdeoBacklog.md").write_text(
        "# IDEO — CN Pipe\n\n"
        "> Opened: 2026-11-16 | For: ../ProductBacklog.md | Product Owner: SeaPawn\n"
        "> Question: 结账入口选哪种：方案一：顶栏常驻 | 方案二：底栏浮动 | 备选 B：侧边抽屉？\n"
        "> Now: Prototype：对比草图 | 备选 B：店员反馈更顺手\n",
        encoding="utf-8",
    )
    m1_ok_ref = reference_data(m1_ok_proj, ACME_SUMM)
    icn = ideo_data(m1_ok_ref, "ideo-cn-pipe")
    cases += 1
    if (icn["question"] != "结账入口选哪种：方案一：顶栏常驻 | 方案二：底栏浮动 | 备选 B：侧边抽屉？"
            or icn["now"] != "Prototype：对比草图 | 备选 B：店员反馈更顺手"
            or icn["target"] != "product"):
        failures.append("M1 unquoted Chinese pipe/colon truncated Question or Now: %r" % icn)
    check("M1 unquoted Chinese pipe/colon passes with 0 warnings", m1_ok_ref, project=m1_ok_proj, forbid_warning=True)

    m1_fw_proj = build_fixture("acme", pathlib.Path(tmp) / "m1fwcolon")
    (m1_fw_proj / "scrum/ideo-fw-q").mkdir(parents=True)
    (m1_fw_proj / "scrum/ideo-fw-q/IdeoBacklog.md").write_text(
        "# IDEO — FW Question\n\n"
        "> Question：误用全角冒号的问题\n"
        "> For: ../ProductBacklog.md\n"
        "> Now: Empathize\n",
        encoding="utf-8",
    )
    (m1_fw_proj / "scrum/ideo-fw-for").mkdir(parents=True)
    (m1_fw_proj / "scrum/ideo-fw-for/IdeoBacklog.md").write_text(
        "# IDEO — FW For\n\n"
        "> Question: 正常半角问题 | For：../ProductBacklog.md\n"
        "> Now: Define\n",
        encoding="utf-8",
    )
    m1_fw_ref = reference_data(m1_fw_proj, ACME_SUMM)
    ifwq = ideo_data(m1_fw_ref, "ideo-fw-q")
    ifwf = ideo_data(m1_fw_ref, "ideo-fw-for")
    cases += 2
    if ifwq["question"] != "" or ifwq["target"] != "product":
        failures.append("M1 full-width Question： parsed unexpectedly: %r" % ifwq)
    if ifwf["question"] != "正常半角问题" or ifwf["for"] != "" or ifwf["target"] != "unattached":
        failures.append("M1 pipe full-width For： parsed unexpectedly: %r" % ifwf)
    check("M1 full-width Question： emits explicit warning", m1_fw_ref, project=m1_fw_proj,
          expect_warning="ideo ideo-fw-q: header uses full-width colon 'Question：'; use ASCII 'Question:'")
    check("M1 full-width For： emits explicit warning", m1_fw_ref, project=m1_fw_proj,
          expect_warning="ideo ideo-fw-for: header uses full-width colon 'For：'; use ASCII 'For:'")

    # Regression ④: Multi-branch IDEO newest-commit dedup, equal-timestamp lexicographical tie-break, and working-copy override.
    ibr_proj = build_fixture("acme", pathlib.Path(tmp) / "ideobranch")
    shutil.rmtree(ibr_proj / "scrum/ideo-checkout-flow")

    def git_ibr(*a, env=None):
        subprocess.run(["git", "-C", str(ibr_proj), *a], check=True, capture_output=True, env=env)

    git_ibr("init", "-q", "-b", "main")
    git_ibr("config", "user.email", "t@t")
    git_ibr("config", "user.name", "t")
    git_ibr("add", ".")
    git_ibr("commit", "-qm", "base")
    for bname, stamp, qtext in [
        ("ideo-b-old", "2026-11-15T10:00:00Z", "旧分支问题"),
        ("ideo-c-newer", "2026-11-15T12:00:00Z", "较新分支问题"),
        ("ideo-a-tie", "2026-11-15T12:00:00Z", "同时间戳字典序优先问题"),
    ]:
        git_ibr("checkout", "-qb", bname, "main")
        idir = ibr_proj / "scrum/ideo-shared"
        idir.mkdir(parents=True, exist_ok=True)
        (idir / "IdeoBacklog.md").write_text(
            "# IDEO\n\n> Question: %s\n> For: ../ProductBacklog.md\n> Now: Ideate\n" % qtext,
            encoding="utf-8",
        )
        git_ibr("add", ".")
        env = {**os.environ, "GIT_AUTHOR_DATE": stamp, "GIT_COMMITTER_DATE": stamp}
        git_ibr("commit", "-qm", bname, env=env)
    git_ibr("checkout", "-q", "main")
    ibr_ref = reference_data(ibr_proj, ACME_SUMM)
    cases += 2
    ishared = ideo_data(ibr_ref, "ideo-shared")
    if not ishared["source"].startswith("branch ideo-a-tie @ ") or ishared["question"] != "同时间戳字典序优先问题":
        failures.append("multi-branch IDEO dedup/tie-break failed: %r" % ishared)
    check("multi-branch IDEO reference passes", ibr_ref, project=ibr_proj, forbid_warning=True)
    # Working-copy override over branches
    (ibr_proj / "scrum/ideo-shared").mkdir(parents=True, exist_ok=True)
    (ibr_proj / "scrum/ideo-shared/IdeoBacklog.md").write_text(
        "# IDEO\n\n> Question: 工作区覆盖问题\n> For: ../ProductBacklog.md\n> Now: Prototype\n",
        encoding="utf-8",
    )
    ibr_wc_ref = reference_data(ibr_proj, ACME_SUMM)
    ishared_wc = ideo_data(ibr_wc_ref, "ideo-shared")
    if ishared_wc["source"] != "working copy" or ishared_wc["question"] != "工作区覆盖问题":
        failures.append("working-copy override for IDEO failed: %r" % ishared_wc)
    check("working-copy IDEO overrides branch copy", ibr_wc_ref, project=ibr_proj, forbid_warning=True)

    # PBI-106 / PBI-131: Chapter 3 with a solution comparison table BEFORE the 2-column Slice table, and Chapter 3 without a Slice table.
    how_proj = build_fixture("acme", pathlib.Path(tmp) / "howcase")
    s1_path = how_proj / "scrum/sprint-01-alpha/SprintBacklog.md"
    s1_text = s1_path.read_text(encoding="utf-8")
    comparison_tbl = (
        "## 3. How\n\n"
        "**方案对比**\n\n"
        "| 方案 | 优点 | 缺点 |\n"
        "| --- | --- | --- |\n"
        "| A 方案 | 简单 | 扩展弱 |\n"
        "| B 方案 | 灵活 | 略重 |\n\n"
    )
    s1_path.write_text(s1_text.replace("## 3. How\n", comparison_tbl, 1), encoding="utf-8")
    s2_path = how_proj / "scrum/sprint-02-beta/SprintBacklog.md"
    s2_path.write_text(re.sub(
        r"## 3\. How[\s\S]*?(?=## 4\.)",
        "## 3. How\n\n方案对比仅用正文写清，不设切片表。\n\n| Option | Pros | Cons |\n| --- | --- | --- |\n| X | fast | rough |\n\nGate (How → Increment): 2026-11-24 — Approved\n\n",
        s2_path.read_text(encoding="utf-8"),
    ), encoding="utf-8")
    href = reference_data(how_proj, ACME_SUMM)
    cases += 1
    s1_blocks = card_data(href, "sprint-01-alpha")["blocks"]
    s2_blocks = card_data(href, "sprint-02-beta")["blocks"]
    if len(s1_blocks) != 3 or s1_blocks[0]["n"] != "1" or not s1_blocks[0]["done"] or s1_blocks[1]["done"]:
        failures.append("PBI-106/131 2-col Slice table after comparison table failed: %r" % s1_blocks)
    if s2_blocks != []:
        failures.append("PBI-106/131 chapter 3 without Slice table expected [], got %r" % s2_blocks)
    check("PBI-106/131 solution tables in How pass", href, project=how_proj)

    # PBI-131 / PBI-148: 3-column `| Done | Slice | Actionable Plan |` table with 0 done slices degrades gracefully (checkmarks in Actionable Plan never trigger false done).
    slice_proj = build_fixture("acme", pathlib.Path(tmp) / "slicecase")
    sl1_path = slice_proj / "scrum/sprint-01-alpha/SprintBacklog.md"
    sl1_path.write_text(re.sub(
        r"## 3\. How[\s\S]*?(?=## 4\.)",
        "## 3. How\n\n| Done | Slice | Actionable Plan |\n| :---: | --- | --- |\n| | L0 template (PBI-1) | Update product-backlog-template.md |\n| | Board regression (PBI-1) | Verify ✓ cells in plan stay ignored |\n\nGate (How → Increment): 2026-12-13 — Approved\n\n",
        sl1_path.read_text(encoding="utf-8"),
    ), encoding="utf-8")
    slref = reference_data(slice_proj, ACME_SUMM)
    cases += 2
    sl1_blocks = card_data(slref, "sprint-01-alpha")["blocks"]
    want_sl1 = [
        {"n": "1", "title": "L0 template (PBI-1)", "done": False},
        {"n": "2", "title": "Board regression (PBI-1)", "done": False},
    ]
    if sl1_blocks != want_sl1:
        failures.append("PBI-131/148 3-column Done | Slice | Actionable Plan table mismatch: got %r, want %r" % (sl1_blocks, want_sl1))
    sl_dom, _ = run_node_dom(tpl, slref)
    sp1_node = sl_dom["spNodes"][0]
    sp1_steps = sl_dom["stepsLists"][0] if sl_dom["stepsLists"] else []
    if ("计划 2 项" not in sp1_node["metaText"]
            or any(ch["full"] for ch in sp1_node["chips"])
            or len(sp1_steps) != 2 or any(st["ok"] for st in sp1_steps)):
        failures.append("PBI-131 0-done graceful degradation failed: node=%r steps=%r" % (sp1_node, sp1_steps))
    check("PBI-131/148 3-column Done | Slice | Actionable Plan table (0 done) passes", slref, project=slice_proj)

    # Codex review regressions: pipes in chunked ProductBacklog title, escaped pipe \| in 3-col Slice cells, bilingual 完成/切片/行动计划, and ### 3. subheading interference.
    edge_proj = build_fixture("acme", pathlib.Path(tmp) / "edgecase")
    ep_path = edge_proj / "scrum/ProductBacklog.md"
    ep_text = ep_path.read_text(encoding="utf-8")
    ep_path.write_text(ep_text.replace("## PBI-1: 订单列表", "## PBI-1: A | B 订单列表", 1), encoding="utf-8")
    es1_path = edge_proj / "scrum/sprint-01-alpha/SprintBacklog.md"
    es1_text = es1_path.read_text(encoding="utf-8")
    distractor_sub = (
        "### 3. 备忘干扰项\n\n"
        "| 完成 | 切片 | 行动计划 |\n"
        "| :---: | --- | --- |\n"
        "| ✓ | 误命中子标题 | bad |\n\n"
        "## 3. How\n\n"
        "| 完成 | 切片 | 行动计划 |\n"
        "| :---: | --- | --- |\n"
        "| ✓ | 改 `a \\| b` 逻辑 (PBI-1) | 更新 `x \\| y` 并验证 ✓ 忽略 |\n"
        "| | 补测用例 (PBI-1) | 脚本验证 |\n\n"
        "Gate (How → Increment): 2026-12-13 — Approved\n\n"
    )
    es1_path.write_text(
        re.sub(r"## 3\. How[\s\S]*?(?=## 4\.)", distractor_sub, es1_text),
        encoding="utf-8",
    )
    eref = reference_data(edge_proj, ACME_SUMM)
    cases += 3
    epbi1 = next((it for it in eref["items"] if it["id"] == "PBI-1"), None)
    if not epbi1 or "A | B " not in epbi1["title"] or epbi1["group"] != "sprint":
        failures.append("pipe in chunked ProductBacklog title failed: %r" % epbi1)
    eblocks = card_data(eref, "sprint-01-alpha")["blocks"]
    want_eblocks = [
        {"n": "1", "title": "改 `a | b` 逻辑 (PBI-1)", "done": True},
        {"n": "2", "title": "补测用例 (PBI-1)", "done": False},
    ]
    if eblocks != want_eblocks:
        failures.append("escaped pipe / bilingual 切片 / ### 3. guard failed: got %r, want %r" % (eblocks, want_eblocks))
    if any("误命中子标题" in b["title"] for b in eblocks):
        failures.append("### 3. subheading interference leaked into how_slices: %r" % eblocks)
    check("escaped pipe, bilingual 切片 header, and ### 3. guard pass", eref, project=edge_proj)

    # Branch discovery
    br_dir = pathlib.Path(tmp) / "branchcase"
    br_dir.mkdir()
    branch = build_fixture("acme", br_dir, branch=True)
    bref = reference_data(branch, ACME_SUMM)
    check("branch case reference passes", bref, project=branch)
    sp2 = card_data(bref, "sprint-02-beta")
    cases += 1
    if not sp2["source"].startswith("branch "):
        failures.append("branch case: sprint-02 was not found on its branch (%s)" % sp2["source"])

    def mutate(label, fn, expect, base=ref, project=acme):
        d = copy.deepcopy(base)
        fn(d)
        check(label, d, project=project, want_ok=False, expect=expect)

    mutate("a branch source for a product log in working copy",
           lambda d: d["product"].update(source="branch main @ 1234567"), "product.source")

    # Product log only on branches
    pb_dir = pathlib.Path(tmp) / "productbranch"
    pb_dir.mkdir()
    pb = build_fixture("acme", pb_dir, product_branches=("product-old", "product-new"))

    def tip(branch_name):
        return subprocess.run(["git", "-C", str(pb), "rev-parse", branch_name], capture_output=True, text=True,
                              check=True).stdout.strip()

    pbref = reference_data(pb, ACME_SUMM)
    want_source = "branch product-new @ " + tip("product-new")[:7]
    cases += 1
    if pbref["product"]["source"] != want_source:
        failures.append("product branch case: expected %r, got %r" % (want_source, pbref["product"]["source"]))
    check("product log only on a branch passes", pbref, project=pb)
    mutate("product log only on a branch says working copy",
           lambda d: d["product"].update(source="working copy"), "product.source", base=pbref, project=pb)
    mutate("product log on older branch",
           lambda d: d["product"].update(source="branch product-old @ " + tip("product-old")[:7]), "product.source",
           base=pbref, project=pb)
    mutate("product log wrong commit",
           lambda d: d["product"].update(source="branch product-new @ 1234567"), "product.source",
           base=pbref, project=pb)

    mutate("a character of the Product changed", lambda d: d["product"].update(statement=d["product"]["statement"] + "。"), "product.statement")
    mutate("a character of the Product Goal changed", lambda d: d["product"].update(goal=d["product"]["goal"].rstrip("）")), "product.goal")
    mutate("a wrong product name", lambda d: d["product"].update(name="Other"), "product.name")
    mutate("a wrong closed count", lambda d: d["product"].update(closed=99), "product.closed")
    mutate("an item omitted", lambda d: d["items"].pop(), "items:")
    mutate("an item reworded", lambda d: d["items"][0].update(title="列表"), "items PBI-1")
    mutate("an item in the wrong group", lambda d: d["items"][0].update(group="next"), "group")
    mutate("an obsolete design group rejected", lambda d: d["items"][2].update(group="design"), "not one of sprint/next/later")
    mutate("an invented map stop", lambda d: d["product"]["map"].append({"text": "不存在的站"}), "not found in the product log")
    mutate("an invented map note", lambda d: d["product"]["map"][0].update(note="999"), "not in the map")
    mutate("an invented here id", lambda d: d["product"]["map"][0].update(here=["sprint-99-nope"]), "not an open Sprint")
    mutate("a Sprint omitted", lambda d: d["sprints"].pop(), "sprints:")
    mutate("a Sprint Goal changed", lambda d: card_data(d, "sprint-01-alpha").update(goal="改写"), "sprint sprint-01-alpha goal")
    mutate("a Sprint Now changed", lambda d: card_data(d, "sprint-01-alpha").update(now="改写"), "sprint sprint-01-alpha now")
    mutate("a Sprint item changed", lambda d: card_data(d, "sprint-01-alpha").update(items=["PBI-2"]), "sprint sprint-01-alpha items")
    mutate("a Sprint source changed", lambda d: card_data(d, "sprint-01-alpha").update(source="branch x @ 1234567"), "sprint sprint-01-alpha source")
    mutate("a Sprint block done flipped", lambda d: card_data(d, "sprint-01-alpha")["blocks"][0].update(done=False), "sprint sprint-01-alpha blocks")
    mutate("a bad time", lambda d: d.update(generated="today"), "generated")
    mutate("a bad lang", lambda d: d.update(lang="fr"), "lang")

    # Regression ⑥: IDEO ★ field mutations, omission, duplicate id, invalid folder id, missing ideos list
    mutate("ideos missing or not a list", lambda d: d.update(ideos=None), "ideos must be a list")
    mutate("an open IDEO log omitted", lambda d: d["ideos"].pop(), "ideos:")
    mutate("duplicate IDEO id", lambda d: d["ideos"].append(copy.deepcopy(d["ideos"][0])), "duplicate id")
    mutate("unsafe IDEO folder id", lambda d: d["ideos"].append({"id": "ideo-../bad"}), "invalid folder id")
    mutate("IDEO Question changed", lambda d: ideo_data(d, "ideo-checkout-flow").update(question="改一字"), "ideo ideo-checkout-flow question")
    mutate("IDEO For changed", lambda d: ideo_data(d, "ideo-checkout-flow").update(**{"for": "../ProductBacklog.md"}), "ideo ideo-checkout-flow for")
    mutate("IDEO Now changed", lambda d: ideo_data(d, "ideo-checkout-flow").update(now="改一字"), "ideo ideo-checkout-flow now")
    mutate("IDEO target wrong", lambda d: ideo_data(d, "ideo-checkout-flow").update(target="product"), "ideo ideo-checkout-flow target")
    mutate("IDEO source wrong", lambda d: ideo_data(d, "ideo-checkout-flow").update(source="branch x @ 1234567"), "ideo ideo-checkout-flow source")

    good = make_page(ref, tpl)
    check("a character lost from the template", page=good.replace("flex-wrap:wrap", "flex-wrp:wrap", 1), project=acme, want_ok=False, expect="template")
    check("a raw </script in a text", page=good.replace('"下单"', '"下</script>单"', 1), project=acme, want_ok=False, expect="</script")
    check("the placeholder left in", page=tpl, project=acme, want_ok=False, expect="placeholder")
    check("no data block", page="<html></html>", project=acme, want_ok=False, expect="no data block")
    check("invalid JSON", page=good.replace('"lang": "zh"', '"lang": zh', 1), project=acme, want_ok=False, expect="JSON")

    # PBI-110 & PBI-113/114 + Regressions ⑦ & ⑧: DoD heading guard + Node DOM sandbox (truncation, Chinese IDEO folder,
    # dual-attachment pills, ideo._t fallback, 4-item IDEO card, and <script> escaping via textContent).
    cases += 1
    dod_collision = commitments("### 1.3 产品DoD底线\n| 护栏 | 标准 |\n| --- | --- |\n## 3. Product Backlog Items\n| Commitment | Ignore |\n")
    if dod_collision != {}:
        failures.append("commitments() leaked DoD or Product Backlog heading into commitments: %r" % dod_collision)
    cases += 2
    if not re.search(r"\.panel\s*\{[^}]*\bmin-width\s*:\s*0\b", tpl):
        failures.append("PBI-110: .panel must set min-width:0 to prevent narrow-screen grid overflow")
    if "innerHTML" in tpl:
        failures.append("scrum-board-template.html must not use innerHTML")

    zh_proj = build_fixture("acme", pathlib.Path(tmp) / "zhideocase")
    (zh_proj / "scrum/ideo-看板调研").mkdir(parents=True)
    (zh_proj / "scrum/ideo-看板调研/IdeoBacklog.md").write_text(
        "# IDEO — 看板调研\n\n"
        "> Question: 中文目录与 <script>alert(1)</script> 标签能否安全渲染？\n"
        "> For: ../ProductBacklog.md\n"
        "> Now: Test：已完成双端核对\n",
        encoding="utf-8",
    )
    zh_ref = reference_data(zh_proj, ACME_SUMM)
    check("Chinese IDEO folder & <script> escaping pass check_page", zh_ref, project=zh_proj, forbid_warning=True)

    dom_data = copy.deepcopy(zh_ref)
    dom_data["items"] = [
        {"id": "PBI-1", "title": "调研：Stakeholder 自动登记与 --strict 校验", "status": "进行中", "size": "S", "group": "sprint"},
        {"id": "PBI-2", "title": "DSH: thin-shell adapter & config", "status": "进行中", "size": "M", "group": "sprint"},
        {"id": "PBI-3", "title": "方法论分享——公开系列：文章与视频", "status": "以后", "size": "L", "group": "later"},
        {"id": "PBI-4", "title": "Methodology sharing — public series: articles", "status": "待选", "size": "M", "group": "next"},
    ]
    dom_data["sprints"] = [{
        "id": "sprint-01-alpha",
        "goal": "底线可见、规约可控：补齐承诺注入与看板截短。",
        "now": "施工中",
        "items": ["PBI-1", "PBI-2"],
        "blocks": [{"n": "1", "title": "1-a 实现逻辑", "done": True}],
        "source": "working copy",
    }]
    # Include a stale Sprint target to verify template `x._t` defensive fallback to unattached
    dom_data["ideos"].append({
        "id": "ideo-stale-target",
        "question": "指向不存在冲刺时前端兜底是否不丢卡？",
        "for": "../sprint-99-closed/SprintBacklog.md",
        "target": "sprint-99-closed",
        "now": "Empathize",
        "source": "branch ideo-stale @ 1234567",
    })
    zh_hash = "#ideo-%E7%9C%8B%E6%9D%BF%E8%B0%83%E7%A0%94"
    dom_res, raw_json = run_node_dom(tpl, dom_data, next_hash=zh_hash)
    cases += 8
    if "<script>" in raw_json or (chr(92) + "u003cscript>") not in raw_json:
        failures.append("make_page did not escape < as backslash-u003c in raw JSON")
    ov_map = {x["id"]: x["short"] for x in dom_res["ovPbis"]}
    rt_map = {x["id"]: x["short"] for x in dom_res["routeItems"]}
    want_ov = {
        "PBI-1": "调研：Stakeholder 自动登记与 --strict 校验",
        "PBI-2": "DSH: thin-shell adapter & config",
        "PBI-3": "方法论分享",
        "PBI-4": "Methodology sharing",
    }
    if ov_map != want_ov:
        failures.append("PBI-110 overview shortOf mismatch: got %r, want %r" % (ov_map, want_ov))
    if rt_map != {"PBI-1": want_ov["PBI-1"], "PBI-2": want_ov["PBI-2"]}:
        failures.append("PBI-110 sprint route shortOf mismatch: got %r" % rt_map)
    sp_goals = dom_res["spNodes"][0]["goals"] if dom_res["spNodes"] else []
    if not sp_goals or sp_goals[0] != "底线可见、规约可控":
        failures.append("PBI-110 goalShort colon truncation regressed: got %r" % sp_goals)
    if dom_res["prodIdeosCount"] != 1 or dom_res["sprintIdeosCount"] != 1 or len(dom_res["ideoPills"]) != 3:
        failures.append("dual-attachment + x._t fallback pill counts mismatch: %r" % dom_res)
    zh_pill = next((p for p in dom_res["ideoPills"] if p["name"] == "看板调研"), None)
    if not zh_pill or zh_pill["href"] != zh_hash:
        failures.append("Chinese IDEO pill hash encoding failed: %r" % zh_pill)
    zh_data = copy.deepcopy(dom_data)
    zh_data["ideos"] = [{
        "id": "sprint-01-alpha/ideo-cropped", "question": "裁剪模式",
        "for": "../SprintBacklog.md", "target": "sprint-01-alpha", "now": "Define",
        "gates": [{"mode": "Empathize", "signed": True, "next": "Define", "text": "Signed"}],
        "source": "working copy", "stale": False,
    }]
    zh_nested, _ = run_node_dom(tpl, zh_data, next_hash="#sprint-01-alpha%2Fideo-cropped")
    nested_card = next((c for c in zh_nested["cards"] if not c["hidden"] and "裁剪模式" in c["text"]), None)
    if not nested_card or not any(l["href"] == "sprint-01-alpha/ideo-cropped/IdeoBacklog.md" for l in nested_card["links"]):
        failures.append("nested IDEO card link must include both validated path segments: %r" % nested_card)
    if dom_res["view"] != "card":
        failures.append("hashchange routing to Chinese IDEO card failed: view=%r" % dom_res["view"])
    visible_cards = [c for c in dom_res["cards"] if not c["hidden"]]
    if len(visible_cards) != 1 or "看板调研" not in visible_cards[0]["typ"]:
        failures.append("Chinese IDEO card did not become uniquely visible: %r" % visible_cards)
    else:
        vc = visible_cards[0]
        want_rel = "ideo-%E7%9C%8B%E6%9D%BF%E8%B0%83%E7%A0%94/IdeoBacklog.md"
        if ("<script>alert(1)</script>" not in vc["text"]
                or "无独立承诺" in vc["text"]
                or not any(l["href"] == "#product" for l in vc["links"])
                or not any(l["href"] == want_rel for l in vc["links"])):
            failures.append("Chinese IDEO card content / retired " + "ideo" + "NoGate / 5-mode Gate / link mismatch: %r" % vc)

    # Sprint 33 (PBI-118 M7-M12 & L6-L8) regressions:
    # 1. M7: URLs separated by `|`, English `Option B:`, equal-length ``... | For: ...`` backticks, and escaped `\|`.
    m7_proj = build_fixture("acme", pathlib.Path(tmp) / "m7case")
    (m7_proj / "scrum/ideo-m7").mkdir(parents=True)
    want_m7_q = (
        r"Compare https://a.example/x | https://b.example/y | Option B: bottom drawer | "
        r"``a | b ` c | For: ../sprint-01-alpha/SprintBacklog.md`` | Escaped \| For: ../fake"
    )
    (m7_proj / "scrum/ideo-m7/IdeoBacklog.md").write_text(
        "# IDEO — M7\n\n"
        "> Question: %s | For: ../ProductBacklog.md | Branch: ideo-m7\n"
        "> Now: Ideate | Variant B: card view\n" % want_m7_q,
        encoding="utf-8",
    )
    m7_ref = reference_data(m7_proj, ACME_SUMM)
    im7 = ideo_data(m7_ref, "ideo-m7")
    cases += 1
    if im7["question"] != want_m7_q or im7["now"] != "Ideate | Variant B: card view" or im7["target"] != "product":
        failures.append("M7 header splitting failed: %r" % im7)
    check("M7 URL/Option B/double-backtick/escaped-pipe header passes", m7_ref, project=m7_proj, forbid_warning=True)

    # 2. M8: `~~~` & 4-backtick fences, empty `> Now:` before `> Waiting for PO:`, `Slice count` / missing separator & real 2-col Slice table.
    m8_proj = build_fixture("acme", pathlib.Path(tmp) / "m8case")
    m8_s1 = m8_proj / "scrum/sprint-01-alpha/SprintBacklog.md"
    m8_s1.write_text(
        "# Sprint Backlog — Sprint 01 (alpha)\n\n"
        "> Started: 2026-11-13 | Branch: sprint-01-alpha\n"
        "> Now:\n"
        "> Waiting for PO: 选择结账配色\n\n"
        "~~~markdown\n"
        "> Now: fenced-tilde-now\n"
        "### 1.1 Sprint Goal\n"
        "| 承诺 | 围栏里的假目标 |\n"
        "| --- | --- |\n"
        "Gate (Why → What): 2026-11-13 — 围栏假放行\n"
        "### 2.1 Map\n"
        "| HMW | PBI |\n"
        "| --- | --- |\n"
        "| 围栏假问题 | PBI-99 |\n"
        "## 3. How\n"
        "| Slice | Actionable Plan |\n"
        "| --- | --- |\n"
        "| ✓ 围栏假切片 | 假 |\n"
        "~~~\n\n"
        "## 1. Why\n\n### 1.1 Sprint Goal\n\n| 承诺 | 订单一眼看清：列表上直接看到每笔订单的状态。 |\n| --- | --- |\n\n"
        "Gate (Why → What): Pending\n\n"
        "## 2. What\n\n### 2.1 Map\n\n"
        "| 步骤 | 说明 |\n| --- | --- |\n| 1 | 非 PBI 列干扰表应被跳过 |\n\n"
        "| HMW | PBI |\n"
        "| --- | --- |\n"
        "| 探索但无直接条目 | — |\n"
        "| 双破折号也跳过 | —— |\n"
        "| 模板占位也跳过 | `<PBI-xxx>` |\n"
        "| 单列残行不崩溃 |\n"
        "| 同格多号切分与保序去重 | `PBI-1`, PBI-3；PBI-1 / PBI-5<br/>— |\n"
        "| 再次出现不重复 | PBI-3 |\n\n"
        "## 3. How\n\n"
        "| Done count | Slice count | Actionable Plan details |\n"
        "| --- | --- | --- |\n"
        "| ✓ | 列名子串干扰表 | 无 |\n\n"
        "| Done | Slice | Actionable Plan |\n"
        "| :---: | --- | --- |\n"
        "| ✓ | (PBI-1, PBI-3, PBI-5) 真切片 | 页面可打开 |\n\n"
        "## 4. Increment\n\n> Now: 第四章引用不应被当作头部 Now\n",
        encoding="utf-8",
    )
    m8_ref = reference_data(m8_proj, ACME_SUMM)
    m8_sp1 = card_data(m8_ref, "sprint-01-alpha")
    cases += 1
    if (m8_sp1["now"] != ""
            or m8_sp1["waiting"] != "选择结账配色"
            or m8_sp1["gates"][0]["signed"]
            or m8_sp1["goal"] != "订单一眼看清：列表上直接看到每笔订单的状态。"
            or m8_sp1["items"] != ["PBI-1", "PBI-3", "PBI-5"]
            or m8_sp1["blocks"] != [{"n": "1", "title": "(PBI-1, PBI-3, PBI-5) 真切片", "done": True}]):
        failures.append("M8 tilde-fence / empty Now / waiting / §2.1 PBI multi-ID & 3-col Slice failed: %r" % m8_sp1)
    check("M8 tilde-fence, empty Now, waiting, §2.1 PBI multi-ID dedup, and exact 3-col Slice headers pass", m8_ref, project=m8_proj, forbid_warning=True)

    # 2b. PBI-122: unregistered `NEW` / `NEW-2` in §2.1 PBI column omitted from items with non-blocking warning.
    new_proj = build_fixture("acme", pathlib.Path(tmp) / "pbi122newcase")
    (new_proj / "scrum/sprint-01-alpha/SprintBacklog.md").write_text(
        "# Sprint Backlog — Sprint 01 (alpha)\n\n"
        "> Started: 2026-11-13 | Branch: sprint-01-alpha | PO: SeaPawn | SM: Master | Dev: Dev\n"
        "> Now: What\n"
        "> Waiting for PO: None\n\n"
        "## 1. Why\n\n### 1.1 Sprint Goal\n\n| 承诺 | 订单一眼看清：列表上直接看到每笔订单的状态。 |\n| --- | --- |\n\n"
        "## 2. What\n\n### 2.1 Map\n\n| HMW | PBI |\n| --- | --- |\n"
        "| 既有与新发现并列 | PBI-1, NEW, NEW-2, new |\n\n"
        "## 3. How\n\nGo-ahead: 尚未放行。\n\n## 4. Increment\n\n## 5. Test\n",
        encoding="utf-8",
    )
    new_ref = reference_data(new_proj, ACME_SUMM)
    new_sp1 = card_data(new_ref, "sprint-01-alpha")
    cases += 1
    if new_sp1["items"] != ["PBI-1"]:
        failures.append("PBI-122 NEW placeholder must be omitted from sprint items, got %r" % new_sp1["items"])
    check("PBI-122 unregistered NEW omitted from items and emits warning", new_ref, project=new_proj, want_ok=True, expect_warning="unregistered placeholder")

    # 3. M9: Non-ASCII / Chinese log path present ONLY on another git branch (`git ls-tree -z` + 40-char SHA).
    m9_proj = build_fixture("acme", pathlib.Path(tmp) / "m9zhbranch")

    def git_m9(*a):
        subprocess.run(["git", "-C", str(m9_proj), *a], check=True, capture_output=True)

    git_m9("init", "-q", "-b", "main")
    git_m9("config", "user.email", "t@t")
    git_m9("config", "user.name", "t")
    git_m9("config", "core.quotepath", "true")
    git_m9("add", ".")
    git_m9("commit", "-qm", "base")
    git_m9("checkout", "-qb", "ideo-zh-branch", "main")
    (m9_proj / "scrum/ideo-调研").mkdir(parents=True)
    (m9_proj / "scrum/ideo-调研/IdeoBacklog.md").write_text(
        "# IDEO — 调研\n\n> Question: 非当前分支的中文目录能否被 git ls-tree -z 正常收录？\n> For: ../ProductBacklog.md\n> Now: Empathize\n",
        encoding="utf-8",
    )
    git_m9("add", ".")
    git_m9("commit", "-qm", "add chinese ideo on branch")
    zh_branch_sha = subprocess.run(["git", "-C", str(m9_proj), "rev-parse", "refs/heads/ideo-zh-branch"],
                                   check=True, capture_output=True, text=True).stdout.strip()
    git_m9("checkout", "-q", "main")
    # RM5: create a tag with the exact same short name pointing to main (which lacks scrum/ideo-调研),
    # verifying full %(refname) + %(objectname) avoids `heads/ideo-zh-branch` ambiguity.
    git_m9("tag", "ideo-zh-branch", "main")
    m9_ref = reference_data(m9_proj, ACME_SUMM)
    cases += 1
    izh_br = next((x for x in m9_ref["ideos"] if x["id"] == "ideo-调研"), None)
    if (not izh_br
            or izh_br["source"] != "branch ideo-zh-branch @ " + zh_branch_sha[:7]
            or "git ls-tree -z" not in izh_br["question"]):
        failures.append("M9/RM5 Chinese branch + same-named tag discovery/read failed: %r" % izh_br)
    check("M9/RM5 Chinese branch IDEO path with same-named tag passes check_page", m9_ref, project=m9_proj, forbid_warning=True)

    # 4. M10 + nit-4: Symlink / NTFS junction rejection before reading, without false-flagging cloud reparse tags.
    class _FakeStat:
        def __init__(self, mode, tag=0):
            self.st_mode = mode
            self.st_reparse_tag = tag

    cases += 1
    if (not _is_link_or_junction("x", _FakeStat(stat.S_IFLNK | 0o777, 0))
            or not _is_link_or_junction("x", _FakeStat(stat.S_IFDIR | 0o755, 0xA000000C))
            or not _is_link_or_junction("x", _FakeStat(stat.S_IFDIR | 0o755, 0xA0000003))
            or _is_link_or_junction("x", _FakeStat(stat.S_IFREG | 0o644, 0x9000601A))):
        failures.append("M10/nit-4 _is_link_or_junction tag classification mismatch")

    ext_dir = pathlib.Path(tmp) / "outside-secret-dir"
    ext_dir.mkdir(parents=True)
    (ext_dir / "IdeoBacklog.md").write_text(
        "# SECRET\n\n> Question: OUTSIDE_SECRET_LEAK\n> For: ../ProductBacklog.md\n> Now: Leak\n",
        encoding="utf-8",
    )
    m10_proj = build_fixture("acme", pathlib.Path(tmp) / "m10link")
    link_path = m10_proj / "scrum/ideo-outside"
    linked_ok = False
    if os.name == "nt":
        jr = subprocess.run(["cmd", "/c", "mklink", "/J", str(link_path), str(ext_dir)], capture_output=True)
        linked_ok = jr.returncode == 0
    if not linked_ok:
        try:
            os.symlink(str(ext_dir), str(link_path), target_is_directory=True)
            linked_ok = True
        except OSError:
            linked_ok = False
    cases += 1
    if not linked_ok:
        failures.append("M10 selftest could not create junction or symlink for verification")
    else:
        P_m10 = read_project(m10_proj)
        if "ideo-outside" in P_m10["ideos"] or not any("unsafe symlink or junction" in e for e in P_m10["security_errors"]):
            failures.append("M10 outside link/junction was not blocked: %r" % P_m10)
        check("M10 outside link/junction rejected by check_page", ref, project=m10_proj,
              want_ok=False, expect="unsafe symlink or junction")

    # 5. M11: Missing template rejected, no `--allow-file-access-from-files`, and `--render` skipped when check_page has errors.
    cases += 3
    errs_notpl, _ = check_page(good, acme, None)
    if not any("missing board template" in e for e in errs_notpl):
        failures.append("M11 missing template_text was not rejected: %r" % errs_notpl)
    tampered_path = pathlib.Path(tmp) / "tampered-board.html"
    tampered_path.write_text(good.replace("flex-wrap:wrap", "flex-wrp:wrap", 1), encoding="utf-8")
    cli_r = subprocess.run(
        [sys.executable, "-X", "utf8", "-I", str(HERE / "check.py"),
         "check", "--project", str(acme), "--page", str(tampered_path), "--render"],
        capture_output=True, text=True, encoding="utf-8",
    )
    cli_json = json.loads(cli_r.stdout)
    if cli_r.returncode == 0 or cli_json.get("ok") is not False or cli_json.get("render") is not None:
        failures.append("M11 --render did not skip browser on tampered shell: rc=%r out=%r" % (cli_r.returncode, cli_json))
    cli_notpl = subprocess.run(
        [sys.executable, "-X", "utf8", "-I", str(HERE / "check.py"),
         "check", "--project", str(acme), "--page", str(tampered_path),
         "--template", str(pathlib.Path(tmp) / "no-such-tpl.html"), "--render"],
        capture_output=True, text=True, encoding="utf-8",
    )
    if cli_notpl.returncode == 0 or "no template" not in cli_notpl.stdout:
        failures.append("M11 missing --template CLI check did not fail closed: %r" % cli_notpl.stdout)

    # 6. M12: Reject NaN/Infinity, malformed field types (no uncaught TypeError), duplicate PBI IDs, and later/next misgrouping.
    check("M12 NaN in JSON rejected", page=good.replace('"done": true', '"done": NaN', 1),
          project=acme, want_ok=False, expect="not valid JSON")
    check("M12 Infinity in JSON rejected", page=good.replace('"done": true', '"done": Infinity', 1),
          project=acme, want_ok=False, expect="not valid JSON")
    mutate("M12 boolean closed rejected", lambda d: d["product"].update(closed=True), "product.closed")
    legacy_zero = copy.deepcopy(ref)
    legacy_zero["product"]["closed"] = 0
    check("M12 legacy closed=0 passes", legacy_zero, project=acme, forbid_warning=True)
    mutate("M12 dict inside sprints[0].items rejected cleanly",
           lambda d: d["sprints"][0].update(items=[{"bad": 1}]), "items must be a list of strings")
    mutate("M12 int done in sprint block rejected",
           lambda d: d["sprints"][0]["blocks"][0].update(done=1), "boolean done")
    mutate("M12 string here in product.map rejected",
           lambda d: d["product"]["map"][0].update(here="sprint-01-alpha"), "here must be a list of strings")
    mutate("M12 duplicate PBI ID in page items rejected",
           lambda d: d["items"].append(copy.deepcopy(d["items"][0])), "duplicate id")
    mutate("M12 later item mislabeled next rejected",
           lambda d: next(x for x in d["items"] if x["id"] == "PBI-4").update(group="next"),
           "expected 'later'")
    mutate("M12 next item mislabeled later rejected",
           lambda d: next(x for x in d["items"] if x["id"] == "PBI-3").update(group="later"),
           "expected 'next'")
    dup_log_proj = build_fixture("acme", pathlib.Path(tmp) / "m12duplog")
    dlp = dup_log_proj / "scrum/ProductBacklog.md"
    dlp.write_text(
        dlp.read_text(encoding="utf-8") + "\n## PBI-1: 重复项\n\n- **状态**: 待选\n- **规模**: S\n",
        encoding="utf-8",
    )
    check("M12 duplicate PBI ID in ProductBacklog chapter 3 rejected", ref, project=dup_log_proj,
          want_ok=False, expect="duplicate item id")

    # 7. L6, L7, L8 (+ nit-5): Prototype-key safety (#toString / constructor), long IDEO wrapping & title, PBI-1 vs PBI-10/ISSUE-1/AC-118-1/5-Gate.
    cases += 2
    if not re.search(r"\.ideo-pill\s*\{[^}]*flex-wrap\s*:\s*wrap", tpl) or not re.search(r"\.ideo-row\s*\{[^}]*flex-wrap\s*:\s*wrap", tpl):
        failures.append("L7: .ideo-pill and .ideo-row must allow flex-wrap:wrap")
    if not re.search(r"\.ideo-pill b\s*\{[^}]*overflow-wrap\s*:\s*anywhere", tpl) or not re.search(r"\.ideo-row b\s*\{[^}]*overflow-wrap\s*:\s*anywhere", tpl):
        failures.append("L7: .ideo-pill b and .ideo-row b must set overflow-wrap:anywhere")

    l68_data = copy.deepcopy(zh_ref)
    l68_data["items"] = [
        {"id": "PBI-1", "title": "订单列表徽章", "status": "在 Sprint 01", "size": "S", "group": "sprint"},
        {"id": "PBI-5", "title": "批量重试", "status": "在 Sprint 01", "size": "M", "group": "sprint"},
        {"id": "PBI-10", "title": "订单分页导出", "status": "在 Sprint 01", "size": "M", "group": "sprint"},
    ]
    l68_data["sprints"] = [{
        "id": "sprint-01-alpha",
        "goal": "精确归属：PBI-1、PBI-5 与 PBI-10 不串计数。",
        "now": "施工中",
        "waiting": "None（等待 Developer 提交）",
        "gates": [
            {"id": "why-what", "signed": True, "text": "2026-12-13 — PO"},
            {"id": "what-how", "signed": True, "text": "2026-12-13 — PO"},
            {"id": "how-increment", "signed": False, "text": "Pending"},
            {"id": "increment-test", "signed": False, "text": "Pending"},
            {"id": "test-close", "signed": False, "text": "Pending"},
        ],
        "items": ["PBI-1", "PBI-5", "PBI-10"],
        "blocks": [
            {"n": "1", "title": "完成 PBI-10 导出与 AC-118-1 核验", "done": True},
            {"n": "2", "title": "整理 ISSUE-1 / PBI-1x / PBI-1-2 / OTHER-PBI-1 / x1y / 1-2 / 5-Gate 干扰项", "done": True},
            {"n": "3", "title": "实现PBI-1功能", "done": True},
            {"n": "4", "title": "补 PBI-1：列表徽章", "done": False},
        ],
        "source": "working copy",
    }]
    l68_data["ideos"] = [{
        "id": "ideo-very-long-unbroken-exploration-slug-for-narrow-screen-check",
        "question": "原型键 constructor 与超长短名是否安全？",
        "for": "constructor",
        "target": "constructor",
        "now": "Prototype：验证中",
        "waiting": "",
        "gates": [{"mode": m, "signed": False, "next": "", "text": ""} for m in IDEO_MODES],
        "source": "working copy",
    }]
    l68_dom, _ = run_node_dom(tpl, l68_data, initial_hash="#toString", next_hash="#constructor")
    cases += 6
    vis_l68 = [c for c in l68_dom["cards"] if not c["hidden"]]
    if l68_dom["view"] != "ov" or len(vis_l68) != 1 or "Sprint 01" not in vis_l68[0]["typ"]:
        failures.append("L6 #toString / #constructor hash did not fall back to default card: view=%r cards=%r" % (l68_dom["view"], vis_l68))
    if (len(l68_dom["ideoPills"]) != 1
            or "未挂靠" not in l68_dom["ideoPills"][0]["tag"]
            or not l68_dom["ideoRows"]
            or not l68_dom["ideoRows"][0]["title"].startswith("very-long-unbroken-exploration-slug-for-narrow-screen-check · ")):
        failures.append("L6/L7 constructor target fallback or .ideo-row title failed: pills=%r rows=%r" % (l68_dom["ideoPills"], l68_dom["ideoRows"]))
    rt_prog = {x["id"]: (x["progress"], x["fillWidth"], x["done"]) for x in l68_dom["routeItems"]}
    sp_chips = {x["num"]: x["full"] for x in l68_dom["spNodes"][0]["chips"]}
    if rt_prog.get("PBI-10") != ("✓ 1 / 1 切片", "100%", True) or rt_prog.get("PBI-1") != ("✓ 1 / 2 切片", "50%", False):
        failures.append("L8/RL5 route per-item counts mismatch on PBI-1x/PBI-1-2/OTHER-PBI-1/x1y/Chinese adjacency: %r" % rt_prog)
    if rt_prog.get("PBI-5") != ("", "", False):
        failures.append("Sprint 40 bare-number guard failed: PBI-5 falsely matched 5-Gate: %r" % rt_prog)
    if sp_chips != {"1": False, "5": False, "10": True}:
        failures.append("L8/nit-5 overview chip completion mismatch: %r" % sp_chips)
    if l68_dom["waitBoxes"]:
        failures.append("Non-waiting 'None（等待...）' falsely rendered .wait alert: %r" % l68_dom["waitBoxes"])
    if l68_dom["closedText"] != "":
        failures.append("Retired .closed badge should not render: got %r" % l68_dom["closedText"])


    ctx['cases'] += cases
    ctx['acme'] = acme
    ctx['ref'] = ref
    ctx['mutate'] = mutate
    ctx['zh_ref'] = zh_ref
