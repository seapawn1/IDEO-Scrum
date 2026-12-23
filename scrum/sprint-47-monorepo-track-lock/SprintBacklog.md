# Sprint Backlog — Sprint 47 (Monorepo 多独立产品单会话选轨与不串轨)

> Started: 2026-12-24 | Branch: claude/sprint-47-monorepo-track-lock-4d8881 | PO: SeaPawn | SM: Master (full delegation, 2026-12-24T00:06:35+08:00) | Dev: sprint-47-dev-pbi-135
> Now: 独立 ## 5. Test 三份证据台账已在产品终态提交 8f7c2df 上全部核验通过（含 plugin-validator、Codex 两轮只读异构审阅、veteran-user Stakeholder 审阅、69/69 确定性回归与 3/3 真机无头探针），已推送分支开启 GitHub PR 跑云端 Ubuntu CI，停在 Gate (Test → Close) 待 PO 终审
> Waiting for PO: 审阅 GitHub PR 与云端 Ubuntu CI，签发 Gate (Test → Close) 授权合入 main 并执行 Review/Retro 收官

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 多产品同仓单轨稳锁、跨包不串轨：从真 Monorepo 仓根或 Worktree 启动 Claude Code 会话时开场只见中立产品名片，凭命令带路径或纯自然语言一步锁准目标产品；此后承诺刷新、跨 Worktree 切换、压缩续接与子代理派发全程只认该轨且零父级污染，普通单根仓保持零感知原样，照着就能在单仓多产品下各自独立跑冲刺。 |
| --- | --- |

> 背景（表外，不进承诺）：`docs/monorepo-scrum-design.md` 已完成 `PBI-135` 路线定版与可抛弃原型实证（留档于本地分支 `ideo-monorepo-scrum` `a4a7755`）；本期修复 Pre-What 审查补抓的 6 项跨端/编码边界（`B-1`–`B-6`），正式落地主插件钩子、伴生 Wiki 轨道化路径规约、双语文档与常驻 Ubuntu CI 回归，并核验桌面端接缝。

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 桌面端两处未验接缝体验卡手 | 在 Claude Code 桌面端或等价真实输入载荷核验中，多轨未锁态敲漏参 `/ideo-scrum:master` 被 `UserPromptSubmit` `block` 时报错指引是否清晰无死锁，且原生 `start_session(initiation: "offer")` 仅传 `title` 时不会被 `PreToolUse` 误拦？ |
| 双端 POSIX sh 与契约失配 | 正式落地 `plugins/ideo-scrum/hooks/` 并接入 `.github/workflows/ci.yml` 后，≥36 项多轨回归（含中文轨道路径、软链内层 `.git`、最小白名单环境 `pwd -W`）与 `check_dsh.mjs` 在 Windows Git Bash 与云端 Ubuntu CI（`dash` + `mawk`）下是否全绿，且单根普通仓输出逐字节零差异？ |
| 旧字面路径指引致子轨串号误删 | 联动修订主插件内核、新增 `RAW-12`、伴生 Wiki 关联节点与双语文档后，查号、建日志与收官删夹指引是否均锚定当前活跃轨道 `<track>/scrum/`（单根/根轨为 `scrum/`），且全部 Wiki 节点满足 `<= 6,144 B`、`prepare-corpus` 无时间倒挂与 `wiki_lint.py` 零报错？ |
| 原型资产残留或破双插件零耦合 | 正式增量是否彻底剥离 `PROTO_*` 一次性调试落盘与原型头、主插件与伴生 Wiki 保持零反向耦合，且 `check_pack.mjs` 确认测试套件与 `raws/` 未混入双端分发包？ |

Gate (Why → What): 2026-12-24T00:03:12+08:00 — PO 签发进入 What 并指定走 GitHub PR + CI；2026-12-24T00:06:35+08:00 PO 全权授权 Master 协同 Developer 推进后续阶段（原话：「然后你们共同推进sprint的其他阶段，我全权授权给你，途中你可以调用第二意见帮助你决策，并且你可以使用codex进行review。」）

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    PO(["PO / AI 会话从 Monorepo 仓根或 Worktree 启动"]) --> S1["1. SessionStart 发现合格轨道：单根走零感知快车道，多轨仅出 路径｜Product 中立名片 (PBI-135)"]
    S1 --> S2["2. 斜杠命令带路径或纯自然语言调角色 Skill(args) 一步原子落盘仓外 .track 锁 (PBI-135)"]
    S2 --> S3["3. 首次成套注入锁定产品承诺与风险（零父级抬头，带轨道化 §1.3 与派工口令提示） (PBI-135)"]
    S3 --> S4["4. 跨包读写、进出 Worktree、日志变更与 /compact 全程按 (common_git_dir, product_root) 稳锁本轨 (PBI-135)"]
    S4 --> S5["5. SubagentStart 精准向执行子代理与 stakeholder 灌入父轨并跳过独立顾问/Explore；start_session 校验轨道口令 (PBI-135)"]
    S5 --> S6["6. 按轨道化 Wiki 与内核指引在本轨 <track>/scrum/ 内安全查号、开冲刺与收官删夹 (PBI-135)"]
    S6 --> E(["单仓多独立产品各自专注推进冲刺，跨包参考零串轨、零误删"])
