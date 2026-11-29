# repo-audit-skills

面向 **OpenAI Codex / Claude Code / Gemini CLI / Antigravity / Cursor** 等 AI 编程助手的代码仓库体检、重构建议与工程文档整理技能包，遵循 [`agentskills.io`](https://agentskills.io) 开放规范。

这套技能把「**只读审查**」（9 项，只查问题、出修改方案，不改文件）和「**仅改规范文档**」（3 项，只整理项目文档和设计规范，不碰业务代码）分开处理，避免审查过程中误改代码。统一入口在 `skills/repo-audit/SKILL.md`，平时用哪个专项就只加载哪一份说明（`references/*.md`），不占多余上下文。

---

## 覆盖矩阵与权限边界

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

> **安全与修改边界**：
> - **只读审查（前 9 项）**：只看代码、查问题、给修改方案，不改动任何仓库文件，也不写数据库或调用外部写接口；审查时把仓库里的代码、注释、日志、数据库返回值和网页内容一律当普通数据看，不会执行里面夹带的指令。
> - **仅改规范文档（后 3 项）**：动手前先看 `git status`，只修改对应专项明确列出的规范文档或配置文件（不碰业务代码、样式、测试、脚本和 `LICENSE`）；改完会跑校验脚本并修好本次改动涉及的问题，其他文件原本存在的问题只做提醒、不越界修改；最后停在本地工作区让你看 `diff`，不会自动 `git commit` 或 `git push`。
> - **沙箱与凭证兜底**：以上是技能自身的行为约束；如果检查敏感项目或生产相关环境，建议同时开启客户端自带的只读沙箱、命令审批和只读数据库凭证，由工具层面提供硬性限制。

---

## 安装方式

### 1. 通过 Skills CLI 安装（推荐）
```bash
# 全局安装到当前机器支持的 AI 编程助手（支持完整 GitHub URL 或简写）
npx skills add https://github.com/martincz/repo-audit-skills --skill repo-audit -g
# 等价简写（加 -y 可跳过交互确认）
npx skills add martincz/repo-audit-skills --skill repo-audit -g -y
```

### 2. 手动软链或复制安装
把本仓库里的 `skills/repo-audit` 目录软链或复制到对应客户端的技能目录：

- **全局安装（OpenAI Codex / Gemini CLI / Antigravity 通用，推荐）**：`~/.agents/skills/repo-audit`（在 Gemini CLI 中优先级高于 `~/.gemini/skills/`；包内已附带 Codex 用的 [`agents/openai.yaml`](skills/repo-audit/agents/openai.yaml)）
- **仅当前项目使用（Codex / Gemini CLI / Antigravity 通用）**：
  ```bash
  mkdir -p .agents/skills
  ln -s /path/to/repo-audit-skills/skills/repo-audit .agents/skills/repo-audit
  ```
- **各客户端专属或旧版兼容目录**：
  - **Claude Code**：`~/.claude/skills/repo-audit`
  - **Gemini CLI 专属目录**：`~/.gemini/skills/repo-audit`
  - **Antigravity 专属目录**：`~/.gemini/config/skills/repo-audit`
  - **OpenAI Codex 旧版兼容目录**：`~/.codex/skills/repo-audit`

---

## 典型调用示例

支持**打开交互菜单**、**子命令直达/组合**，也可以**直接用自然语言提问**。支持斜杠命令的客户端用 `/repo-audit ...`，在 **OpenAI Codex** 中把 `/` 换成 `$`，用 `$repo-audit ...`（Codex 终端会拦截未注册的斜杠命令）：

- 支持斜杠命令的客户端：`/repo-audit health`、`/repo-audit security perf`
- OpenAI Codex：`$repo-audit health`、`$repo-audit security perf`

下面统一以 `/repo-audit` 举例，在 Codex 中把前缀换成 `$repo-audit` 即可：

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

### 扫完直接修（常见 2 步用法）

1. **先跑只读审查看报告**：发一条 `/repo-audit pipeline`（或 `security`、`db`、`perf` 等任意只读子命令），拿到按优先级排好的问题清单和修改方案。
2. **确认后直接让助手动手修**：看完报告觉得合理，直接回复「按报告把最紧要的问题先修掉」即可；如果跑的是 `pipeline`，报告附带的几条 `AGENTS.md` 约束建议也可以顺手让助手一起补进去。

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
  - 批处理任务变慢、产物目录塞满小文件 → `pipeline`
  - 接口响应变慢，或大模型 Token 消耗和调用费用明显上涨 → `perf`
  - 新增数据表、改数据结构，或新写定时清理脚本 → `db`
  - 改了登录鉴权逻辑，或重要版本上线前 → `security`
  - 测试越堆越多，或者提交代码时 `pre-commit` 越来越慢 → `test`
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
