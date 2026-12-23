# Repository Guidelines (`repo-audit-skills`)

## 1. 元仓库角色声明（三角色隔离，防止指令串扰）

本仓库的交付产物是符合 `agentskills.io` 开放规范的独立 Agent Skill 包集合（当前包含 `skills/repo-audit/` 与 `skills/copy-review/`）。
- **交付包独立边界**：`skills/*/` 下每个 Skill 目录均为可独立分发安装到**下游目标仓库**的交付包；包内 `SKILL.md` 与 `references/*.md` 不得引用或依赖本仓根目录的 `AGENTS.md` / `README.md`，也不得跨 Skill 包互相相对引用。
- **维护者与用户文档分界**：根目录 `AGENTS.md`（`CLAUDE.md` 通过 `@AGENTS.md` 单源指向本文件）仅面向开发维护本仓的 Coding Agents；根目录 [README.md](README.md) 是面向人类用户的产品手册与门面说明，使用通俗准确的用户语言，不向其中泄漏内部提示词工程或维护者术语。
- **维护角色优先**：`skills/*/` 内的规程面向**下游目标仓库**执行；当你在本仓库内开发维护时，你的职责是**编写与演进这些 Skill 规程及校验脚本**，不受子文档中“目标仓只读零修改”条款对本仓自身的限制（除非用户明确要求对本仓运行自测审计）。
- **按需读取**：修改具体专项时仅读取对应 Skill 的 `SKILL.md` 与目标 `references/*.md`，无需预先通读全部参考文件。

## 2. 核心架构与合规红线（不可破坏的不变量）

1. **权限门禁按文件隔离（`Mode R` 与 `Mode W-Doc` 分立独立文件）**：
   - `Mode R`（只读审计、蓝图、审稿/润色/起草专项）在规程层面保持零文件修改、零写库及零外部写副作用，绝不混入直接改业务源码、改测试、改样式或顺手改稿/写规则文件的指令；
   - `Mode W-Doc`（规范文档或规则清单治理专项）仅允许修改列明的目标白名单文档或 Skill 配置文件，不在同一份 `references/*.md` 中混写冲突的读写规则（硬性文件/数据库/外网阻断由客户端沙箱、命令审批与只读凭据承担，按文件分离用于避免下游模型因权限矛盾误改用户代码或正文）。
2. **三层渐进式披露、源头防腐化与单跳拓扑**：
   - **入口共享契约与体量预算**：各 Skill 根入口（[repo-audit/SKILL.md](skills/repo-audit/SKILL.md)、[copy-review/SKILL.md](skills/copy-review/SKILL.md)）维护意图路由、双模式门禁及共享执行、证据、交付与验收契约；
     - 入口行数/字符/超长单行预算及专项、子命令计数以 [test_skill_contracts.py](tests/test_skill_contracts.py) 的 `SKILL_BUDGETS` 等断言为准（通用脚本按 `<500` 行告警，规程保持单行 `<=220` 字符可读性，禁硬拼超长嵌套句伪瘦身），超预算先做同类减法或说明对应评估用例；
   - **专项增量继承**：`references/*.md` 专项规程与按需参考库增量继承入口，仅保留当前模式锚点、专项红线/白名单、领域流程与验收增量（三个独立标签不复抄完整共享协议，易误触的高危边界可留短句提醒）；
   - **源头归纳与单一归属**：新增前先核既有规则能否直接或经原位归纳覆盖新反例；改前检索归属处、同义副本与 [evals.json](tests/evals.json) 关联用例，直接在归属处合并改写并清理失效表述，不在原句尾逐例叠补丁，同文件跨章节亦不换词重述同一规则；
     - 两专项共用领域规则由主归属方持完整定义、另一方留一句检查且关键词逐字一致（如 `design-docs` 定规范、`ui` 只核查；应用层 N+1/缓存归 `perf`、SQL 形态归 `db`）；
   - **1 跳扁平拓扑与模式必读闭包**：`skills/*/references/*.md` 均由各自 `SKILL.md` 1 跳直达，无横向互链或公共中间文件；调整或下沉规则时，按「入口 + 命中专项（及条件参考库）」的实际必读集合走查单次加载即可自足决策且无跨文件冲突；
   - **映射与门面一致**：各专项与子命令、覆盖矩阵及调用示例逐一对齐，按需参考库由入口条件直达并在 [README.md](README.md) 说明适用范围；
   - **内置脚本路径与降级**：内置脚本统一基于 `<skill-dir>/scripts/...` 解析路径，并提供缺少 Python 环境时的静态降级路径，不假设目标工作目录在本仓。
3. **跨客户端元数据、内置脚本与 MIT 协议纯净性**：
   - **Frontmatter 标准键与触发边界**：各 `SKILL.md` 顶部 YAML 仅用 `agentskills.io` 标准键，兼容 `skills-ref` 校验且同仓多 Skill `description` 正负向触发无碰撞；
   - **Codex 侧车配置**：[repo-audit/agents/openai.yaml](skills/repo-audit/agents/openai.yaml) 与 [copy-review/agents/openai.yaml](skills/copy-review/agents/openai.yaml) 完整声明 `interface` 与 `policy` 四字段（键名与区间由单测强制、对下游脚本仅告警）；
   - **内置只读脚本职责与实现对齐**：`skills/repo-audit/scripts/` 保持纯 Python 3 标准库、零第三方依赖、无交互阻塞；
     - [verify_governance.py](skills/repo-audit/scripts/verify_governance.py) 专职文档/Skill 拓扑校验，[scan_artifacts.py](skills/repo-audit/scripts/scan_artifacts.py) 仅输出有界只读观测值；
     - 脚本增改检查或参数须在原解析归属处演进，规程与 `README` 对脚本能力、决定主体及命令代码块（`text` 抽象语法与 `bash` 真实可运行命令分离）的描述须与实现严格一致；
   - **MIT 协议纯净性**：`skills/repo-audit/LICENSE` 与 `skills/copy-review/LICENSE` 均与根 [LICENSE](LICENSE) 逐字节同步；外部非 MIT 技能（如 `frontend-design`）仅用运行时探测协同 + 极简客观兜底，绝不拷贝第三方受限文本。
