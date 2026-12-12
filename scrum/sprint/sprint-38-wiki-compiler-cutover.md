# Sprint Backlog — Sprint 38 (wiki-compiler-cutover)（已归档）

> Started: 2026-12-12 | Closed: 2026-12-13 | Branch: claude/sprint-38-wiki-compiler-cutover-c40ab6（已 `--no-ff` 合入 `main` @ `2ea54f9`） | PO: SeaPawn | SM: # [master]-[main]-[manage sprint] | Dev: Sprint 38 Developer
> Status: 已收官归档（`PBI-109` 完成，随后单独提交汇总 `v0.9.0` 改号发版，tag `sprint-38-wiki-compiler-cutover`）

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 可自演进且有据可查的方法论 Wiki：用遵循 LLM-Wiki 与 Knowledge Wiki 溯源规范的互链维基百科正式替换伴生插件里的过渡规约，每条核心规约都能追到不可变原料或原典出处、单页紧凑易读且跨宿主校验全过，并跑通「新反馈入原料库 → AI 增量编译与 Lint 查矛盾 → diff 审阅」的长期维护闭环——照着就能在日常多项目里按图索骥调用全部方法论，也能随实战经验持续增量演进而不失真。 |
| --- | --- |

### 1.2 Risk & Fear Questions（收官回标）

| 风险 | 验证问题 | 收官回标 |
| --- | --- | --- |
| 扫描大范围转录与旧记忆时混入已淘汰旧口径或本机隐私 | 预处理抽取与 Analyzer 核查后，最终编译出的 Wiki 是否严格遵循 L0–L3 权威优先级（零回流 Design Sprint / 4 列工作项 / 冲刺常驻 HMW / 旧 scrum/documents/ / 旧 4-Gate 无 Test 前门禁 / 错误禁开 Workflow 口径），且零混入本仓私有工程技、本机路径、兄弟私有仓名或个人隐私？ | **是** |
| Wiki 编成空泛百科或单页过胖导致检索漏读与双端截断 | 编译产物是否采用真 Knowledge Wiki 深度拓扑（`_index.md` `Where to start` 导览 + `SKILL.md` 入口 + 按语义域拆分的原子互链节点），单节点体积控制在跨宿主一次读取友好的紧凑范围（硬上限 ≤ 6 KB）且满足 DSH < 8,192 cp 分片与 CC/DSH <= 500 / 1024 描述预算，比旧过渡规约更好检索？ | **是** |
| 溯源标注流于形式或与 L0 纯原典主插件口径打架 | 是否每条核心规约均挂有可核验符号化出处（`[source: ... \| as-of: ...]` 指向 `raws/`、官方原典或经确认的归档／实战经验），并经 Lint／Analyzer 核实零断链、零孤儿节点、零遗留 `MOVED TO` 桩、零与主插件 3 内核／3 命令／3 模板（5-Gate）／只读 stakeholder 矛盾？ | **是** |
| 增量维护只停在纸面而跑不通真实闭环 | 是否用真实新增原料 `RAW-08`（及隔离变异夹具演练）实际跑通「新增原料 → 增量 Extract/Analyze/Organize 与 `_log.md` 记账 → 结构与矛盾 Lint → diff 审阅」全流程，证明未来不靠人工全量重写即可增量更新 Wiki？ | **是** |

## 2. 阶段门禁与 PO 授权链（原话留痕）