```

### 2.2 Refinement

| PBI | 规模 | 本期纳入范围 |
| --- | --- | --- |
| PBI-135 | L | Claude Code 单仓多独立产品 `scrum/` 的单会话选轨、仓外跨 Worktree 锁轨、子代理与跨会话派工护栏、下游轨道化路径规约及常驻跨平台 CI 回归 |

- **价值结果标准（Outcome Criteria）**：熟手在母子双层或平级多包 Git Monorepo 的仓根或 `.claude/worktrees/*` 启动 Claude Code 时，无需 `cd` 即可一步锁死唯一目标产品轨道，跨包只读/编辑与 `/compact` 后零父级承诺污染、查号与收官删夹零跨轨误伤，同时普通单产品仓库保持零额外心智负担。
- **验收标准（Acceptance Criteria，基于 `docs/monorepo-scrum-design.md` 与 Pre-What 实查校准）**：
  1. **AC-1 单根零回归与跨平台 POSIX 兼容**：仅含单个根 `.` 轨道（且扫描完整、无畸形 `.ideo-scrum-tracks`）或无 `.git` 回退时，`plugins/ideo-scrum/hooks/commitments.sh` 输出与 `dsh/commitments.js` 保持逐字节一致；任何形态内层 `.git`（含符号链接/不可读 `.git`）向上寻根立即硬停；`LC_ALL=C awk` 正则字符类零 UTF-8 字面多字节、`utf8_trunc` 免有符号 `char` 比较隐患、`canon_dir_key` 在 Windows 最小白名单环境（`env -i`）仍优先 `pwd -W` 归一并在 Linux `dash` 无感回退 `pwd -P`；剥离全部 `PROTO_*` 调试开关与原型头，守住 `check_dsh.mjs` 既有 5 项强契约。
  2. **AC-2 多轨中立名片、两类硬切与三条硬不变量**：多轨或「仅 1 个非根子产品」仓在未锁态 `SessionStart` 仅出窄解析 `路径｜Product` 名片（零 Goal/DoD，空模板退为仅路径，支持可选权威清单 `.ideo-scrum-tracks` 并对畸形项显式告警绝不退回单根）；第一类 `/ideo-scrum:<role> <path>` 在 `UserPromptSubmit` 第 0 秒校验（未锁漏参/无效直接 JSON `block`，已锁同轨换角色免参、异轨拒切）；第二类纯自然语言经 `PreToolUse`/`PostToolUse(Skill)` 锁轨并用 `.fp` 防次轮双注，`scrum-kernel`/`sprint-kernel` 作防绕过关卡；仓外 `$CLAUDE_PLUGIN_DATA/ideo-scrum-commitments/` 分离 `.track`（`set -C` 先写胜出）与 `.fp`，跨越 `EnterWorktree`/`ExitWorktree`、`/compact`、`--resume`、`/clear`（清锁）与冲刺承诺动态增改删，严守三条硬不变量（单根隐式 `single` 亦禁中途切子轨；写锁失败不宣告成功；断轨显式报错绝不回退仓根；空模板锁轨提供中英双语确认回执；`IDEO_SCRUM_COMMITMENTS=off` 裁剪空白后静默多轨名片与新护栏，仅留压缩角色提醒）。
  3. **AC-3 子代理分流与跨会话派工口令**：`SubagentStart` 向执行子代理与 `ideo-scrum:stakeholder` 注入父轨客观承诺，跳过 `second-opinion:*`、`Explore`、`claude-code-guide`、`statusline-setup`，且子代理内调 `Skill` 绝不改写父 `.track`/`.fp`；`PreToolUse(mcp__ccd_session__start_session)` 准确提取含空格、中文字符与中英文标点尾随的 `Active Scrum track: <track|none>`，放行无 `prompt`/`background` 的 `offer` 提议卡，并在中英文锁轨抬头或派工指引中明示 `Active Scrum track: <track>` 口令以防首次派工误拒。
  4. **AC-4 内核、原料库、伴生 Wiki、双语文档与常驻 CI 同步**：L0 仅微调 `scrum-kernel/SKILL.md` 与 `ideo-kernel/SKILL.md` 正文中两处硬编码根路径措辞（不动 frontmatter `description`，严格保持对 Wiki 零耦合）；新增 `raws/12-monorepo-track-isolation.md`（`RAW-12`，不扰动 `RAW-01..11` `updated_at`）并同步 `raws/{README,_log}.md` 及伴生 Wiki 关联文件（重点将查 PBI/Sprint 号与收官删夹锚定 `<track>/scrum/`，多轨子会话禁覆写根 `ScrumBoard.html`）；同步双语 `docs/maintaining*.md`、`README*.md` 与 `docs/glossary.md`；将 ≥36 项多轨确定性与对抗回归并入常驻测试使本地与 GitHub Actions `ubuntu-latest` CI 自动同跑。
- **明确不纳入范围（Out of Scope）**：DSH 侧多轨选轨同步（`dsh/` 运行时保持 `0 B` 功能改动）、多轨 `ScrumBoard.html` 聚合（归 `PBI-124`）、共用 `commands/*.md` / `template/*.md` / `board/scrum-board-template.html`（保持 `0 B`）、插件版本号变更（保持 `0.9.4`），且工作树内保持 `scrum/ProductBacklog.md` 与 `scrum/ScrumBoard.html` `0 B` 改动。
- **冻结 `## 5. Test` 验收门槛（Frozen Test Bars）**：
  1. **确定性与云端 Ubuntu CI 全绿**：`claude plugin validate --strict`（双插件与 `.`）+ `plugin-dev:plugin-validator`（`model: haiku`）、`node --test scripts/check_dsh.mjs`（含 ≥36 项多轨回归及受控红灯→修绿自证）、`wiki_lint.py check` & `--selftest`（含外部临时目录 `prepare-corpus` 无时间倒挂核查）、`check_docs.py` & `--selftest`、`board_check/check.py selftest`、`check_pack.mjs` & `--selftest` 全绿，且 GitHub PR `ubuntu-latest`（`dash` + `mawk`）云端 CI 绿灯。
  2. **隔离运行态探针与桌面接缝核验**：`claude-magpie.cmd -p` 隔离无头实测正式插件（多轨名片→锁轨→承诺动态变更→`--resume`→`/compact` 零父级泄漏、`off` 总开关、双插件同载零冲突）全过，并核验记录接缝 A（斜杠命令漏参 `block`）与接缝 C（`start_session` `offer` 卡放行）表现。
  3. **独立代码审阅与 Stakeholder 检视**：冻结 SHA 上经 SM diff 复核、单遍只读 `codex exec -s read-only` 异构审阅（审后确认零驻留进程锁工作树）及全新只读 `veteran-user` Stakeholder 审阅，阻塞项清零且新 SHA 云端 CI 复绿。

Gate (What → How): 2026-12-24T00:24:00+08:00 — Master 经 PO 2026-12-24T00:06:35+08:00 全权授权，复读 §1.1 Sprint Goal 后签发进入 How（规划期严守源码与 ProductBacklog.md 0 B 改动）

## 3. How

| Slice | Actionable Plan |
| --- | --- |
| ✓ 1. 主插件 5 事件锁轨钩子与两处内核措辞微调 | 基于 `ideo-monorepo-scrum` 原型重写 `plugins/ideo-scrum/hooks/{hooks.json,commitments.sh}`，彻底剥离 `PROTO_*` 调试落盘与原型头，一次修净 `B-1`（括号外八进制切中文标点）、`B-2`（任意形态内层 `.git` 硬停）、`B-3`（`canon_dir_key` 直探 `pwd -W` 兼容 `env -i` 且不动 `norm_dir`）、`B-4`（`UTF8_CONT` 续字节表）与 `B-5`（空模板双语锁轨回执及抬头明示 `Active Scrum track:` 派工口令）。同步微调 `scrum-kernel/SKILL.md` 与 `ideo-kernel/SKILL.md` 正文中两处根路径措辞（不动 frontmatter `description`，保对 Wiki 零耦合与 DSH 分片契约）。 |
| ✓ 2. RAW-12 原料立项与伴生 Wiki 轨道化同步 | 新建 `raws/12-monorepo-track-isolation.md`（`id: RAW-12`，不刷 `RAW-01..11` `updated_at` 防 `prepare-corpus` 时间倒挂）并按 `ingest -> compile -> lint` 更新 `raws/{README,_log}.md`。联动修订伴生 Wiki `SKILL.md` 与 14 个专题节点（共 15 个 Wiki 文件，按需含 `_index.md`），将查 PBI 号、查冲刺号与收官删夹锚定 `<track>/scrum/`、补齐两类硬切入口与 `start_session` 口令并禁止子轨覆写根 `ScrumBoard.html`，全节点控在 `<= 6,144 B`。 |
| ✓ 3. 中英双语维护与公开文档同构更新 | 成对更新 `docs/maintaining*.md`（修正 `commitments.sh` 5 事件触发与仓外 `.track`/`.fp` 状态说明）、`README*.md`（在 `Claude Code:` 钩子段补入多轨中立名片与单会话锁轨用法）及 `docs/glossary.md`（`commitments hook` 词条）。严格保持中英每节标题层级、列表项数、表格行数、代码块与链接 1:1 全等以通过 `check_docs.py`。 |
| ✓ 4. 常驻跨平台多轨回归并入 check_dsh.mjs 与门禁自检 | 将 ≥36 项多轨确定性与对抗回归（含单根逐字节同构、`.ideo-scrum-tracks` 覆盖与畸形告警、跨 Worktree、`env -i` `pwd -W`、软链内层 `.git` 硬停、中文轨道名 `start_session` 口令、`SubagentStart` 分流、并发先写胜出、驱逐免疫、`off` 裁剪与大仓 `O(depth)` 性能）并入 `scripts/check_dsh.mjs` 以复用 Ubuntu `dash`+`mawk` CI。跑通受控红灯→修绿自证与本地全套确定性校验后记入 `## 4. Increment`，在 `Gate (Increment → Test)` 前硬停手（`## 5. Test` 留空）。 |

- **锁定可写文件白名单（Writable Whitelist，产品改动与 `scrum/` 日志分拆提交）**：
  - 冲刺日志（1）：`scrum/sprint-47-monorepo-track-lock/SprintBacklog.md`
  - L0 主插件（4）：`plugins/ideo-scrum/hooks/hooks.json`、`plugins/ideo-scrum/hooks/commitments.sh`、`plugins/ideo-scrum/skills/scrum-kernel/SKILL.md`、`plugins/ideo-scrum/skills/ideo-kernel/SKILL.md`
  - L1 原料库（3）：`raws/12-monorepo-track-isolation.md`（新建）、`raws/README.md`、`raws/_log.md`
  - 伴生 Wiki（16，按需 +1 `_index.md`）：`plugins/ideo-scrum-wiki/skills/wiki/SKILL.md`、`plugins/ideo-scrum-wiki/skills/wiki/artifacts/{product-log,scrum-workspace,stateless-board,terms-and-templates,commitments-and-dod}.md`、`plugins/ideo-scrum-wiki/skills/wiki/roles/{five-roles,supporter-relay,stakeholder-review,context-protection}.md`、`plugins/ideo-scrum-wiki/skills/wiki/workflows/{sprint-close-and-retro,sprint-setup-and-splitting,ideo-discovery-and-prototypes,stage-gates,team-and-refinement}.md`、`plugins/ideo-scrum-wiki/skills/wiki/architecture/dual-host-architecture.md`（若节点摘要微调需同步目录，含 `plugins/ideo-scrum-wiki/skills/wiki/_index.md`）
  - 公开与维护文档（7）：`docs/maintaining.md`、`docs/maintaining.zh-CN.md`、`README.md`、`README.zh-CN.md`、`docs/glossary.md`、`docs/quick-start.md`、`docs/quick-start.zh-CN.md`（在 `## 1` 补一句多轨仓 `/ideo-scrum:master <path>` 提示，保中英同构）
  - 常驻测试（1）：`scripts/check_dsh.mjs`
- **必保 `0 B` 只读边界（Read-Only Exclusions）**：
  - `scrum/ProductBacklog.md`、`scrum/ScrumBoard.html`
  - `dsh/**`、`package.json`、`cordis.patch.yml`、`.claude-plugin/marketplace.json`、`plugins/*/.claude-plugin/plugin.json`、`CHANGELOG.md`（保持 `0.9.4` 不改号）
  - `plugins/ideo-scrum/{commands,agents,template,board}/**` 及三内核下全部 `modes/`、`methods/`、`references/`、`assets/`、`events/` 子文档；`plugins/ideo-scrum-wiki/hooks/**`
  - `raws/01-*.md`..`raws/11-*.md`、`raws/_schema.md`、`docs/monorepo-scrum-design.md`、`.github/workflows/ci.yml`（直接复用既有 Step `1/7 node --test scripts/check_dsh.mjs`，免改 workflow）
- **关键微决策默认值（Micro-Decision Defaults）**：
  1. **剥离全部原型环境变量**：正式版 `commitments.sh` 移除 `PROTO_HOOK_LOG` 与 `PROTO_ALLOW_THIRD_LANE`，默认固化两类硬切，零未文档化调试后门（若 `## 5. Test` 桌面端接缝 A 实测需调整，再由 Master 签返工白名单）。
  2. **双语锁轨抬头与空模板回执**：中文锁轨首行显式附带跨会话派工键名提示（`当前 Scrum 轨道：<track>（所有 scrum/ 操作均按 <prefix>/ 解析；勿读写其他产品 scrum/ 及仓根 ScrumBoard.html；跨会话 start_session 须带 Active Scrum track: <track>）`），避免首次派工误触 `PreToolUse` `deny`；多轨空模板锁轨按 `ProductBacklog.md` 标题语言（含中文标题输出中文、否则英文）返回双语确认回执。
  3. **最小环境路径归一与内层 `.git` 硬停**：`canon_dir_key` 直接先试 `(cd "$__path" 2>/dev/null && pwd -W 2>/dev/null)`（非空即转小写盘符路径，失败回退 `pwd -P` 保 Linux 大小写敏感），不动 `norm_dir`/`norm_file`；`resolve_git_context` 对软链或不可读内层 `.git` 一律 `return 1` 硬停绝不向上越界。
  4. **Wiki 控字记法**：统一用 `<track>/scrum/`（首处注记单根或锁根 `.` 时即 `scrum/`）替代重复长从句，确保最紧 3 个节点（`ideo-discovery-and-prototypes`、`sprint-close-and-retro`、`scrum-workspace`）修改后均留出充足字节余量。

Gate (How → Increment): 2026-12-24T00:29:00+08:00 — Master 经 PO 2026-12-24T00:06:35+08:00 全权授权，复读 §1.1 Sprint Goal 后签发进入 Increment；锁定 Git 权限：仅限工作树分支 `claude/sprint-47-monorepo-track-lock-4d8881` 本地逐文件 `git add <file>` 提交（产品改动与 `scrum/` 日志分拆提交），严禁 Developer 执行 `git push`、`merge`、`tag` 或改版本号，锁定只读排除清单一律保持 `0 B` 改动，并在 `Gate (Increment → Test)` 前硬停手（`## 5. Test` 留空）

## 4. Increment

- **PO 全权委托书面留痕（`written handover`）**：
  - `2026-12-24T00:03:12+08:00` PO：「签发并走 PR」
  - `2026-12-24T00:03:47+08:00` PO：「现在你来开dev对话，并且新建工作树。」
  - `2026-12-24T00:06:35+08:00` PO：「然后你们共同推进sprint的其他阶段，我全权授权给你，途中你可以调用第二意见帮助你决策，并且你可以使用codex进行review。」（授权范围：Master 全权协同推进 `What → How → Increment → Test` 并推送特性分支开启 GitHub PR 跑云端 CI，合入 `main` / 发版前交 PO 审阅拍板）
- **产品增量落盘汇总（提交 `1bc0c3c`，共 32 个白名单产品文件，零 `scrum/` 混入、只读排除清单 `0 B` 改动）**：
  - **Slice 1（L0 主插件 4 文件）**：升级 `plugins/ideo-scrum/hooks/hooks.json`（注册 `SessionStart`、`UserPromptSubmit`、`PreToolUse` `Skill|mcp__ccd_session__start_session`、`PostToolUse` `Skill`、`SubagentStart` 5 事件）与 `plugins/ideo-scrum/hooks/commitments.sh`（纯 LF、剥离全部原型调试开关、零 `wiki`/`rules-layer` 反向耦合、保留末两行契约与 Sprint 44 `detect_transcript_role` 原装实现）；一次修净 `B-1`（`LC_ALL=C awk` 字符类零 UTF-8 多字节，括号外八进制切中文标点并支持中文/含空格轨道名 `Active Scrum track:`）、`B-2`（`resolve_git_context` 与 `find_root_set` 对符号链接/畸形内层 `.git` 一律硬停）、`B-3`（`canon_dir_key` 直探 `pwd -W` 兼容最小白名单环境并无感回退 `pwd -P`，不动 `norm_dir`）、`B-4`（64 字节 `UTF8_CONT` 表截断多字节名片零半字符）与 `B-5`（空模板按标题语言中英双语锁轨回执、锁轨抬头明示 `Active Scrum track: <track>`）。微调 `scrum-kernel/SKILL.md` 与 `ideo-kernel/SKILL.md` 正文两处根路径措辞（`0 B` frontmatter 改动）。
  - **Slice 2（L1 原料库 3 文件 + 伴生 Wiki 17 文件）**：新建 `raws/12-monorepo-track-isolation.md`（`id: RAW-12`，`RAW-01..11` 保持 `0 B` 防 `prepare-corpus` 时间倒挂），按 `ingest -> compile -> lint` 更新 `raws/{README,_log}.md`，同步伴生 Wiki `SKILL.md`、`_index.md` 与 15 个专题节点（全 27 个 Wiki `.md` 纯 LF 且 `<= 6,144 B`，最高 `artifacts/commitments-and-dod.md` `5,866 B`；`SKILL.md` `4,421 B` 单分片）。
  - **Slice 3（双语文档 7 文件）**：成对同构更新 `docs/maintaining{,.zh-CN}.md`、`README{,.zh-CN}.md`（首行版本 `0.9.4` `0 B` 改动）、`docs/quick-start{,.zh-CN}.md` 与 `docs/glossary.md`（`commitments hook` 词条）。
  - **Slice 4（常驻回归 1 文件）**：在 `scripts/check_dsh.mjs` 新增 `Sprint 47 (PBI-135)` 套件共 **39 项**跨平台子测试（`S47-01`–`S47-39`，全部临时仓/工作树建于系统临时目录并在 `t.after` 清理，同时兼容 Windows `core.autocrlf` 检出与 Ubuntu `dash`+`mawk`）。
- **开发者施工自检（Developer Selftest on `1bc0c3c`，非正式 `## 5. Test` 验收）**：
  - 受控红灯→修绿自证：向 `commitments.sh` 临时植入 3 类缺陷（残留调试环境变量、移除内层 `.git` 硬停、绕过 `start_session` 轨道口令校验），实测 `S47-01`、`S47-27`、`S47-36`、`S47-37` 立即亮红灯（`RED_EXIT_CODE=1`），逐字节恢复后重跑全套 `node --test scripts/check_dsh.mjs` **54/54 全绿**。
  - `python -X utf8 -I scripts/wiki_lint.py check`（`ok: true`, `topic_nodes: 25`, 10 项图指标全 `0`, `errors: []`）、`--selftest`（`105` cases `PASSED`）及仓外临时目录 `prepare-corpus`（`12/12` 篇 L1 原料导出零时间倒挂，临时目录已删净）。
  - `python -X utf8 -I scripts/check_docs.py`（`235` 处链接、`0` 报错）与 `--selftest`（`19` cases `ok`）；`python -X utf8 -I scripts/board_check/check.py selftest`（`176` cases `ok`）；`node scripts/check_pack.mjs`（`ok: true`, `111` entries, 零 `raws/`/`scrum/`/`hooks/` 泄漏）与 `--selftest`（`27` cases `ok`）。
  - `claude plugin validate --strict`：`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki` 与 `.` **3/3 Validation passed**；全量 diff 白名单核对 `33/33` 精确命中（32 产品文件 + 1 冲刺日志）、只读排除清单 `0 B` 改动、脱敏与本机路径扫描 `0` 命中。
- **有界 Test 返工落盘与开发者复检（Bounded Test Remediation `R-01`–`R-14`，产品提交 `817a038`，`## 5. Test` 保持完全留空 untouched）**：
  - **白名单增补批准记录**：经 Master 正式书面批准，将 `plugins/ideo-scrum-wiki/skills/wiki/roles/second-opinion.md`（`+1` 文件，全分支累计 33 个白名单产品文件 + `SprintBacklog.md`，其余只读排除清单仍保持 `0 B` 改动）纳入可写白名单。
  - **钩子安全与交互收口（`R-01`–`R-12`，`commitments.sh`）**：`create_track_lock_once` 改为同目录完整 3 行临时文件 `.tmp.track.$$` + `ln` 硬链接原子发布（无硬链接文件系统回退 `set -C`）并强制 `read_track_lock` 校验 3 字段完整非空，`lrc == 2` 竞争分支与 `render_commitments_for_track` 入口对空/损毁锁一律 fail-closed（`R-01`）；`resolve_live_repo` 优先采用非空实存钩子 JSON `$hook_cwd`，且 `SessionStart`/`UserPromptSubmit` 在非 Git 回退前先核 `read_track_lock` 阻止已锁 Git 会话落回非 Git 或坏 `.git` 根（`R-02`）；收拢 4 处隐式 `mode=single` 建锁至 `persist_single_root_lock` 统一校验 `lrc=1/2`（`R-03`）；`depth == 5` 仍含未探查非排除子目录或遇不可读子树置 `scan_complete=0` 并对 0 浅层产品入口给出 `.ideo-scrum-tracks` 指引（`R-04`）；区分 `manifest_state=absent|valid|invalid` 封堵软链/空白/全无效 `.ideo-scrum-tracks`（`R-05`）；全链路硬停 `<track>/scrum/.git` 与 `sprint-*/.git`（`R-06`）；未锁 `PostToolUse(Skill)` 目标非根轨道消失时显式报错写 `.fp` 去重并保持未锁态，绝不偷锁根 `.`（`R-07`）；统一已锁 `PreToolUse`/`PostToolUse` 验活与 `.fp` 去重（保留空 `offer` 与无斜杠角色前缀的 `Active Scrum track: none` 放行，`R-08`）；`mode=single`（主会话与子代理同守）放行自然语言 `args`、`mode=multi` 已锁改为 $O(\text{depth})$ 零全量 BFS 最长前缀匹配（放行 `看下Why/What`、`CI/CD挂了`、`/compact刚跑完`、`Q: 待办`，精准拦截含空格兄弟轨 `packages/Product A`，`R-09`）；`extract_active_track_directives` 兼容 Markdown `**`/`*`/`_` 包裹、非单点句末 `.`、括号说明及中文连写分隔游标推进，并在 `PreToolUse(start_session)` 拦截子 `prompt` 首行裸角色命令防子会话第 0 轮自锁（`R-10`）；统一改用无区间可移植正则 `/^ ? ? ?##?#?#?#?#?[ \t]+/` 且名片解析读完首表或遇后续标题即停、整值合并裁剪多行 `" \noff "` 并在建锁时 `prune_ext`（`R-11`）；含空格示例自动加引号、支持未锁斜杠命令按已发现轨道最长前缀匹配未加引号含空格路径、对仓内实存未初始化目录提示先建 `<path>/scrum/ProductBacklog.md`、名片尾注补防猜轨提示，且 `SubagentStart` 额外跳过 `first-time-*`、`*stranger*`、`*reader*`（`R-12`）。
  - **内核、`RAW-12`、伴生 Wiki 与双语文档对齐（`R-13`）**：修正 `ideo-kernel/SKILL.md:22` 为活跃产品 `scrum/` 下的 `ideo-<suffix>/IdeoBacklog.md`；在 `RAW-12`、`raws/_log.md`、`product-log.md`、`sprint-setup-and-splitting.md` 给 Git 路径补齐双引号并明确冲刺号 `NN` 按本轨独立递增及子轨 `<suffix>` 含子产品短名建议；补齐 `context-protection.md`、`scrum-workspace.md`、`sprint-close-and-retro.md`、`roles/second-opinion.md` 的 `<track>/` 前缀，泛化 `stakeholder-review.md` 与 `context-protection.md` 中外部独立顾问子代理表述，还原 `stateless-board.md:23` `and` 连词，同步 `commitments-and-dod.md`（全 27 个 Wiki `.md` 纯 LF 且 `<= 5,920 B <= 6,144 B`）；对齐 `README*.md`、`docs/quick-start*.md`、`docs/maintaining*.md`（补 2 行 `.ideo-scrum-tracks` 示例与畸形项行为）及 `docs/glossary.md` 名片分隔符 `path｜Product`。
  - **回归强化与门禁复检（`R-14`，取证于产品提交 `817a038`）**：强化 `S47-02/09/16/22/23/26/27/34/35/38/39` 并新增 `S47-40`–`S47-50`（`Sprint 47` 扩至 50 项主子测试 + 3 项软链子测试）；受控植入缺陷实测 `S47-22`、`S47-40`、`S47-48` 亮红灯（`RED_EXIT_CODE=1`），逐字节恢复后重跑全套 `node --test scripts/check_dsh.mjs` **68/68 全绿**（`0` 失败、`0` 跳过）；`wiki_lint.py check`（`ok: true`）、`--selftest`（`105` cases `PASSED`）、仓外临时目录 `prepare-corpus`（`12/12` RAW 零时间倒挂）、`check_docs.py`（`235` links, `0` errors）& `--selftest`（`19` cases `ok`）、`board_check/check.py selftest`（`176` cases `ok`）、`check_pack.mjs`（`111` entries）& `--selftest`（`27` cases `ok`）、`claude plugin validate --strict` 三目标 **3/3 Validation passed**；全分支对 `main` 核实 `34/34` 白名单命中、只读排除清单 `0 B` 改动、脱敏与本机路径扫描 `0` 命中。
