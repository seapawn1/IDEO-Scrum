# PR、CI/CD、DoD、`AGENTS.md` 与项目记忆的联系与区别

> 写作日期：2026-12-23（UTC+8） · 定位：面向「单人 PO + AI 协同（IDEO-Scrum）」的常查参考，厘清 GitHub PR / CI / CD 与 Scrum 各工件、指令文件及项目记忆的职责边界。

## 1. 一图看穿全链路

```mermaid
flowchart TD
    PB["ProductBacklog.md<br/>Product Goal + 极薄 DoD（Outcome / Output）"]
    AG["AGENTS.md<br/>每轮在场的施工手册、命令与硬禁令"]
    MEM["项目记忆（Auto Memory）<br/>按需召回的跨期教训、负结果与真值"]

    INC["4. Increment<br/>Dev 在分支/worktree 边写边本地自测 + 本地 commit"]
    PR["交卷开 PR（经 PO 授权 push 分支）"]
    CI["CI（.github/workflows/ci.yml）<br/>干净云端自动跑确定性校验与回归"]
    TEST["5. Test（独立验收）<br/>云端 CI 绿灯 + 非构建者审 Diff + 必要实机探针 / PO 试用"]
    REV["Review（收官评审）<br/>PO 拍板合入 main + 删头分支 + 刷新 ProductBacklog"]
    CD["CD（按需：release.yml）<br/>推 tag 后自动打包、建 GitHub Release / 发包"]
    OUT["Outcome Done<br/>发出去后 PO / 用户真实使用产生的价值反馈"]
    RET["Retrospective（口头回顾）<br/>四级改进：Memory / 升进 CI / 调 DoD / 极少精修 AGENTS.md"]

    PB --> INC
    AG -. "施工约束" .-> INC
    MEM -. "避坑参考" .-> INC
    INC --> PR --> CI --> TEST
    TEST -- "没过：原分支修完再 push，同一 PR 自动重跑" --> INC
    TEST -- "Gate (Test -> Close)" --> REV
    REV -. "发版时才触发" .-> CD --> OUT
    REV --> OUT
    REV --> RET
    RET -.-> MEM & CI & PB & AG
```

---

## 2. 六件套职责总表（什么放哪，不再互抄）

| 载体 | 核心职责 | 面向对象 | 加载 / 触发时机 | 变更频次 |
| --- | --- | --- | --- | --- |
| **`AGENTS.md`** | **施工手册 & 厂区禁令**：常用命令、目录地图、每轮必守边界 | 干活的 AI | **每轮无条件加载**（永久上下文税） | 极低（须 PO 点头） |
| **`.github/workflows/ci.yml`（CI）** | **自动安检门**：在干净云端环境强制跑测试与静态护栏 | GitHub Runner / 审阅者 | 每次开 PR / push `main` 自动跑 | 低（漏网坑补进脚本） |
| **`release.yml`（CD，按需）** | **自动装车发货**：打包、建 Release、发布到包源或上线 | 发布流水线 | 仅显式推送发版 tag（如 `v1.0.0`）时 | 极低（自用仓可不配） |
| **`ProductBacklog.md §1.3`（DoD）** | **出厂合格证**：单产品级的 `Output Done`（压薄 2–3 行）+ `Outcome Done` | PO、Stakeholder、验货人 | 钩子抽薄锚点注入；验收/评审对照 | 低（Retro 校准） |
| **项目记忆（Auto Memory）** | **情境经验库**：跨期教训、踩坑、负结果、阶段真值 | 新开 AI 会话 | 仅索引常驻，命中情境再按需读取 | 中（Retro 按条沉淀） |
| **`SprintBacklog.md`** | **单次交付账本**：Goal、风险验证、Map/AC、3 列 How、Test 证据 | 当期 SM / Dev / PO | 冲刺期间活跃，收官即删活跃夹 | 高（仅冲刺内存在） |

---

## 3. 最容易混淆的 5 组概念

### 3.1 本地验证 vs PR CI

| 维度 | 本地验证（工作区 / 特性分支） | PR + CI（合入 `main` 的无菌安检门） |
| --- | --- | --- |
| **范围** | 边写边测，常只跑改动模块图快 | 强制跑全仓确定性回归；且 `pull_request` 默认检出**分支 + 最新 `main` 的预合并快照**（`refs/pull/<n>/merge`） |
| **环境** | 本机：带着全局依赖、未 `git add` 文件、大小写不敏感文件系统等“隐形拐杖” | 每次现开现毁的**全新干净云端机器**，只认真正提交进 Git 的文件，专抓“在我电脑上明明能跑” |
| **额度与门禁** | 本机零费用，靠自觉跑 | **公开仓无限免费且免费支持 Branch Protection 锁红灯**；私有仓 GitHub Free 送 **2,000 分钟/月**（Linux `1×`、Windows `2×`、macOS `10×`），Free 私有仓不支持分支保护 |