1. **`Gate (Why → What)`**：`2026-12-12T14:54:41+08:00[Asia/Shanghai]` — PO SeaPawn 签行放行进入 `2. What`；同日 `15:03:09` 拍板纯英文 Wiki、开启跨仓记忆脱敏轻捞、合并发 `v0.9.0`；`15:15:27` 书面全权委托 SM（「现在我就开始授权。现在我都把后面的工作授权给你。我打算出去逛一会儿。哦，有问题的话向我报告。」）；`15:26:19` 补充开启 `timed-waiting` 并指正双模板须补齐第 5 道 `Test` 前 `Gate`；`15:34–15:39` 当面纠偏 4 项（彻底废弃旧 `details/` 深度重构真 Knowledge Wiki 拓扑、按 Anthropic Knowledge Wiki 原版四阶段 `Workflow` 构建、废止 SM 自行外推的「brief 默认禁开 Workflow」错误记忆、纯对话扫描扩至 Sprint 28 以来全量 15 条 Master/Dev 转录）；`15:47:48` 指示在 `## 5. Test` 纳入 Codex 独立只读异构审阅。
2. **`Gate (What → How)` & `Gate (How → Increment)`**：`2026-12-12T15:50:00+08:00[Asia/Shanghai]`（`babbb2d`）— SM 逐行复核重写版 `2. What` / `3. How`（`ebaf264`）并补入 Codex 门禁后依 PO 授权代理重签放行（取代原 `15:18` / `b33805b` 旧签行），锁定仅限当前分支本地提交及冻结文件 `0 B`。
3. **`Gate (Increment → Test)`**：`2026-12-12T22:45:00+08:00[Asia/Shanghai]`（`defce1d`）— SM 核验 Dev 第 4 章交接（`c83554d`）干净停手且 `## 5. Test` 完全留空后代理签行冻结分支进入独立 `## 5. Test`。
4. **`Gate (Test → Close)`**：`2026-12-13T00:32:00+08:00[Asia/Shanghai]`（`e511ff4`）— SM 核验终版代码 `919a9c2`（含 `CM9` 本日志补齐）5 层独立核验 0 阻塞 / 0 警告，依 PO `2026-12-13T00:31:23+08:00` 书面全权授权（「现在给你授权，直到全部做完，并且推送后，更新完本机插件之后结束。」）代理签行收官、合入 `main`、独立提交 `v0.9.0` 发版推送并升级本机双端插件。

## 3. 交付压缩（`PBI-109` L，提交链 `2146684 → 23f2ca8 → 5474eaf → c83554d → defce1d → f94b885 → 5b7d14b → 919a9c2 → e511ff4 → 2ea54f9`）

1. **深度重构纯英文 Knowledge Wiki（Batch 2 基线 `23f2ca8`，删旧 `details/` 13 篇）**：
   - 经 Anthropic Knowledge Wiki 四阶段动态 `Workflow`（`wf_00d5e4ca-def` + `wf_67190c8d-1b6`，`18/18` 脱敏批次 `Check what ran` 全覆盖，含 Sprint 28–37 全部 15 条 Master/Dev 转录与 `RAW-01..07`），建成 **`plugins/ideo-scrum-wiki/skills/wiki/`** 全新 4 域 21 原子节点（`roles/` 5、`artifacts/` 5、`workflows/` 9、`architecture/` 2，全员 `<= 6,144 B` 纯 LF）+ `_index.md`（`5,984 B`）+ `SKILL.md`（`14,206 B` / `14,092 cp > 8,192 cp` 兼容 DSH 双分片；`:12` 明令加载 `SKILL.md` 后跳过 `_index.md` 防重复读），每条事实带 `[source: <ID> | as-of: <YYYY-MM-DD>]` 与 `[[slug]]` + `` `<domain>/<slug>.md` `` 双锚定。
   - 落盘仓根维护面 `raws/_schema.md`（LLM-Wiki + Knowledge Wiki 宪法，`S28+` 开放区间）、`raws/_log.md`（追加流水账）、`.gitattributes`（锁定 Wiki 与 `_schema`/`_log` 纯 LF）与 `scripts/wiki_lint.py`（融合 10 项图健康度、行级与 frontmatter 双向 1:1 溯源、5-Gate / 反回流检查、共享全向量脱敏/隐私守卫、无 `shutil.rmtree` 零误删安全语料准备器与 **49/49 正反变异 `--selftest`**）。
2. **双模板 5-Gate 修正与 `RAW-08` 真实增量编译闭环（Batch 3 `5474eaf`）**：
   - `plugins/ideo-scrum/template/sprint-backlog-template.md:40` 补 `Gate (Increment → Test)`，`ideo-backlog-template.md:33` 补 `Gate (Prototype → <Next mode or Close>)`；
   - 封板不可变 **`raws/08-five-gates-workflow-and-field-lessons.md`（`RAW-08`）**（`RAW-01..07` 保持 `0 B`，显式 `supersedes_or_tensions` 覆盖 `RAW-01 §2`、`RAW-04`、`RAW-05` 旧 4-Gate 及 `RAW-02:34` 误泛化禁 `Workflow` 条款，收编 Sprint 37 3 篇冲刺 MIT 方法、`47c14b4` Dev 硬停手与 Master 四手段 `Test` 调度、11 条跨仓脱敏通用原则）；实证 `wiki_lint.py` 先亮红灯再经 5-agent 增量工作流（`wf_92c100c2-1d5`）编译收绿，`git diff 23f2ca8..5474eaf`（25 文件 `+236/-124`）留存完整增量维护铁证。