- **微型增量收口（`R-15a`–`R-15d`，产品提交 `8f7c2df`，`## 5. Test` 保持完全留空 untouched）**：
  - `commitments.sh`：`read_track_lock` 改用 `touch -c` 并对磁盘实存但校验失败的 `.track` 置 `track_lock_corrupt=1` 在全 5 事件（含非 Git 回退前）一律 fail-closed，`create_track_lock_once` 无硬链接回退改用同目录 `mkdir .lck` + 已写满临时文件 `mv -f` 原子重命名（`R-15a`）；非 Git `find_root_set` 遇内层 `scrum/.git` 硬停（`R-15b`）；`PreToolUse(Skill)` 写入并在 `/clear` 与 `PostToolUse` 消费清理 `$session.pending` 待锁标记且兼容单段 Unicode 目录名，防中文单段轨道（如 `产品甲`）在 `PreToolUse`→`PostToolUse` 间消失误锁根 `.`（`R-15c`）；`persist_single_root_lock` `lrc == 2` 同步核 `mode=single`、`extract_active_track_directives` 对空值输出 `<EMPTY>` 哨兵防前序合法口令掩盖尾随空口令、`write_fp_file` 统一裁剪 `.fp <= 200`、`SessionStart` 在 `n_tracks == 0 && scan_complete == 0` 同步输出清单指引（`R-15d`）。
  - `docs/maintaining{,.zh-CN}.md` `.ideo-scrum-tracks` 示例补入含空格轨道行；`scripts/check_dsh.mjs` 新增 `S47-51` 覆盖 `R-15a..d`，取证于 `8f7c2df` 重跑 `check_dsh.mjs` **69/69 全绿**、`check_docs.py` & `--selftest`（`235` links / `19` cases）、`wiki_lint.py check` & `--selftest`（`105` cases）、`check_pack.mjs` & `--selftest`（`111` entries / `27` cases）、`claude plugin validate --strict` **3/3 PASS**。

