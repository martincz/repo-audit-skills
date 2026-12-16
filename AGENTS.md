# Repository Guidelines (`repo-audit-skills`)

## 1. 元仓库角色声明（三角色隔离，防止指令串扰）

本仓库的交付产物是符合 `agentskills.io` 开放规范的独立 Agent Skill 包集合（当前包含 `skills/repo-audit/` 与 `skills/copy-review/`）。
- **交付包独立边界**：`skills/*/` 下每个 Skill 目录均为可独立分发安装到**下游目标仓库**的交付包；包内 `SKILL.md` 与 `references/*.md` 不得引用或依赖本仓根目录的 `AGENTS.md` / `README.md`，也不得跨 Skill 包互相相对引用。
- **维护者与用户文档分界**：根目录 `AGENTS.md` 仅面向开发维护本仓的 Coding Agents；根目录 [README.md](README.md) 是面向人类用户的产品手册与门面说明，使用通俗准确的用户语言，不向其中泄漏内部提示词工程或维护者术语。
- **维护角色优先**：`skills/*/` 内的规程面向**下游目标仓库**执行；当你在本仓库内开发维护时，你的职责是**编写与演进这些 Skill 规程及校验脚本**，不受子文档中“目标仓只读零修改”条款对本仓自身的限制（除非用户明确要求对本仓运行自测审计）。
- **按需读取**：修改具体专项时仅读取对应 Skill 的 `SKILL.md` 与目标 `references/*.md`，无需预先通读全部参考文件。

## 2. 核心架构与合规红线（不可破坏的不变量）

1. **权限门禁按文件隔离（`Mode R` 与 `Mode W-Doc` 分立独立文件）**：
   - `Mode R`（只读审计、蓝图、审稿/润色/起草专项）在规程层面保持零文件修改、零写库及零外部写副作用，绝不混入直接改业务源码、改测试、改样式或顺手改稿/写规则文件的指令；
   - `Mode W-Doc`（规范文档或规则清单治理专项）仅允许修改列明的目标白名单文档或 Skill 配置文件，不在同一份 `references/*.md` 中混写冲突的读写规则（硬性文件/数据库/外网阻断由客户端沙箱、命令审批与只读凭证承担，按文件分离用于避免下游模型因权限矛盾误改用户代码或正文）。
2. **三层渐进式披露、体量基线与单跳拓扑**：
   - **入口共享契约与体量基线**：各 Skill 根入口（[repo-audit/SKILL.md](skills/repo-audit/SKILL.md)、[copy-review/SKILL.md](skills/copy-review/SKILL.md)）维护意图路由、双模式门禁及共享执行、证据、交付与验收契约，控制在 **250 行以内**（通用脚本按 `<500` 行告警）；
   - **入口字符与单行基线**：`repo-audit/SKILL.md` ≤ `9,500` 字符、`copy-review/SKILL.md` ≤ `8,500` 字符，两份入口均保持 `>220` 字符单行 ≤ `2` 行、零 `≥300` 字符单行（超预算须先做同类减法或明确说明对应评估用例）；
   - **专项增量继承**：`references/*.md` 专项规程与按需参考库增量继承入口，仅保留当前模式锚点、专项红线/白名单、领域流程与验收增量（三个独立标签不复抄完整共享协议，易误触的高危边界可留短句提醒）；
   - **1 跳扁平拓扑与路由对齐**：`skills/repo-audit/references/*.md`（12 份专项）与 `skills/copy-review/references/*.md`（4 份专项 + 1 份按需合规预设库）均由各自 `SKILL.md` 1 跳直达，无链式跳转或公共跳转文件；
   - **映射与门面一致**：各专项与子命令、覆盖矩阵及调用示例逐一对齐，按需参考库由入口条件直达并在 [README.md](README.md) 说明适用范围；
   - **内置脚本路径与降级**：内置脚本统一基于 `<skill-dir>/scripts/...` 解析路径，并提供缺少 Python 环境时的静态降级路径，不假设目标工作目录在本仓。
3. **跨客户端元数据、内置脚本与 MIT 协议纯净性**：
   - **Frontmatter 标准键与触发边界**：各 `SKILL.md` 顶部 YAML 仅用 `agentskills.io` 标准字段（`name`、`description`、`license`、`compatibility`、`metadata`、`allowed-tools`），兼容 `skills-ref` 校验与跨端移植；同仓多 Skill 间 `description` 正负向触发无碰撞；
   - **Codex 侧车配置**：展示与调用策略置于 [repo-audit/agents/openai.yaml](skills/repo-audit/agents/openai.yaml) 与 [copy-review/agents/openai.yaml](skills/copy-review/agents/openai.yaml)；
     - 均须显式声明有效 `interface.display_name`、`interface.short_description`（25～64 字符）、`interface.default_prompt`（含对应 `$<skill-name>`）与布尔型 `policy.allow_implicit_invocation`；
   - **内置只读脚本职责**：`skills/repo-audit/scripts/` 下脚本保持纯 Python 3 标准库、零第三方依赖、无交互阻塞；
     - [verify_governance.py](skills/repo-audit/scripts/verify_governance.py) 专职文档与 Skill 包拓扑校验（不混入下游业务资源门禁）；[scan_artifacts.py](skills/repo-audit/scripts/scan_artifacts.py) 仅输出有界只读元数据观察值（不写死业务阻断阈值）；
   - **MIT 协议纯净性**：`skills/repo-audit/LICENSE` 与 `skills/copy-review/LICENSE` 均与根 [LICENSE](LICENSE) 逐字节同步；外部非 MIT 技能（如 `frontend-design`）仅用运行时探测协同 + 极简客观兜底，绝不拷贝第三方受限文本。