3. **4 处随期尾项与全仓外链/校验同步（Batch 1 `2146684` + `5b7d14b` + `919a9c2`）**：
   - 校准 `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md:8-9,21-22,56` 与 `methods/cross-domain-reference-scan.md:42`（L0 零反向引用，38 篇 Bootleg 与 5 篇 `modes/` 全部 `0 B`）；
   - `scripts/check_dsh.mjs`（`13/13` PASS）升级 Test 1/4 递归扫描全部 23 篇新 Wiki 与 5-Gate 模板断言，并在 Test 11 增补双端 `commitments.sh` + `dsh/commitments.js` 对 `scrum/sprint/` 三形态归档与纯产品基线逐字节全等负例；全仓活跃文件旧 `skills/wiki/details/` 归零、`docs/` 13+ 旧平铺句柄全部直链新语义节点（`check_docs.py` **222 链 0 错**）。

## 4. 独立 5 层 `## 5. Test`、Review 与 Retro 收官决定（终验提交 `919a9c2`）

- **5 层独立核验全绿（`0 阻塞 / 0 警告`）**：
  1. **SM 确定性门禁与运行态**：`claude plugin validate --strict` 3/3、`wiki_lint.py check` 0 错 / `--selftest` **49/49**、`check_dsh.mjs` **13/13**、`npm pack` **107 文件**（23 份 Wiki / 0 `raws` / 0 `details` / 0 `hooks`）、`check_docs.py` **222 链 0 错** / `--selftest` **19/19**、`board_check selftest` **117/117**（实测 `CM9` 关联 `PBI-109`）、`stranger_test selftest` ok、`sh -n` x2 OK、双端 `commitments` 同构 `true`（793 字）、DSH `0.2.3-alpha.4` 真 `app.asar` `schemastery` 冒烟 PASS、冻结红线 `0 B`、活跃文件旧 `details/` = `0`。
  2. **`plugin-dev:plugin-validator`（Haiku）**：`defce1d → 5b7d14b → 919a9c2` 终验 **PASS（0 阻塞 / 0 警告）**。
  3. **两轮干净上下文只读 diff 审计**：Round 1（`defce1d`）抓出 `scripts/wiki_lint.py` 3 项阻塞（`B1–B3`，`f94b885` 全修）；Round 2（`5b7d14b..919a9c2`）逐项核实 Codex 23/23 闭环、Python 3.10 AST 语法合规、0 丢删测试、0 冻结改动。
  4. **新鲜只读 `veteran-user` stakeholder 审阅（`defce1d`）**：结论「有条件满意」，抓出 `V-B1`（`lightweight-how-and-build.md:33` 返工误写 `blank` → 改为 `untouched`）与 `V-B2`（`docs/` 死 slug 与 13+ 旧句柄 → 全迁直链），均于 `5b7d14b` 闭环，并独立印证 PO 的 `_index.md` vs `SKILL.md` 冗余观察。
  5. **单遍只读 Codex 异构审阅（`gpt-6.2-astra` / `max`，`5b7d14b`，仓外报告 `S:\IDEO-Scrum-Archives\sprint-38-codex-review\report.md`，0 工作树 broker 残留）**：原判 `5 B / 15 M / 4 L` → **`24/24` 全闭环**（`919a9c2` 闭环 23 项 + SM 于 `e511ff4` 闭环 `CM9`）。
- **DoD 总结**：Output Done **4/4 满足**、Outcome Done 2 项「尚未观察」/ 2 项「部分实证（待 `v0.9.0` 升级后日常观察）」、`§1.2` 四风险 **4/4「是」**。
- **代理 Review & Retro 收官决定**：`_index.md` vs `SKILL.md` 保持 `919a9c2` 已验态发 `v0.9.0`（`:12` 已防重复读），将单入口取舍与 `veteran-user` 建议 #4（`commands/master.md:54-55` 措辞软化）记入 `PBI-128`；收官同步刷新 `AGENTS.md:61` 与 `scrum/ProductBacklog.md`（关闭 `PBI-109`）；落盘 3 条独立 Retro 记忆（`what-never-locks-how-or-legacy-layout.md`、`five-gates-include-pre-test-and-remediation-untouched.md`、`wiki-corpus-preparer-safety-and-codex-heterogeneous-test.md`）；归档 Sprint 38 Dev 会话、清理工作树与分支、打 tag `sprint-38-wiki-compiler-cutover`，并单独提交 `v0.9.0` 改号、推送 `origin` 及升级本机双端插件。
