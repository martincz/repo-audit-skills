<div align="center">

# repo-audit-skills

**给你的 AI 编程助手装上「只读工程审计」与「面向用户的审稿合规」双引擎**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Agent Skills Spec](https://img.shields.io/badge/Spec-agentskills.io-10B981.svg)](https://agentskills.io)
[![Skills](https://img.shields.io/badge/Skills-repo--audit%20%7C%20copy--review-6366F1.svg)](#两套技能一览)

适用于 **OpenAI Codex · Claude Code · Gemini CLI · Antigravity · Cursor** 等主流 AI 编程助手

**简体中文** · [English](i18n/README.en.md) · [Español](i18n/README.es.md) · [Français](i18n/README.fr.md) · [Русский](i18n/README.ru.md) · [العربية](i18n/README.ar.md)

[快速开始](#快速开始) · [两套技能一览](#两套技能一览) · [典型调用](#典型调用示例) · [推荐节奏](#推荐执行顺序与日常用法) · [内置脚本](#内置只读辅助脚本repo-audit)

</div>

---

## 为什么需要它？

**直接让 AI“帮我审一下项目”或“改一下页面文案”时，常见困扰：**
- **误改文件**：审查过程中顺手把业务代码或原文改乱，难以分批核对与回滚；
- **抓小放大**：泛泛而谈挑一堆无关紧要的风格毛病，却漏掉越权、慢 SQL、小文件碎片、踩线文案等真正高危问题；
- **满嘴黑话**：写出来的 `README.md` 和产品页像内部架构说明或 AI 套话，普通用户或客户看不懂，甚至误触虚假宣传或行业合规红线；
- **上下文臃肿**：把所有规则一次性塞进上下文，既费 Token 又容易互相冲突。

**用上 `repo-audit-skills` 之后：**
- **两套独立技能，按需单装或全装**：[`repo-audit`](skills/repo-audit/SKILL.md) 管代码体检、重构蓝图与工程规范，[`copy-review`](skills/copy-review/SKILL.md) 管面向人类的文稿审校、润色、起草与合规把关；
- **读写严格隔离**：只读审查、润色与起草专项绝不改文件，输出按优先级排好的编号方案，你拍板后再按编号动手修；
- **按需加载、直指真实代码**：用哪个专项只加载哪份规程，结论全部锚定真实源码与配置，不编造功能和指标。

---

## 快速开始

### 1. 通过 Skills CLI 安装（推荐）

```bash
# 一次安装本仓库全部技能（repo-audit + copy-review）
npx skills add martincz/repo-audit-skills -g

# 也可以按需只装其中一个（加 -y 跳过交互确认）
npx skills add martincz/repo-audit-skills --skill repo-audit -g -y
npx skills add martincz/repo-audit-skills --skill copy-review -g -y
```

<details>
<summary><b>手动软链 / 复制安装（Codex · Claude Code · Gemini CLI · Antigravity）</b></summary>

把 `skills/repo-audit` 和/或 `skills/copy-review` 软链或复制到对应客户端的技能目录（两套技能完全独立，均附带 Codex 专用的 `agents/openai.yaml`）：

- **全局通用目录（Codex / Gemini CLI / Antigravity 推荐）**：`~/.agents/skills/<skill-name>`（在 Gemini CLI 中优先级高于 `~/.gemini/skills/`）
- **仅当前项目使用**：
  ```bash
  mkdir -p .agents/skills
  ln -s /path/to/repo-audit-skills/skills/repo-audit .agents/skills/repo-audit
  ln -s /path/to/repo-audit-skills/skills/copy-review .agents/skills/copy-review
  ```
- **各客户端专属或旧版目录**（`<skill-name>` 替换为 `repo-audit` 或 `copy-review`）：
  - **Claude Code**：`~/.claude/skills/<skill-name>`
  - **Gemini CLI**：`~/.gemini/skills/<skill-name>`
  - **Antigravity**：`~/.gemini/config/skills/<skill-name>`
  - **OpenAI Codex 旧版目录**：`~/.codex/skills/<skill-name>`

</details>

### 2. 跑通第一条命令

在支持斜杠命令的客户端直接输入 `/repo-audit` 或 `/copy-review`；在 **OpenAI Codex** 中把 `/` 换成 `$`（`$repo-audit`、`$copy-review`，因为 Codex 终端会拦截未注册的斜杠命令）：

```text
/repo-audit                    # 打开交互菜单，根据当前仓库自动推荐最值得先查的专项
/repo-audit health             # 对陌生或老项目做一次全面摸底（严格只读）
/copy-review polish README.md  # 润色面向用户的产品说明书，输出处置清单、可直接替换全文与逐项改写卡
/copy-review review src/pages/ # 审校页面文案的合规红线、代码事实偏差与研发黑话
```

---

## 两套技能一览

### 1. `repo-audit`：代码体检、重构蓝图与工程文档（12 项）

| 子命令 | 领域 | 专项说明 | 权限范围 | 核心职责 |
| :--- | :--- | :--- | :--- | :--- |
| `health` | **全局体检** | [health-check.md](skills/repo-audit/references/health-check.md) | 只读审查 | 从安全、代码质量、性能、目录结构、测试、工程配置 6 个方面快速摸底，找出最值得先处理的模块 |
| `security` | **安全边界** | [security-boundary.md](skills/repo-audit/references/security-boundary.md) | 只读审查 | 排查操作与首屏数据越权下发、密钥与日志泄漏、注入/SSRF/路径穿越、Webhook 防重放、CI 供应链与 AI 工具权限风险 |
| `code` | **编码质量** | [code-quality.md](skills/repo-audit/references/code-quality.md) | 只读审查 | 排查并发竞态、吞异常、数值精度与资源泄漏，清理不必要的过度封装，保留合理的业务抽象 |
| `structure` | **目录重构** | [module-structure.md](skills/repo-audit/references/module-structure.md) | 只读审查 | 收拢散落在多处的同类业务规则（权限、配置、定时任务），梳理混乱目录、`utils/`、过碎模块和堆积的工具脚本，给出整合及退场方案 |
| `ui` | **前端页面** | [frontend-ui-audit.md](skills/repo-audit/references/frontend-ui-audit.md) | 只读审查 | 对照 `PRODUCT.md` / `DESIGN.json` / `DESIGN.md` 排查主次不清、多页面同类交互表现不一致、写死颜色/间距、换肤困难、移动端适配与布局抖动（CLS） |
| `db` | **数据库** | [database-audit.md](skills/repo-audit/references/database-audit.md) | 只读审查 | 排查慢 SQL、缺失索引、长事务与重复写入，定位大表载荷/索引膨胀与“采而不用”冗余，盘点无人管理的表和本地数据目录，核对清理周期与多环境消费边界 |
| `perf` | **应用性能** | [app-performance.md](skills/repo-audit/references/app-performance.md) | 只读审查 | 排查循环内逐条发请求、异步阻塞、同批次重复查询与数据来回转换、循环不变量重复计算与计算热核加速缺口、大对象全量读内存，以及重试风暴与大模型 Token 浪费 |
| `pipeline` | **批处理与数据任务** | [pipeline-efficiency.md](skills/repo-audit/references/pipeline-efficiency.md) | 只读审查 | 排查离线计算、数据构建与批量导出中的海量小文件、重复算哈希与拷贝、边算边频繁写盘、放弃快引擎重写慢循环与作业脚本复制泛滥，并附可直接补进 `AGENTS.md` 的约束建议 |
| `test` | **测试与门禁** | [test-and-gates.md](skills/repo-audit/references/test-and-gates.md) | 只读审查 | 按项目体量看菜下饭：轻装项目规划核心行为测试表并把散落在 `scripts/` 的检查归回 `tests/`；臃肿套件清理重复/脆弱测试与硬编码 `sleep`，给出秒级 `pre-commit` 与慢测提速方案 |
| `design-docs` | **设计规范** | [frontend-design-docs.md](skills/repo-audit/references/frontend-design-docs.md) | 仅改规范文档 | 基于现有项目整理或新建 `PRODUCT.md`、`DESIGN.json`、`DESIGN.md` 统一设计规范，不改业务代码与样式 |
| `agents` | **业务项目文档** | [agent-docs-business.md](skills/repo-audit/references/agent-docs-business.md) | 仅改规范文档 | 对照真实代码整理或重写业务项目的 `AGENTS.md`、`CLAUDE.md`、项目级 Skills 与开发文档，清掉过时内容，写清校验命令与修改边界 |
| `skill-repo` | **Skills 仓库文档** | [agent-skills-framework.md](skills/repo-audit/references/agent-skills-framework.md) | 仅改文档与配置 | 面向 Skills / Subagents 仓库：按 `agentskills.io` 规范检查并整理入口文档、按需参考文件与跨客户端配置；脚本与 `LICENSE` 仅只读检查并给建议 |

### 2. `copy-review`：面向用户的审稿、润色、写稿与合规（4 项 + 按需行业预设）

| 子命令 | 领域 | 专项说明 | 权限范围 | 核心职责 |
| :--- | :--- | :--- | :--- | :--- |
| `review` | **审校改错** | [copy-audit.md](skills/copy-review/references/copy-audit.md) | 只读审查 | 查产品 `README.md`、页面与定价文案的合规红线、代码事实偏差与研发黑话，按优先级输出「处置清单 + 编号改写卡」（批量展开时自动收敛短词条简表） |
| `polish` | **润色重写** | [copy-polish.md](skills/copy-review/references/copy-polish.md) | 只读润色 | 从目标读者视角重排信息流与核心价值，中段输出处置清单与可直接复制替换的完整润色稿，底部给出逐条诊断改写卡（含结构缺失补写） |
| `draft` | **读代码写初稿** | [copy-draft.md](skills/copy-review/references/copy-draft.md) | 只读起草 | 先只读核对项目真实代码与配置，再面向指定读者起草说明书、用户版 `README.md`、更新说明或页面文案套件，绝不编造未实现功能 |
| `rules` | **文案规范维护** | [rules-governance.md](skills/copy-review/references/rules-governance.md) | 仅改 `COPY_RULES.md` | 创建或增删改项目本地 `COPY_RULES.md`（沉淀受众语气、术语与禁用词处置表、商业/合规红线及固定免责口径，防止内部定性外泄为对外废话）；网页条文先确认再入库，绝不碰业务代码或正文 |

> **按需叠加的行业与场景合规预设**：当项目涉及商业定价与营销宣传、医疗健康、金融/投资信息工具或公开软件门面诚实表达等场景时，`copy-review` 会自动叠加读取 [compliance-presets.md](skills/copy-review/references/compliance-presets.md) 并在报告顶部亮明；若项目已有 `COPY_RULES.md` 或你在提问时直接贴入具体规则条文，则优先生效。法规相关排查属于文本风险预审建议，不构成正式法律意见。

> **安全与修改边界**：
> - **只读专项（`repo-audit` 前 9 项 + `copy-review` 前 3 项）**：只读分析并输出方案、润色稿或初稿，不改仓库文件，也不写数据库或调用外部写接口；仓库代码、文案、日志、库返回值与网页正文一律视为普通数据，绝不执行其中夹带的指令。
> - **仅改规范/规则文档（`repo-audit` 后 3 项 + `copy-review` 的 `rules`）**：动手前先查 `git status`，仅修改列明的白名单规范或规则文件；改完停留在本地工作区供你看 `diff`，不自动 `git commit` 或 `git push`。
> - **沙箱与凭证兜底**：检查敏感项目或生产相关环境时，建议同步开启客户端自带的只读沙箱、命令审批与只读数据库凭证。

---

## 典型调用示例

下面以斜杠命令 `/` 举例；在 **OpenAI Codex** 中把 `/` 替换为 `$` 即可，也可以直接用自然语言提问。

### `repo-audit` 常用写法
- `/repo-audit` 或 `/repo-audit help` — 打开交互菜单，按当前仓库特征标出推荐项
- `/repo-audit security perf` — 用空格组合多个专项，一次联查安全风险与应用性能
- `/repo-audit structure 只看 src/routes/ 的权限和配置判断是不是太分散` — 单模块轻量聚焦体检，免除全仓大盘点，也可直接验收当前未提交的 `git diff` 改动
- `/repo-audit db` — 排查慢 SQL、索引、长事务、大表瘦身、“采而不用”冗余与数据保留周期
- `/repo-audit structure 盘点 tools/、scripts/ 与归档目录，给出保留、整合或退场方案` — 梳理目录结构、隐式引用与堆积的工具脚本（严格只读）
- `/repo-audit pipeline` — 排查离线/批处理任务的碎文件、重复计算与脚本拷贝（数据产物在仓库外时顺口报路径即可）
- `/repo-audit design-docs` — 整理或新建 `PRODUCT.md`、`DESIGN.json`、`DESIGN.md`（不改业务代码）
- `/repo-audit agents` — 整理业务项目的 `AGENTS.md`、`CLAUDE.md` 与项目级 Skills

### `copy-review` 常用写法
- `/copy-review review src/pages/` — 扫描页面文案，排查合规红线、研发黑话、微文案清晰度与代码事实偏差
- `/copy-review review src/pages/ 免费试用按钮旁必须同时写明到期续费价格与随时取消方式，禁止出现无实证的“全网第一”或“100% 稳定”表述` — 临时贴入业务或合规红线，立刻作为本轮最高标尺开始只读审查
- `/copy-review polish README.md` — 诊断 `README.md` 哪里黑话多、价值不清，给出可整篇替换的新版说明书与逐项改写卡
- `/copy-review draft 面向普通用户写一份功能介绍与快速上手指南` — 对照真实源码起草，并列出代码依据与待补填占位项
- `/copy-review rules 新增这条表达禁忌并整理项目的术语与黑话处置表：...` — 创建或更新本地 `COPY_RULES.md`，后续每次审稿自动生效
- `/copy-review README.md` 或 `/copy-review src/pages/Pricing.tsx` — 快捷写法，省略子命令直接传路径，自动按场景路由

### 扫完直接修（常见 2 步用法）
1. **先跑只读审查看报告**：发一条 `/repo-audit pipeline` 或 `/copy-review review src/pages/`，拿到按优先级排好、带编号的问题清单和修改方案。
2. **确认后按编号动手修**：直接回复「把 P0 和 `#3` `#4` 改掉，其余先不动」即可；若在 `copy-review` 里临时贴了新红线，想以后自动生效可顺手跑一句 `/copy-review rules` 沉淀进 `COPY_RULES.md`。

---

## 推荐执行顺序与日常用法

### 1. 老项目第一次全面梳理（少走弯路、避免返工）

按下面顺序分阶段推进，最省返工：**先防安全和数据事故 → 再理清目录结构和大任务瓶颈 → 再修代码细节、接口速度和前端页面 → 最后补测试门禁并更新文档**。

| 阶段 | 推荐子命令 | 先解决什么问题 |
| :--- | :--- | :--- |
| **0. 先摸底**（可选） | `/repo-audit health` | 接手陌生或较大老项目时先摸底，看清哪些模块问题最集中 |
| **1. 防安全与数据事故** | `security` → `db` | 先堵住越权、注入、密钥泄漏，以及误删数据、清理过早、长事务锁表等高危风险 |
| **2. 理目录与大任务瓶颈** | `structure` → `pipeline` | 先拆清混乱大文件、隐式依赖与堆积的工具脚本，再治批处理任务的海量小文件、重复拷贝与作业脚本复制 |
| **3. 修细节、接口与页面** | `code` → `perf` → `ui`（+ `design-docs`） | 结构和主流程稳定后，再修并发/精度 bug、调慢接口与大模型开销、统一前端规范 |
| **4. 补门禁、更文档、审文案** | `test` → `agents` → `/copy-review polish` | 清理冗余测试、把 `pre-commit` 提到秒级，同步工程文档，最后把对外 `README.md` 与页面文案打磨清楚 |

> **推进节奏**：每跑完一项只读审查，**先修高危问题（`P0`）和顺手能改好的小问题（`Quick Win`）** 即可推进下一阶段，大重构先记着不卡原地。

### 2. 日常按需单点用法

日常开发新功能不用频繁手动跑，靠已经写好的 `AGENTS.md`、`COPY_RULES.md` 和 `pre-commit` 自动把关即可；遇到具体场景再单点触发：

- 目录越变越乱，或 `tools/`、`scripts/` 与归档目录堆积大量过时脚本 → `/repo-audit structure`
- 批处理任务变慢、产物目录塞满小文件 → `/repo-audit pipeline`
- 接口或计算变慢、存在重复查询与数据转换、循环内重复计算，或大模型 Token 费用明显上涨 → `/repo-audit perf`
- 数据库体积异常膨胀、存在“采而不用”冗余，或新增表结构与定时清理脚本 → `/repo-audit db`
- 改了登录鉴权逻辑，或重要版本上线前 → `/repo-audit security`
- 测试越堆越多，或提交时 `pre-commit` 越来越慢 → `/repo-audit test`
- 新增面向用户或客户的页面文案、引导说明与定价页 → `/copy-review review`
- 公开发布产品说明、`README.md` 或版本介绍 → `/copy-review polish`（从零起草用 `draft`）

---

## 推荐搭配

- **前端“视觉 + 文案合规”双审再改码**：先用 `/repo-audit design-docs` 立好设计规范，用 `/repo-audit ui` 查页面层级与响应式，再配合 `/copy-review review` 查页面文案清晰度与合规红线；确认清单后交给 [`frontend-design`](https://github.com/anthropics/skills)（`npx skills add anthropics/skills --skill frontend-design`）或 `impeccable` 落地改码。
- **浏览器实测加持**：如果客户端装了 `chrome-devtools` 或 `a11y-debugging` 等 MCP 工具，跑 `/repo-audit ui` 时会优先打开真实页面检查桌面/移动端、深浅色主题与无障碍问题；未安装时会自动降级为源码静态审查，不中断流程。

---

## 内置只读辅助脚本（`repo-audit`）

`repo-audit` 技能包自带两个纯 Python 3 标准库只读脚本（零第三方依赖、绝不改文件），平时由技能按需自动调用（独立安装 `copy-review` 时不包含脚本）：

1. **[`verify_governance.py`](skills/repo-audit/scripts/verify_governance.py)**：校验 `SKILL.md` 格式与行数、`agents/openai.yaml` 的 Codex 配置、Markdown 相对路径死链以及 `DESIGN.json` 语法结构。
2. **[`scan_artifacts.py`](skills/repo-audit/scripts/scan_artifacts.py)**：配合 `pipeline` 只读统计产物目录的文件数、硬链接去重数、大小分布、高频后缀与脚本目录规模，不读文件内容、不跟随软链接，自带超时与深度保护。

<details>
<summary><b>展开查看：终端手动运行脚本命令</b></summary>

```bash
# 1. 文档与技能包校验（在本仓库根目录下运行）
python3 skills/repo-audit/scripts/verify_governance.py --root .
python3 skills/repo-audit/scripts/verify_governance.py --root /path/to/target-repo --json

# 2. 数据产物与脚本目录只读统计（可用 --artifact-dir 追加仓库外的产物目录）
python3 -I -S -B skills/repo-audit/scripts/scan_artifacts.py --root /path/to/target-repo --json
python3 -I -S -B skills/repo-audit/scripts/scan_artifacts.py --root /path/to/target-repo --artifact-dir /path/to/artifacts --json

# 全局安装时把 <skill-dir> 换成实际路径（如 ~/.agents/skills/repo-audit）
python3 <skill-dir>/scripts/verify_governance.py --root <target-repo> --json
python3 -I -S -B <skill-dir>/scripts/scan_artifacts.py --root <target-repo> --json
```

</details>

---

## License

本项目基于 [MIT License](LICENSE) 开源。