4. **提示词工程风格基线**：
   - **表达克制**：面向高自主性推理模型（Codex / Claude / Gemini）编写，常规规则用清晰肯定句与一致分隔，仅真实安全/只读/防数据丢失红线用强约束并附简短原因；
   - **独立语义标签**：全部 `SKILL.md` 与 `references/*.md` 均具备独立的 `<permission_gate>`、`<output_contract>` 与 `<completion_criteria>` 标签（各 `SKILL.md` 另含 `<execution_protocol>`）；
   - **去脚手架与静前动后**：不要求正文输出原始逐步推理过程（深度交由宿主运行时），移除泛化简短催促与机械截断/复查话术；保持静态规则在前、动态输入在后（缓存与连续性以各平台实测为准），明确闭环验收、自主边界与不可信数据隔离，不写死单一行业术语（详见 [agent-skills-framework.md](skills/repo-audit/references/agent-skills-framework.md)）。

## 3. 跨文件同步契约

新增、合并、重命名或删除任一 Skill 下的 `references/*.md`、调整子命令别名，或变更职责、权限与对外交付承诺时，**按影响面复核并更新受影响部分**（仅做内部去重、等义压缩或补齐既有职责的内部方法论时，不机械改写六份 README 或职责未变的 `description`；技能包变更与元仓库文档变更按需拆分为独立提交）：
1. 对应 `skills/<skill-name>/SKILL.md`：同步受影响的链接与第 1 节短子命令意图路由表；仅当触发范围或对外职责变化时更新 `description`（保持 ≤1024 字符，复核正负向边界与多 Skill 间不碰撞）；
2. [README.md](README.md)（简体中文默认入口）及 5 份联合国正式语言译本（`i18n/README.{en,es,fr,ru,ar}.md`）：当路由、职责、权限、安装方式或对外覆盖矩阵变化时同步对应矩阵与调用示例。

## 4. 指令优先级、自主边界、提交规范与验收闭环

- **指令优先级**：`核心架构与合规红线（第 2 节）` > `用户当次明确指令` > `本仓默认工作流`（例如用户明确要求提交时可覆盖“默认停留在本地工作区”，但安全/权限隔离与禁止擅自 `git push` 红线不可突破）。
- **可直接自主执行**：文件审校与编辑、脚本改进、运行本地确定性校验、修复死链与格式瑕疵并复验。
- **需先与用户确认的例外**：变更任一专项的 `Mode R` / `Mode W-Doc` 权限边界、拆并顶层 Skill 包结构、引入外部运行时依赖、执行 `git push` 或破坏性 Git 操作（未明确要求提交时，修改完成后默认停留在本地工作区供审阅 `diff`）。
- **Git 提交记录规范**：一次提交解决一个可独立验证的问题。首行用 `类型: 中文摘要` 写明范围和变化，类型为 `feat`、`fix`、`refactor`、`style`、`chore`、`docs` 或 `test`。空一行后用 `- ` 列出中文要点（通常 1–3 条），可保留技术标识。
- **本仓维护校验闭环**：修改后运行治理校验与元仓库单元测试（确认 `verify_governance.py` 的 `ok: true`、`error_count: 0`、`warning_count: 0` 且检查列表覆盖本次目标，`unittest` 实际发现并跑通非空测试集）；有报错或警告须当场修复复跑至全绿。如因环境/Hook 限制无法执行，须如实报告阻塞原因与静态核验范围，不假定通过：
  ```bash
  python3 -B skills/repo-audit/scripts/verify_governance.py --root . --json
  python3 -B -m unittest discover -s tests -p 'test_*.py' -v
  ```
- **契约与规则保全核验**：对照改写前后的**有效权限、领域规则、适用范围与下游模板**，确认压缩、去重或迁移已有明确承接（结构校验通过不替代语义与契约保全核验）。
- **外部实测反哺三步闸门（防叠补丁与项目过拟合）**：基于外部项目实测反哺本仓 Skill 前，依次核对三步：
  1. **判用途与生效层**：区分本 Skill 共享执行规则归入口、单一专项执行规则归专项、要求检查或写入下游产物的设计规则按领域留专项、目标项目自身实现问题不写入通用 Skill；
  2. **先合并改写旧原则**：不向原句尾部层层追加嵌套子句、症状禁止清单或跨文件复读；
  3. **校验跨项目通用性**：专有表名、本地工具目录、特定视觉处方或单一行业收费名目不得进入通用规则（来自可核实标准或明确契约的具体值须标明适用条件）。
- **元仓库自检（脚本外复核）**：**每次修改复核受影响项，发版或调整技能包结构时全量逐项核验**第 1～2 节中脚本未自动覆盖的基线——入口行数/字符/单行长度预算、全文件独立三标签与增量继承、路由与门面/按需参考库对齐、包内零外部与跨包引用、侧车字段完整性，以及各 `skills/*/LICENSE` 与根 [LICENSE](LICENSE) 逐字节一致。