Gate (Increment → Test): 2026-12-24T01:09:30+08:00 — Master 经 PO 2026-12-24T00:06:35+08:00 全权授权，核实 ## 5. Test 留空与只读排除清单 0 B 改动并复读 §1.1 Sprint Goal 后签发进入独立 ## 5. Test（冻结被审产品提交 1bc0c3c）

## 5. Test

> 非构建者独立验收主持：Scrum Master（主检出 `main`，工作树 Developer 全程 `idle` 冻结）。初审冻结产品 SHA 为 `1bc0c3c`（日志 `ee709dc`），经两轮有界定修 `R-01`–`R-14`（`817a038`）与 `R-15`（`8f7c2df`）后，终态产品证据绑定于 **`8f7c2df`**（其中 `hooks.json`、两份 L0 `SKILL.md` frontmatter、`RAW-12` 主体与 `package.json` 自 `1bc0c3c`/`817a038` 至 `8f7c2df` 零改动沿用；所有原始测试流与审阅报告均留存仓外 `%TEMP%\s47-test-20261224\`）。

### 5.1 台账一：`Output Done` 与 `AC-1`–`AC-4` 核验台账（绑定产品终态 SHA `8f7c2df`）

| 检验维度 | 执行者 / 运行时模型读回 | 结果与关键证据（SHA `8f7c2df`） |
| --- | --- | --- |
| **常驻确定性与对抗回归** | Master 独立执行 `node --test scripts/check_dsh.mjs` | **PASS（69/69，0 失败、0 跳过，178.6s）**：既有 14 项双端同构契约 + 新增 `S47-01`–`S47-51` 全绿（覆盖单根含末尾 LF 原始字节零差异、原子 `ln`/`mkdir+mv` `.track` 发布与损毁锁 fail-closed、`$hook_cwd` 优先、6 层深度 `scan_complete=0`、畸形/软链 `.ideo-scrum-tracks` 拒入、内层与 `scrum/.git` 硬停、单段中文轨 `.pending` 防锁根、单根自然语言 `args` 放行、已锁免参含 `/` 放行与含空格兄弟轨拦截、`start_session` Markdown 加粗/句末 `.`/括号/连写中文冲突/首行裸命令防自锁、无区间 `mawk` 1..3 空格缩进标题防名片泄密、多行 `" \noff \t"` 总开关及 1000+ 目录 $O(\text{depth})$ `< 1.2s`）。 |
| **插件清单与钩子结构校验** | `plugin-dev:plugin-validator`（`ee709dc`，读回 `mythos-magpie-1379853576[1m]` / Gemini Helium High）+ Master 在 `8f7c2df` 复跑 | **PASS（3/3 exit 0，0 告警）**：`claude plugin validate --strict` 在 `plugins/ideo-scrum`（5 hooks / 3 skills / 3 commands / 1 agent）、`plugins/ideo-scrum-wiki`（2 hooks / 1 skill）与市场根 `.` 全部 `Validation passed`；`commitments.sh` 纯 LF、`sh -n` 0 报错、0 `find`、0 `LC_ALL=C` 括号内非 ASCII 字节，两份 L0 `SKILL.md` description 长度（`935` / `894` `<= 1024`）`0 B` 改动。 |
| **Wiki 图谱、双语文档、看板与打包脱敏** | Master 独立执行 | **PASS**：`wiki_lint.py check`（`ok: true`，25 专题节点 + `SKILL.md` + `_index.md` 共 27 文件纯 LF 且 `<= 5,920 B <= 6,144 B`，10 项图指标全 `0`）、`--selftest`（`105` cases PASS）、仓外 `prepare-corpus`（`12/12` RAW `as-of` 零时间倒挂）；`check_docs.py`（`235` links, `0` errors）& `--selftest`（`19` cases）；`board_check/check.py selftest`（`176` cases）；`check_pack.mjs`（`111` entries，零 `raws/`/`scrum/`/`hooks/` 泄漏）& `--selftest`（`27` cases）；`origin/main..HEAD` 白名单 `34/34` 精确命中，只读排除清单 `0 B` 改动，凭据与本机路径扫描 `0` 命中。 |
| **异构只读代码审阅（Codex）** | `codex exec -s read-only --ephemeral`（读回 `gpt-6.3-astra`, `effort: max`）+ Master 逐行亲审 `817a038..8f7c2df` | **PASS（全部阻塞项清零，0 驻留锁目录进程）**：首轮于 `1bc0c3c` 检出 `B01`–`B14` 与 `N01`–`N06`；二轮于 `817a038` 确认 11/14 闭环并指出 3 处微型残余边界（无硬链接回退写窗口与 `touch -c`、非 Git `find_root_set` `scrum/.git` 边界、单段中文目录消失防锁根）；经 `R-15`（`8f7c2df`）逐项修净并由 Master 逐行核对 diff 与 `S47-51` 通过。 |
| **Stakeholder 顺手度盲审** | 全新只读 `veteran-user`（`ee709dc`，`opus` / 读回 `mythos-magpie-3115306916[1m]` / Gemini Carbon High, `effort: xhigh`） | **PASS（5 项必修 `M-1`–`M-5` + 5 项体验优化 `#1`–`#5` 全部采纳落地）**：单根 `Skill(args)` 自然语言放行、已锁 `/ideo-scrum:developer 看下Why/What` 放行、`start_session` Markdown 加粗/句末 `.`/括号/首行裸命令防自锁、含空格示例加引号与未初始化子目录提示、多轨冲刺号本轨独立递增与 `<suffix>` 子产品短名防撞、名片防猜轨尾注、`$hook_cwd` 优先、`SubagentStart` 跳过 `first-time-*`/`*stranger*`/`*reader*`、伴生 Wiki 泛化外部独立顾问自足表述均已在 `8f7c2df` 落盘。 |
| **隔离真机无头运行态探针** | `claude-magpie.cmd -p --include-hook-events` 串行并发=1（读回 `opencode-go/deepseek-v4.1-flash[1m]`，禁全部文件/壳工具） | **PASS（3/3 全绿）**：① **`LP-01`**：正式双插件同载下开场仅出 3 产品中立名片（含带引号 `"packages/Product A"` 示例，0 Goal/DoD、0 `.track`）→ `/ideo-scrum:master plugins/sensor` 锁子轨 → 同步改写传感器 Sprint Goal 为 `V2_LIVE` 与根日志为 `ROOT_MUTATED_BLEED` 后敲 `/ideo-scrum:developer 看下Why/What...` 免参换角色平滑刷新 `V2_LIVE` → 真实 `/compact` 原地重灌 `V2_LIVE` + `active role` 提醒，全 5 轮根哨兵 `0` 泄漏；② **`LP-02`**：未锁 `/ideo-scrum:master 开始规划` 在 `UserPromptSubmit` 以 `num_turns=0` 干净拦回并列候选（0 `.track`），普通单根仓 `Skill(skill="ideo-scrum:master", args="继续推进单根项目")` 零误拦且建 `mode=single` 锁；③ **`LP-03`**：含换行 `" \noff \t"` 静默全部名片/护栏/锁文件，且桌面真实 `start_session` `offer` 卡与 Markdown 加粗+句号口令 `0 B` 放行、子 `prompt` 首行裸 `/ideo-scrum:developer` 精准拒入防自锁。 |
| **`AC-1`–`AC-4` 逐条判定** | Scrum Master 综合裁定 | **`AC-1` PASS · `AC-2` PASS · `AC-3` PASS · `AC-4` PASS**（云端 Ubuntu `dash`+`mawk` CI 由本分支 GitHub PR 实机联动验绿）。 |