### 3.2 Worktree vs Branch vs PR

- **Worktree（工作树）**：本机硬盘上的独立工作目录（施工隔离间）。
- **Branch（分支）**：Git 的独立改动提交线。
- **PR（Pull Request）**：把分支推到 GitHub 后，向 `main` 递交的合入申请 + CI 检查 + Diff 审阅界面。
- **关系**：实操常 1 个 worktree 绑 1 条 branch 对应 1 个 PR，但不强绑——不开 worktree 直接切分支也能发 PR；本地 worktree 直接 `git merge` 回 `main` 则未经过 PR 闸门。

### 3.3 拆小 PR vs DoD

- **拆成多个小 PR** ≠ DoD；它对应 Scrum **Refinement 拆细 PBI** 与 IDEO-Scrum **`## 3. How` 的 Slice / 小步 Increment**（是要交付的**“货”**）。
- **CI 绿灯 + 审阅门槛** = **Definition of Output Done 的机械化落地**（是每批货的**“出厂质检标准”**）。
- **注意边界**：单凭“小 PR + CI 绿灯 + 合并”不自动等于 Increment——按 SGEP 原典，只有满足**完整的** Output Done、可用并与既有成果集成，合并结果才是 Increment。

### 3.4 CI vs CD vs Outcome Done

| 环节 | 干什么 | 典型示例 |
| --- | --- | --- |
| **CI** | 自动质检（`Output Done` 的机械部分） | 每次 PR 自动跑 `check_dsh.mjs`、`wiki_lint.py`、`check_docs.py`、算法单测与样本回归 |
| **Output Done 剩余项** | 云端测不了的出厂品质 | 本地真实宿主（CC / DSH）挂载跑通、UI 视觉对比度正常、说明与实物一致 |
| **CD（Release）** | 把合格的 Output 打包发给用户（**只是触发 Outcome 的前提，不是 Outcome 本身**） | 推 `v1.0.0` tag 后自动建 GitHub Release 挂 `.tgz`、发布到 npm 或自动部署演示页 |
| **Outcome Done** | 发出去后，**真实用户或 PO 用上是否产生价值** | 日常顺手少口述、陌生人凭文档走通首冲刺、核心指标切实提升 |

### 3.5 PR Review（`## 5. Test`）vs Sprint Review vs Sprint Retrospective

| 环节 | 核心问题 | 面向对象与职责 |
| --- | --- | --- |
| **`## 5. Test`（含 PR CI + 独立审 Diff）** | **这批货做对没？** | 验代码正确性、防 AI 改松或删减测试断言、补跑本地实机探针与风险问题（**Code Reviewer 不等同 `stakeholder` 用户体验挑刺**） |
| **Sprint Review（评审）** | **这批货值不值？下一步干嘛？** | 对着真实增量验价值与 Product Goal、合入主干、调整 `ProductBacklog.md`（**向前看，不是回顾总结**） |
| **Sprint Retrospective（回顾）** | **以后怎么把活干得更好？** | 改**人和 AI 共同的协作方式、流程、工具与质量线** |

---

## 4. DoD 的四层拆解与 `AGENTS.md` 边界

按 SGEP 原典，**Definition of Output Done** 是单产品级的整体出厂质量承诺（不同于单条 PBI 的专属 `Acceptance Criteria`），拆分与归属如下：

| Output Done 层次 | 具体内容 | 由谁核验 |
| --- | --- | --- |
| **1. 技术标准（可机械化）** | 单测/回归、lint、打包、死链/密钥/硬编码扫描 | **GitHub CI 全自动**（主力防线） |
| **2. 技术标准（需语义判断）** | 架构边界、逻辑缺陷、**测试 Diff 是否偷弱断言** | **全新独立 Code Reviewer**（绝不自审） |
| **3. 产品质量（Product Qualities）** | 本地真实 CLI/宿主实机端到端跑通、UI 视觉、体验顺手度 | **实机探针 / E2E 脚本 + `stakeholder` / PO 真用** |
| **4. 交付齐备与合规** | 文档与实物同步、开源协议与署名、账面同步、零泄密 | **机械项进 CI + 语义项归 SM / 审阅者** |