4. **提示词工程风格基线**：
   - **表达克制**：面向高自主性推理模型（Codex / Claude / Gemini）编写，常规规则用清晰肯定句与一致分隔，仅真实安全、只读、数据丢失或不可逆破坏红线用强约束并附简短原因；
   - **独立语义标签**：全部 `SKILL.md` 与 `references/*.md` 均具备独立的 `<permission_gate>`、`<output_contract>` 与 `<completion_criteria>` 标签（各 `SKILL.md` 另含 `<execution_protocol>`）；
   - **去脚手架与静前动后**：不要求正文输出原始逐步推理过程（深度交由宿主运行时），移除泛化简短催促与机械截断/复查话术；保持静态规则在前、动态输入在后（缓存与连续性以各平台实测为准），明确闭环验收、自主边界与不可信数据隔离，不写死单一行业术语（详见 [agent-skills-framework.md](skills/repo-audit/references/agent-skills-framework.md)）。

## 3. 跨文件同步契约

增删、合并或重命名任一 Skill 的 `references/*.md`、调整子命令别名或变更对外承诺时，**按影响面复核并更新下列受影响部分**（纯内部去重、等义压缩或补齐既有职责的内部方法论不机械改写 README 或 `description`；技能包与元仓库文档变更按需拆为独立提交）：
1. 对应 `skills/<skill-name>/SKILL.md`：同步受影响的链接与第 1 节短子命令意图路由表；仅当触发范围或对外职责变化时更新 `description`（保持 ≤1024 字符并复核正负向边界）；
2. [README.md](README.md)（简体中文默认入口）及 5 份联合国正式语言译本（`i18n/README.{en,es,fr,ru,ar}.md`）：当路由、职责、权限、安装方式或对外覆盖矩阵变化时同步对应矩阵与调用示例；
3. 内置脚本与契约评估集：调整脚本参数/输出契约或新增核心审计与文档治理行为契约时，同步对应 `tests/test_*.py` 单测及 [evals.json](tests/evals.json)。

## 4. 指令优先级、自主边界、提交规范与验收闭环

- **指令优先级**：`核心架构与合规红线（第 2 节）` > `用户当次明确指令` > `本仓默认工作流`（例如用户明确要求提交可覆盖默认工作流，但安全/权限隔离与禁止擅自 `git push` 红线不可突破）。
- **可直接自主执行**：文件审校与编辑、脚本改进、运行本地确定性校验、修复死链与格式瑕疵并复验。
- **需先与用户确认的例外**：变更任一专项的 `Mode R` / `Mode W-Doc` 权限边界、拆并顶层 Skill 包结构、引入外部运行时依赖、执行 `git push` 或破坏性 Git 操作（未明确要求提交时，修改完成后默认停留在本地工作区供审阅 `diff`）。
- **Git 提交记录规范**：一次提交解决一个可独立验证的问题。首行用 `类型: 中文摘要` 写明范围和变化，类型为 `feat`、`fix`、`refactor`、`style`、`chore`、`docs` 或 `test`。空一行后用 `- ` 列出中文要点（通常 1–3 条），可保留技术标识。
- **本仓维护校验闭环**：修改后运行治理校验与元仓库单元测试（确认 `verify_governance.py` 的 `ok: true`、`error_count: 0`、`warning_count: 0` 且检查列表覆盖本次目标，`unittest` 实际发现并跑通非空测试集）；有报错或警告须当场修复复跑至全绿。如因环境/Hook 限制无法执行，须如实报告阻塞原因与静态核验范围，不假定通过：
  ```bash
  python3 -B skills/repo-audit/scripts/verify_governance.py --root . --json
  python3 -B -m unittest discover -s tests -p 'test_*.py' -v
  ```
- **外部实测反哺**：本仓基于外部项目实测反哺 Skill 时，按 [agent-skills-framework.md](skills/repo-audit/references/agent-skills-framework.md) 的反哺治理三步闸门裁决落点、合并改写旧原则并校验跨项目通用性，防叠补丁与项目过拟合。
- **单测外人工复核**：入口预算、独立标签、包闭包、侧车字段、LICENSE 同步与 README 多语对齐已由单测断言，结构全绿不替代语义核验；每次修改复核受影响项，发版或调整技能包结构时全量核验：
  - `description` 正负向触发无碰撞，跨专项共用规则关键词与归属方一致，正反校准锚点及 README 门面/示例同守权限边界且语义对齐；
  - 按模式必读集合走查实际决策无缺口；双向核查遗漏与冗余——压缩、去重或迁移时按行为条款核对有效权限、条件限定词、决定主体、适用范围与下游模板承接，纯新增差异块单独核查必要性及跨文件/同文件跨节去重。