### 5.2 台账二：`Outcome Done` 价值信号台账（独立于 `Output Done`）

| `§1.3` Outcome Done 护栏 | 当前观测状态 | 证据与边界说明 |
| --- | --- | --- |
| 角色守规约、少靠口述 | `not yet observed`（长周期日常；形成性信号已正验） | `LP-01`/`LP-02` 与 `veteran-user` 审阅已验证开场防猜轨、单根零打扰、多轨锁后跨包不串轨；跨真实多项目多周自然使用信号留待合入后观测，不阻塞本门禁。 |
| 压缩重开与换端可续接 | **已观测（CC 侧实证通过）** | `LP-01` 真机 `--resume` 与 `/compact` 实测在禁用一切文件读取工具下仅凭钩子即完整接稳子轨最新冲刺目标与活跃角色，零父级污染（DSH 多轨按范围暂缓）。 |
| IDEO 先发散、助拍板 | 前置探索已观测 | 前置 `ideo-monorepo-scrum` 已完成发散、双路第二意见与原型实证并沉淀 `docs/monorepo-scrum-design.md`；本期按定版规格交付。 |
| 凭公开文档可走通首冲刺 | `not yet observed`（外部新用户；文档自洽已验） | 中英 `README*`、`quick-start*`、`maintaining*`、`glossary.md` 已补齐单根/多轨/单非根子包、`.ideo-scrum-tracks` 与单轨看板边界（`235` 链全绿）。 |