> **为什么不把 DoD 删掉、也不把 `ProductBacklog.md` 全文写进 `AGENTS.md`？**
> 1. **同源但不同层**：单人 + AI 时代，技术底线确实与 `AGENTS.md` 高度重合，但 `AGENTS.md` 管施工过程（每轮全量加载、永久上下文税），`DoD` 管产品出厂与 Outcome 价值（单产品级、由承诺钩子抽薄锚点注入）。
> 2. **防四重反优化**：把动态 `ProductBacklog.md` 塞进静态 `AGENTS.md` 会带来永久上下文税、高频改 PBI 打碎 Prompt Cache、多 worktree 合并撞车并击穿 `AGENTS.md` 修改门禁。
> 3. **零重复写法**：`AGENTS.md` 只放命令与施工禁令 → `ci.yml` 扛机械检查 → `§1.3 Output Done` 压成 2–3 行出厂总纲（裸 Scrum 无 Wiki 保护时，可在 `§1.3` 加 1 句“经非作者独立审阅”，但**不写死厂商模型名**）。

---

## 5. Solo PO + AI 的 PR 实战速查

### 5.1 什么时候开 PR、1 PR 还是多 PR？

- **开 PR 精确时机**：Dev 在 `## 4. Increment` 本地边写边测全绿、准备「交卷」进入 `## 5. Test` 时；若 CI 或审阅查出问题，Dev 在**原分支修完再 `git push`**，同一个 PR 会自动刷新 diff 并重跑 CI，无需关闭重开。
- **默认 `1 Sprint = 1 PR`**：每片 Slice 做完随时本地 `git commit`；只有大改造拆出的多片**各自独立可用**且合在一起 diff 过大难审时，才拆多 PR（或拆多个先后衔接的迷你 Sprint）。

### 5.2 GitHub 三种合并按钮区别

| 按钮 | 效果 | 适用场景 |
| --- | --- | --- |
| **`Create a merge commit`** | 保留分支提交并新建一个双父汇合点；**先在本地把分支压成 1 条干净提交再用此项**，既有干净历史又保留清晰合并节点 | 希望保留清晰合并节点的项目 |
| **`Squash and merge`** | 自动把分支全部提交压成 `main` 上 1 条普通线性提交（无分叉） | 追求极简线性历史 |
| **`Rebase and merge`** | 不压缩也不建汇合点，原样逐条接到 `main` 后 | 需要保留分支上每条细碎提交 |

### 5.3 权限分工、可见性与邮件提醒

- **角色分工**：Dev 在 worktree 施工自测、绝不自审绝不合并；`git push` / 开 PR / 合并属对外动作，**默认须 PO 逐项明文授权**（PO 明确放行后，Master 可在授权范围内代执行；日常推荐合入 `main` 由 PO 亲手点作为最后一道安全阀）。
- **分支可见性**：公开仓推分支全网可见（推送前必扫私人路径与密钥）；私有仓仅本人/协作者可见；公开仓的 Fork 默认同样公开。
- **邮件通知**：GitHub 默认**不通知本人账号触发的操作**（自己开 PR / Merge 不发邮件）；常见只会在 **CI 跑失败** 或 **他人/外部 Bot 互动** 时发邮件，可在 GitHub `Settings → Notifications → Actions` 随时关闭。

---

## 6. Retro 四级改进落盘顺序（含 E2E 与规则断舍离）

| 优先级 / 场景 | 落盘去向 | 原则 |
| --- | --- | --- |
| **1. 踩坑教训、负结果、节奏反思** | **项目记忆（Auto Memory）** | 默认主力出口，按条记、PO 未挑不写 |
| **2. 漏网的重复性技术坑** | **CI / 校验脚本 / 最小 E2E 脚本** | **最治本**：高频主干与真 bug 用 E2E 脚本模拟真实入口防回归；强依赖复杂 GUI / 主观手感的不硬写脚本，留给 PO 真用 1 分钟 |
| **3. 全产品出厂合格线变化** | **`DoD`（`ProductBacklog.md §1.3`）** | 仅通用质量或价值底线变严/校准时改 |
| **4. 每轮必在场的硬禁令 / 入口命令** | **`AGENTS.md`** | 门槛最高、最低频，须 PO 点头 |

> **定期反过拟合体检**：伴生规则层（如 `ideo-scrum-wiki`）应定期关闭裸跑纯原典做对照实验——关掉后 AI 照样做得好甚至更灵活的条文果断裁撤，只保留关掉后 AI 确实会违背个人硬边界的少数核心条文。
