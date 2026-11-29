# repo-audit-skills

面向 **OpenAI Codex / Claude Code / Gemini CLI / Antigravity / Cursor** 等 AI 编程助手的技能包集合，遵循 [`agentskills.io`](https://agentskills.io) 开放规范。仓库目前包含 **2 套可独立安装、按需加载的技能**：

1. **[`repo-audit`](skills/repo-audit/SKILL.md)**：代码仓库体检、重构建议与工程规范文档整理（9 项只读审查 + 3 项仅改规范文档）。
2. **[`copy-review`](skills/copy-review/SKILL.md)**：面向普通用户、投资者和读者的文稿审校、润色、读代码写初稿与合规清单维护（3 项严格只读审稿/写稿 + 1 项仅维护项目本地 `COPY_RULES.md`）。

两套技能都把「**只读检查/出稿**」和「**仅改指定规范文档**」严格分开，避免审查过程中误改业务代码或正文；平时用哪个专项就只加载对应说明（`references/*.md`），不占多余上下文。

---

## 覆盖矩阵与权限边界

### 1. `repo-audit`：代码体检与工程文档整理（12 项）

| 子命令 | 领域 | 专项说明 | 权限范围 | 核心职责 |
| :--- | :--- | :--- | :--- | :--- |
| `health` | **全局体检** | [health-check.md](skills/repo-audit/references/health-check.md) | 只读审查 | 从安全、代码质量、性能、目录结构、测试、工程配置 6 个方面快速摸底，找出最值得先处理的模块 |
| `security` | **安全边界** | [security-boundary.md](skills/repo-audit/references/security-boundary.md) | 只读审查 | 排查越权访问、密钥与日志泄漏、注入/SSRF/路径穿越、Webhook 防重放、CI 供应链与 AI 工具权限风险 |
| `code` | **编码质量** | [code-quality.md](skills/repo-audit/references/code-quality.md) | 只读审查 | 排查并发竞态、吞异常、数值精度与资源泄漏，清理不必要的过度封装，保留合理的业务抽象 |
| `structure` | **目录重构** | [module-structure.md](skills/repo-audit/references/module-structure.md) | 只读审查 | 整理混乱的目录与 `utils/`，合并过碎的小文件、排查隐式路径引用，给出不改业务逻辑的拆分与重构方案 |
| `ui` | **前端页面** | [frontend-ui-audit.md](skills/repo-audit/references/frontend-ui-audit.md) | 只读审查 | 对照 `PRODUCT.md` / `DESIGN.json` / `DESIGN.md` 排查页面主次不清、过度套卡片、写死颜色/间距、换肤困难、移动端适配与布局抖动（CLS） |
| `db` | **数据库** | [database-audit.md](skills/repo-audit/references/database-audit.md) | 只读审查 | 排查慢 SQL、缺失索引、长事务与重复写入，盘点无人管理的表和本地数据目录，核对清理周期是否覆盖下游实际回看时间 |
| `perf` | **应用性能** | [app-performance.md](skills/repo-audit/references/app-performance.md) | 只读审查 | 排查循环内逐条发请求、异步阻塞、同一次请求里重复查同一份数据、大文件/大响应一次性读内存，以及重试风暴与大模型 Token/缓存浪费 |
| `pipeline` | **批处理与数据任务** | [pipeline-efficiency.md](skills/repo-audit/references/pipeline-efficiency.md) | 只读审查 | 针对数据构建、批量导出、离线计算与评估任务：排查海量小文件、重复算哈希与拷贝、边算边频繁写盘、已有快引擎不用又重写慢循环、脚本越复制越多等问题，输出重构清单，并顺带给一段可直接补进 `AGENTS.md` 的简明约束建议 |
| `test` | **测试与门禁** | [test-and-gates.md](skills/repo-audit/references/test-and-gates.md) | 只读审查 | 统计测试耗时，清理 AI 堆出来的重复/脆弱 Mock 测试和硬编码 `sleep`，补齐核心路径测试盲区，并给出提交时秒级运行的 `pre-commit` 提速方案 |
| `design-docs` | **设计规范** | [frontend-design-docs.md](skills/repo-audit/references/frontend-design-docs.md) | 仅改规范文档 | 基于现有项目整理或新建 `PRODUCT.md`、`DESIGN.json`、`DESIGN.md` 统一设计规范，不改业务代码与样式 |
| `agents` | **业务项目文档** | [agent-docs-business.md](skills/repo-audit/references/agent-docs-business.md) | 仅改规范文档 | 对照真实代码整理或重写业务项目的 `AGENTS.md`、`CLAUDE.md`、项目级 Skills 与开发文档，清掉过时内容，写清校验命令和修改边界 |
| `skill-repo` | **Skills 仓库文档** | [agent-skills-framework.md](skills/repo-audit/references/agent-skills-framework.md) | 仅改文档与配置 | 面向 Skills / Subagents 仓库：按 `agentskills.io` 规范检查并整理入口文档、按需加载的参考文件与跨客户端配置；脚本与 `LICENSE` 等文件只检查并给修改建议，不自动改动 |

### 2. `copy-review`：面向用户的审稿、润色、写稿与合规（4 项 + 按需行业预设）

| 子命令 | 领域 | 专项说明 | 权限范围 | 核心职责 |
| :--- | :--- | :--- | :--- | :--- |
| `review` | **审校改错** | [copy-audit.md](skills/copy-review/references/copy-audit.md) | 只读审查 | 检查产品 `README.md`、功能说明、前端页面与定价页文案：排查合规红线、对照源码核对事实错误、清理研发黑话与 AI 腔，输出「优先级总览表 + 编号改写卡（含触碰法规/原则、原文、建议改为、理由）+ `Quick Win` 短词条简表」 |
| `polish` | **润色重写** | [copy-polish.md](skills/copy-review/references/copy-polish.md) | 只读润色 | 面向偏技术化或说服力不足的存量文稿：从目标读者视角重排信息流与核心价值，先给出逐条诊断改写卡，文末附一版可直接复制替换的完整润色稿 |
| `draft` | **读代码写初稿** | [copy-draft.md](skills/copy-review/references/copy-draft.md) | 只读起草 | 先只读核对项目真实代码与配置，再面向指定读者起草产品说明书、用户版 `README.md`、更新说明或页面文案套件，附代码事实依据与待确认占位项，绝不编造未实现功能 |
| `rules` | **合规清单维护** | [rules-governance.md](skills/copy-review/references/rules-governance.md) | 仅改 `COPY_RULES.md` | 创建或增删改目标项目本地的 `COPY_RULES.md`（沉淀目标读者语气、法规红线、黑话替换表与标准免责口径）；支持粘贴条文或先抽取网页摘要确认后再入库，绝不碰业务源码或正文稿件 |

> **按需叠加的行业合规预设**：当项目涉及金融/证券/量化信息工具、医疗健康、商业付费与营销宣传等受监管领域时，`copy-review` 会自动叠加读取 [compliance-presets.md](skills/copy-review/references/compliance-presets.md) 并在报告顶部亮明；若项目已有 `COPY_RULES.md` 或你在提问时直接贴入具体法规条文，则优先生效。法规相关排查属于文本风险预审建议，不构成正式法律意见。

> **安全与修改边界**：
> - **只读专项（`repo-audit` 前 9 项 + `copy-review` 前 3 项）**：只读分析并输出修改方案、润色稿或初稿，不改动任何仓库文件，也不写数据库或调用外部写接口；审查时把仓库里的代码、文案、注释、日志、数据库返回值和网页内容一律当普通数据看，不会执行里面夹带的指令。
> - **仅改规范/规则文档（`repo-audit` 后 3 项 + `copy-review` 的 `rules`）**：动手前先看 `git status`，只修改对应专项明确列出的白名单规范或规则文件（不碰业务代码、页面源码、样式、测试、脚本和 `LICENSE`）；最后停在本地工作区让你看 `diff`，不会自动 `git commit` 或 `git push`。
> - **沙箱与凭证兜底**：以上是技能自身的行为约束；如果检查敏感项目或生产相关环境，建议同时开启客户端自带的只读沙箱、命令审批和只读数据库凭证，由工具层面提供硬性限制。

---

## 安装方式

### 1. 通过 Skills CLI 安装（推荐）
```bash
# 一次安装本仓库的全部技能（repo-audit + copy-review）
npx skills add martincz/repo-audit-skills -g

# 也可以按需只装其中一个（加 -y 可跳过交互确认）
npx skills add martincz/repo-audit-skills --skill repo-audit -g -y
npx skills add martincz/repo-audit-skills --skill copy-review -g -y
```

### 2. 手动软链或复制安装
把本仓库里的 `skills/repo-audit` 和/或 `skills/copy-review` 目录软链或复制到对应客户端的技能目录（两套技能各自独立，可单装也可全装）：

- **全局安装（OpenAI Codex / Gemini CLI / Antigravity 通用，推荐）**：`~/.agents/skills/<skill-name>`（在 Gemini CLI 中优先级高于 `~/.gemini/skills/`；每个技能包内均附带 Codex 用的 `agents/openai.yaml`）
- **仅当前项目使用（Codex / Gemini CLI / Antigravity 通用）**：
  ```bash
  mkdir -p .agents/skills
  ln -s /path/to/repo-audit-skills/skills/repo-audit .agents/skills/repo-audit
  ln -s /path/to/repo-audit-skills/skills/copy-review .agents/skills/copy-review
  ```
- **各客户端专属或旧版兼容目录**（`<skill-name>` 为 `repo-audit` 或 `copy-review`）：
  - **Claude Code**：`~/.claude/skills/<skill-name>`
  - **Gemini CLI 专属目录**：`~/.gemini/skills/<skill-name>`
  - **Antigravity 专属目录**：`~/.gemini/config/skills/<skill-name>`
  - **OpenAI Codex 旧版兼容目录**：`~/.codex/skills/<skill-name>`

---

## 典型调用示例

两套技能均支持**打开交互菜单**、**子命令直达**和**直接用自然语言提问**。支持斜杠命令的客户端用 `/repo-audit ...`、`/copy-review ...`；在 **OpenAI Codex** 中把 `/` 换成 `$`，用 `$repo-audit ...`、`$copy-review ...`（Codex 终端会拦截未注册的斜杠命令）。

下面统一以 `/` 举例，在 Codex 中把前缀换成 `$` 即可：

### A. `repo-audit` 常用调用
- **先看功能菜单（不自动执行，会根据当前仓库标出推荐项）**：
  - `/repo-audit` 或 `/repo-audit help`
- **常用子命令（支持空格组合多个专项）**：
  - `/repo-audit health` — 先做一次全局摸底，看哪些模块最值得先查
  - `/repo-audit security perf` — 同时排查安全风险和应用性能问题
  - `/repo-audit db` — 排查慢 SQL、索引、长事务和数据清理周期
  - `/repo-audit pipeline` — 排查批处理/离线任务的碎文件、重复计算与脚本拷贝问题，并顺带给出可直接补进 `AGENTS.md` 的约束建议
  - `/repo-audit pipeline test` — 同时检查批处理任务和测试/提交门禁
  - `/repo-audit design-docs` — 整理或新建 `PRODUCT.md`、`DESIGN.json`、`DESIGN.md`（不改业务代码）
  - `/repo-audit agents` — 整理当前业务项目的 `AGENTS.md`、`CLAUDE.md` 与项目级 Skills
  - `/repo-audit skill-repo` — 检查并整理 Skills / Subagents 仓库的文档和配置
- **直接用自然语言提问**：
  - `梳理一下当前项目的目录结构，先只给拆分和整理方案，别改代码`
  - `查一下离线批处理任务为什么碎文件特别多、跑得越来越慢，给我一份重构清单`
  - `统计一下 tests/ 和 pre-commit 耗时，看看哪些测试能精简、提交钩子怎么提速`

### B. `copy-review` 常用调用
- **先看菜单与当前仓库推荐**：
  - `/copy-review` 或 `/copy-review help`
- **审校页面/产品文案与合规红线（支持临时直接贴条文）**：
  - `/copy-review review src/pages/` — 扫描页面文案，排查合规红线、研发黑话、微文案清晰度与代码事实偏差
  - `/copy-review review src/pages/ 未取得资质的个人不得通过收费方式提供股票买卖建议、预测股价或进行投资分析` — 立刻以你贴入的条文作为最高红线开始只读审查
- **润色产品说明书（先逐条诊断，文末附可直接替换的完整稿）**：
  - `/copy-review polish README.md` — 诊断 `README.md` 哪里黑话多、卖点不清，并在末尾给出可直接替换的新版用户说明书
- **只读扫代码写初稿**：
  - `/copy-review draft 面向普通用户写一份产品功能介绍和快速上手说明` — 对照真实源码起草，绝不编造代码里没有的功能
- **沉淀项目本地合规与语气清单（仅改 `COPY_RULES.md`）**：
  - `/copy-review rules 新增这条证监会规定并整理常用量化黑话替换表：...` — 创建或更新本地 `COPY_RULES.md`，后续每次审稿自动生效
- **偷懒写法（省掉子命令，直接给路径）**：
  - `/copy-review README.md` 或 `/copy-review src/pages/Pricing.tsx`

### 扫完直接修（常见 2 步用法）

1. **先跑只读审查看报告**：发一条 `/repo-audit pipeline` 或 `/copy-review review src/pages/`，拿到按优先级排好、带编号的问题清单和修改方案。
2. **确认后按编号让助手动手修**：看完报告觉得合理，直接回复「按报告把最紧要的问题先修掉」或「应用 `#1` `#2` `#4`，其余先不动」即可；如果跑的是 `copy-review` 并临时贴了新红线，想以后自动生效可顺手跑一句 `/copy-review rules` 沉淀进 `COPY_RULES.md`。

> **小提示**：如果数据产物放在仓库外面，调用 `pipeline` 时顺口把目录路径一起告诉助手即可；忘了说也不会卡住，报告末尾会提醒发现的外部目录，需要时再补扫。要对全仓的 `AGENTS.md` 和项目级 Skills 做系统整理时，直接用 `/repo-audit agents`。

---

## 推荐执行顺序与日常使用节奏

### 1. 老项目第一次全面梳理（少走弯路、避免返工）

建议按下面的顺序分阶段推进：**先防安全和数据事故 → 再理清目录结构和大任务瓶颈 → 再修代码细节、接口速度和前端页面 → 最后补测试门禁并更新项目文档**。

这样排顺序最省返工：先把目录拆清楚、把批处理主流程理顺，再去修代码细节和调接口性能，最后补测试和更新 `AGENTS.md`，就不会出现刚写完测试又要大拆目录、刚调完小性能又要换存储方式、刚写完文档目录又全变了的情况。

| 阶段 | 推荐子命令 | 先解决什么问题 |
| :--- | :--- | :--- |
| **0. 先摸底**（可选） | `health` | 刚接手陌生或比较大的老项目时先过一遍，看清哪些模块问题最多、哪些专项可以直接跳过 |
| **1. 先防安全和数据事故** | `security` → `db` | 先堵住越权、注入、密钥泄漏，以及误删数据、清理过早、长事务锁表这类出事就难挽回的风险 |
| **2. 理清目录和大任务瓶颈** | `structure` → `pipeline` | 先把混乱的大文件和隐式依赖拆清楚，再解决批处理/离线任务里海量小文件、重复算哈希拷贝、脚本越复制越多这类最拖慢全局的问题 |
| **3. 修代码细节、接口和页面** | `code` → `perf` → `ui`（+ `design-docs`） | 结构和主流程稳定后，再集中处理并发/异常/精度 bug、去掉过度封装、优化接口响应慢和大模型调用开销，以及整理前端设计规范和页面问题 |
| **4. 补测试门禁、更新文档** | `test` → `agents`（Skills 仓库用 `skill-repo`） | 最后清理冗余测试、把提交时的 `pre-commit` 检查提速到秒级，并把最新的目录结构、常用命令和约束写进 `AGENTS.md`，防止后面越改越乱 |

> **推进节奏建议**：每跑完一项只读审查，**先修高危问题和顺手能改好的小问题**，就可以推进到下一阶段；改动大、短期收益不明显的长期优化先记着，不用卡在原地。

### 2. 梳理完成后的日常用法（哪里有问题查哪里）

- **平时写新功能不用触发**：日常开发新功能不需要手动跑 `/repo-audit`（Codex 用 `$repo-audit`），靠已经写好的 `AGENTS.md` 和 `pre-commit` 在日常开发和提交时自动把关就行。
- **遇到具体痛点再单点调用**：
  - 批处理任务变慢、产物目录塞满小文件 → `/repo-audit pipeline`
  - 接口响应变慢，或大模型 Token 消耗和调用费用明显上涨 → `/repo-audit perf`
  - 新增数据表、改数据结构，或新写定时清理脚本 → `/repo-audit db`
  - 改了登录鉴权逻辑，或重要版本上线前 → `/repo-audit security`
  - 测试越堆越多，或者提交代码时 `pre-commit` 越来越慢 → `/repo-audit test`
  - 新增面向用户/投资者的页面文案或付费权益说明 → `/copy-review review`
  - 准备公开发布产品说明、`README.md` 或版本介绍 → `/copy-review polish`（从零起草用 `draft`）
- **定期小清理与文档同步**：每隔 2–4 周，或者一个大功能模块做完准备发版前，可以用 `structure` 或 `pipeline` 抽查一次，顺手清理新增的混乱目录和重复脚本；只有目录结构、启动入口或校验命令真的变了，再用 `agents` 同步更新 `AGENTS.md`。

---

## 推荐搭配的其他 Skills

`repo-audit` 专注做**只读检查、出修改方案和整理项目规范**，不会直接替你写前端页面代码。做前端改版或排查页面渲染问题时，可以配合下面两类工具一起用：

1. **动手改前端页面和样式**：搭配 Anthropic 官方 [`frontend-design`](https://github.com/anthropics/skills)（安装命令：`npx skills add anthropics/skills --skill frontend-design`）或 `impeccable`
   - **配合方式**：先用 `repo-audit` 整理好 `PRODUCT.md`、`DESIGN.json`、`DESIGN.md`（写清配色、字体和组件约定，避免页面越改风格越乱），再跑一次 `ui` 只读检查拿到修复清单，确认后直接交给 `frontend-design` 或 `impeccable` 去改组件和样式代码。
2. **用真实浏览器看页面效果**：如果客户端装了 `chrome-devtools` 或 `a11y-debugging` 等 MCP 工具，跑 `ui` 检查时会优先打开真实页面，核对桌面端、移动端以及深浅色主题下的显示效果和无障碍问题；没装这些工具也没关系，会自动切回直接看源码检查，不会报错中断。

---

## 内置只读辅助脚本

技能包自带两个纯 Python 3 标准库脚本（无需安装额外依赖，也绝不会修改任何文件），平时由技能按需调用，你也可以手动在终端里跑：

1. **文档与技能包校验脚本 [`verify_governance.py`](skills/repo-audit/scripts/verify_governance.py)**：检查仓库里的 `SKILL.md` 格式与行数、`agents/openai.yaml` 的 Codex 配置、Markdown 相对路径死链，以及 `DESIGN.json` 的 JSON 语法和基本结构。
2. **数据产物与脚本目录统计脚本 [`scan_artifacts.py`](skills/repo-audit/scripts/scan_artifacts.py)**：配合 `pipeline` 使用，只读统计文件数量、硬链接去重后的真实文件数、文件大小分布、高频后缀、文件最集中的目录，以及工具/脚本目录规模。运行中不读文件内容、不跟随软链接，自带文件数、目录深度和超时（`--timeout`）保护，只如实汇报现状，不做硬性拦截。

```bash
# 1. 文档与技能包校验（在本仓库根目录下运行）
python3 skills/repo-audit/scripts/verify_governance.py --root .
python3 skills/repo-audit/scripts/verify_governance.py --root /path/to/target-repo --json

# 2. 数据产物与脚本目录只读统计（可用 --artifact-dir 追加仓库外的产物目录）
python3 -I -S -B skills/repo-audit/scripts/scan_artifacts.py --root /path/to/target-repo --json
python3 -I -S -B skills/repo-audit/scripts/scan_artifacts.py --root /path/to/target-repo --artifact-dir /path/to/artifacts --json

# 如果是通过全局目录安装的，把 <skill-dir> 换成实际路径（例如 ~/.agents/skills/repo-audit）
python3 <skill-dir>/scripts/verify_governance.py --root <target-repo> --json
python3 -I -S -B <skill-dir>/scripts/scan_artifacts.py --root <target-repo> --json
```

---

## License

[MIT](LICENSE)