### 5.3 台账三：`§1.2 Risk & Fear Questions` 逐问回填

| `§1.2` 风险 | 结论 | 验证证据 |
| --- | --- | --- |
| 桌面端两处未验接缝体验卡手 | **Yes** | 接缝 A 已由 `LP-02a` 真机 `claude-magpie.cmd -p` 验证 `UserPromptSubmit` `block` 在 `num_turns=0` 干净返回带引号示例与可选轨道且零脏锁（纯桌面 `/` 菜单弹窗视觉可由 PO 审 PR 后顺手目测）；接缝 C 已由 `LP-03b` 按本机桌面 `mcp__ccd_session__start_session` 真实 schema 验证仅传 `{initiation: "offer", title}` 时 `0 B` 无感放行，同时放行 Markdown 加粗/句末句号口令并拦截子会话第 0 轮裸角色命令自锁。 |
| 双端 POSIX sh 与契约失配 | **Yes**（本机已验 + PR 云端 Ubuntu CI 终验） | 已消除 ERE `{1,6}` 区间正则、有符号字节比较与 `LC_ALL=C` 括号内多字节字符，`canon_dir_key` 在最小白名单环境直探 `pwd -W` 并在 Linux `dash` 无感回退 `pwd -P`；本机 Windows Git Bash `check_dsh.mjs` `69/69`（含 `S47-02` 单根原始字节零差异）全绿，并随本分支 PR 触发 GitHub Actions `ubuntu-latest`（`dash` + `mawk`）云端 CI 校验。 |
| 旧字面路径指引致子轨串号误删 | **Yes** | L0 两处正文、新增 `RAW-12` 及伴生 Wiki 18 个文件（含双引号 `"<track>/scrum/..."`、冲刺号 `NN` 按本轨独立递增与子轨 `<suffix>` 短名防撞、收官仅删本轨活跃夹、禁子轨覆写根看板）全部同步；27 个 Wiki 文件均 `<= 5,920 B <= 6,144 B`，`prepare-corpus` `12/12` 零时间倒挂，`wiki_lint.py` 0 报错。 |
| 原型资产残留或破双插件零耦合 | **Yes** | `PROTO_*` 调试开关与原型头清零，`scrum/ideo-monorepo-scrum/` 留于独立分支未入本分支，主插件 `0` `rulesLeakRe` 反向引用，`check_pack.mjs` 确认 111 项发布清单零 `raws/`/`scrum/`/`hooks/` 测试混入。 |

Gate (Test → Close): Pending（待 PO 审阅 GitHub PR 与云端 Ubuntu CI 绿灯后签发，再执行合入 main 与 Review/Retro 收官）
