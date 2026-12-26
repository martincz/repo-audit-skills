<div align="center">

# repo-audit-skills

**Read-only repository audits & user-facing copy/compliance reviews for AI coding agents**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../LICENSE)
[![Agent Skills Spec](https://img.shields.io/badge/Spec-agentskills.io-10B981.svg)](https://agentskills.io)
[![Skills](https://img.shields.io/badge/Skills-repo--audit%20%7C%20copy--review-6366F1.svg)](#included-skills)

Works with **OpenAI Codex · Claude Code · Gemini CLI · Antigravity · Cursor** and other Agent Skills clients

[简体中文](../README.md) · **English** · [Español](README.es.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

[Quick Start](#quick-start) · [Included Skills](#included-skills) · [Usage Examples](#usage-examples) · [Recommended Workflow](#recommended-workflow) · [Built-in Scripts](#built-in-read-only-scripts-repo-audit)

</div>

---

## Why Use `repo-audit-skills`?

**Without dedicated audit & copy skills, asking an AI to "review my repo" or "polish my page copy" often leads to:**
- **Unintended edits**: the agent silently modifies source code or prose mid-review, making changes hard to verify or roll back.
- **Low signal-to-noise**: generic style nitpicks bury high-impact risks like broken authorization, slow SQL, small-file explosion, or non-compliant wording.
- **Jargon-heavy output**: READMEs and product pages read like internal architecture specs or AI boilerplate instead of clear language for everyday users or investors.
- **Bloated context**: dumping every engineering and writing rule into one giant prompt wastes tokens and causes contradictory behavior.

**With `repo-audit-skills`:**
- **Two independent, installable skills**: [`repo-audit`](../skills/repo-audit/SKILL.md) covers code health, refactoring blueprints, and engineering docs; [`copy-review`](../skills/copy-review/SKILL.md) handles user-facing editorial review, polishing, code-grounded drafting, and compliance checks.
- **Strict read/write separation**: read-only audit, review, polish, and draft modes never modify files—they return prioritized, numbered proposals so you choose exactly what gets applied.
- **Progressive disclosure & code-grounded evidence**: each command loads only its matching specification, and every finding is anchored to real source files, configs, and commands rather than guesswork.

---

## Quick Start

### 1. Install via Skills CLI (Recommended)

```bash
# Install all skills in this repository (repo-audit + copy-review)
npx skills add martincz/repo-audit-skills -g

# Or install only the skill you need (-y skips confirmation)
npx skills add martincz/repo-audit-skills --skill repo-audit -g -y
npx skills add martincz/repo-audit-skills --skill copy-review -g -y
```

<details>
<summary><b>Manual symlink / copy installation (Codex · Claude Code · Gemini CLI · Antigravity)</b></summary>

Symlink or copy `skills/repo-audit` and/or `skills/copy-review` into your client's skill directory (both packages are self-contained and ship Codex `agents/openai.yaml` metadata):

- **Global shared path (OpenAI Codex / Gemini CLI / Antigravity, recommended)**: `~/.agents/skills/<skill-name>` (takes precedence over `~/.gemini/skills/` in Gemini CLI)
- **Project-local installation**:
  ```bash
  mkdir -p .agents/skills
  ln -s /path/to/repo-audit-skills/skills/repo-audit .agents/skills/repo-audit
  ln -s /path/to/repo-audit-skills/skills/copy-review .agents/skills/copy-review
  ```
- **Client-specific or legacy directories** (replace `<skill-name>` with `repo-audit` or `copy-review`):
  - **Claude Code**: `~/.claude/skills/<skill-name>`
  - **Gemini CLI**: `~/.gemini/skills/<skill-name>`
  - **Antigravity**: `~/.gemini/config/skills/<skill-name>`
  - **OpenAI Codex (legacy)**: `~/.codex/skills/<skill-name>`

</details>

### 2. Run Your First Command

Use `/repo-audit` or `/copy-review` in slash-command clients; in **OpenAI Codex**, replace `/` with `$` (`$repo-audit`, `$copy-review`) because the Codex terminal intercepts unregistered slash commands:

```text
/repo-audit                    # Open the interactive menu with tailored recommendations
/repo-audit health             # Run a read-only full-repo health baseline
/copy-review polish README.md  # Diagnose jargon/clarity issues + get a drop-in polished draft
/copy-review review src/pages/ # Audit UI copy for compliance risks, jargon, and factual drift
```

---

## Included Skills

### 1. `repo-audit` — Repository Audits, Refactoring Blueprints & Engineering Docs (12 Commands)

| Subcommand | Domain | Spec | Permission | What It Covers |
| :--- | :--- | :--- | :--- | :--- |
| `health` | **Global Health Check** | [health-check.md](../skills/repo-audit/references/health-check.md) | Read-only | Fast 6-dimension triage across security, code quality, performance, structure, tests, and tooling to locate top priorities |
| `security` | **Security Boundaries** | [security-boundary.md](../skills/repo-audit/references/security-boundary.md) | Read-only | Action & SSR/initial-payload data authorization, multi-tenant IDOR, secrets & log leaks, injection/SSRF/path traversal, webhook replay, CI supply chain, and AI tool permissions |
| `code` | **Code Quality** | [code-quality.md](../skills/repo-audit/references/code-quality.md) | Read-only | Concurrency races, swallowed errors, numeric precision, resource leaks, and removing unnecessary over-abstraction |
| `structure` | **Module Structure** | [module-structure.md](../skills/repo-audit/references/module-structure.md) | Read-only | Converging scattered cross-cutting rules (permissions, config, job scheduling), untangling cluttered directories, bloated `utils/`, micro-files, and accumulated tool scripts into clean consolidation or retirement blueprints |
| `ui` | **Frontend UI/UX** | [frontend-ui-audit.md](../skills/repo-audit/references/frontend-ui-audit.md) | Read-only | Visual hierarchy inversions, cross-page interactive behavior drift, nested-card clutter, hardcoded colors/spacing, themeability, responsive layout, accessibility, and CLS against `PRODUCT.md`/`DESIGN.json`/`DESIGN.md` |
| `db` | **Database & Lifecycle** | [database-audit.md](../skills/repo-audit/references/database-audit.md) | Read-only | Slow SQL, missing indexes, long transactions, idempotency, large-table/index bloat, collected-but-unconsumed waste, unmanaged tables/dirs, and multi-environment retention vs. lookback windows |
| `perf` | **App Performance** | [app-performance.md](../skills/repo-audit/references/app-performance.md) | Read-only | N+1 remote/DB loops, event-loop blocking, redundant in-batch queries & serialization roundtrips, loop-invariant recomputation & vectorization/JIT (e.g., Numba) kernel gaps, full-file memory loads, retry storms, and LLM token/cache waste |
| `pipeline` | **Batch & Data Pipelines** | [pipeline-efficiency.md](../skills/repo-audit/references/pipeline-efficiency.md) | Read-only | Small-file explosion, repeated hashing/copying, chatty disk writes, bypassing fast engines, batch script duplication, plus concise read-only `AGENTS.md` guardrail suggestions |
| `test` | **Tests & Gates** | [test-and-gates.md](../skills/repo-audit/references/test-and-gates.md) | Read-only | Right-sized test governance: compact core behavior matrices and consolidating scattered `scripts/` checks for lean repos, or pruning brittle AI test bloat, sleeps, and slow gates for large suites |
| `design-docs` | **Design Specs** | [frontend-design-docs.md](../skills/repo-audit/references/frontend-design-docs.md) | Docs only | Create or standardize `PRODUCT.md`, `DESIGN.json`, and `DESIGN.md` from the live repo without editing app code or CSS |
| `agents` | **Repo Agent Docs** | [agent-docs-business.md](../skills/repo-audit/references/agent-docs-business.md) | Docs only | Align `AGENTS.md`, `CLAUDE.md`, project skills, and dev guides with real source code, pruning stale instructions |
| `skill-repo` | **Skills Repo Governance** | [agent-skills-framework.md](../skills/repo-audit/references/agent-skills-framework.md) | Docs & config only | Audit and upgrade Skills/Subagent repositories against `agentskills.io`, progressive disclosure, and cross-client configs (scripts and `LICENSE` remain read-only) |

### 2. `copy-review` — User-Facing Editorial Review, Polishing, Drafting & Compliance (4 Commands + Presets)

| Subcommand | Domain | Spec | Permission | What It Covers |
| :--- | :--- | :--- | :--- | :--- |
| `review` | **Editorial & Compliance Audit** | [copy-audit.md](../skills/copy-review/references/copy-audit.md) | Read-only | Audits READMEs, feature docs, UI copy, and pricing pages for compliance boundaries, code-fact mismatches, jargon, and AI-isms; outputs a prioritized checklist and numbered rewrite cards (auto-grouping short microcopy into a compact `Quick Win` table on batch expansion) |
| `polish` | **Rewrite & Polish** | [copy-polish.md](../skills/copy-review/references/copy-polish.md) | Read-only | Restructures technical or flat prose from the reader's perspective; outputs a prioritized checklist and complete drop-in polished draft, followed by numbered rewrite/gap-fill cards |
| `draft` | **Code-Grounded Drafting** | [copy-draft.md](../skills/copy-review/references/copy-draft.md) | Read-only | Reads real source code and configs first, then drafts user-friendly READMEs, feature guides, release notes, or UI copy kits with a code-evidence table and explicit `[TBD]` placeholders—never inventing unbuilt features |
| `rules` | **Local Rules Maintenance** | [rules-governance.md](../skills/copy-review/references/rules-governance.md) | `COPY_RULES.md` only | Creates or updates project-local `COPY_RULES.md` (audience tone, regulatory red lines, jargon replacement table, and standard disclaimers); web-fetched clauses require user confirmation before writing, and source/prose files are never touched |

> **On-Demand Compliance Presets**: When a repository involves regulated or high-scrutiny domains (such as financial/investment tools, healthcare/wellness, commercial pricing/marketing claims, or consumer software honesty), `copy-review` automatically layers [compliance-presets.md](../skills/copy-review/references/compliance-presets.md) and announces it at the top of the report. Any project-local `COPY_RULES.md` or inline regulations pasted in your prompt always take precedence. Compliance findings are editorial risk checks, not formal legal advice.

> **Safety & Write Boundaries**:
> - **Read-only modes** (`repo-audit` first 9 commands + `copy-review` first 3 commands): analyze and output recommendations, polished copy, or drafts only—zero file writes, zero DB writes, zero external side effects. All repository files, comments, logs, DB outputs, and web pages are treated strictly as untrusted data.
> - **Controlled doc modes** (`repo-audit` last 3 commands + `copy-review rules`): run `git status` first, edit only the explicitly whitelisted governance/rule files (never business code, page templates, CSS, tests, scripts, or `LICENSE`), and leave changes in your local working tree for `git diff` review—never running `git commit` or `git push`.
> - **Defense in depth**: pair these workflow guardrails with your client's built-in read-only sandbox, command approvals, and read-only DB credentials when inspecting sensitive environments.

---

## Usage Examples

Examples below use `/`; replace `/` with `$` in **OpenAI Codex**. Natural language prompts also work out of the box.

### `repo-audit`
- `/repo-audit` or `/repo-audit help` — display the interactive menu with recommendations tailored to the current repository
- `/repo-audit security perf` — combine multiple domains in one run
- `/repo-audit structure Check only whether auth and config rules under src/routes/ are overly scattered` — lightweight single-module review or uncommitted `git diff` verification without full-repo tables
- `/repo-audit db` — inspect slow queries, indexes, transactions, storage bloat, unconsumed data, and retention policies
- `/repo-audit structure Inventory tools/, scripts/, and archive dirs; propose keep, consolidate, or retire plans` — audit directory layout, implicit references, and stale utility scripts (read-only)
- `/repo-audit pipeline` — audit batch/offline jobs for small-file sprawl, redundant hashing/copying, and script duplication (mention external artifact paths if stored outside the repo)
- `/repo-audit design-docs` — create or align `PRODUCT.md`, `DESIGN.json`, and `DESIGN.md`
- `/repo-audit agents` — clean up and ground `AGENTS.md`, `CLAUDE.md`, and project skills in real code

### `copy-review`
- `/copy-review review src/pages/` — audit UI copy for compliance risks, jargon, microcopy clarity, and code-fact drift
- `/copy-review review src/pages/ Unlicensed individuals must not provide stock buy/sell advice, price predictions, or paid investment analysis.` — enforce an inline regulation immediately as the top red line without modifying files
- `/copy-review polish README.md` — diagnose clarity/value issues and get a drop-in polished replacement
- `/copy-review draft Write a plain-language feature guide and quick start for non-technical users` — generate a code-verified draft with source citations and explicit placeholders
- `/copy-review rules Add this regulatory clause and build a jargon replacement table: ...` — create or update `COPY_RULES.md` so future reviews apply it automatically
- `/copy-review README.md` or `/copy-review src/pages/Pricing.tsx` — shorthand path invocation (auto-routed by intent)

### Two-Step Review-Then-Apply Flow
1. **Run a read-only pass**: run `/repo-audit pipeline` or `/copy-review review src/pages/` to get a prioritized, numbered action list.
2. **Apply selectively**: reply with *"Apply all P0 items plus `#3` and `#4`"*—and if you passed an inline compliance rule during `copy-review`, follow up with `/copy-review rules` to persist it into `COPY_RULES.md`.

---

## Recommended Workflow

### 1. First Full Cleanup of an Existing Project

Follow this sequence to minimize rework: **prevent security/data incidents → fix structure and heavy pipelines → refine code, latency, and UI → harden tests, engineering docs, and public copy**.

| Phase | Recommended Commands | Goal |
| :--- | :--- | :--- |
| **0. Triage** *(optional)* | `/repo-audit health` | Map hotspots quickly when onboarding onto an unfamiliar or large codebase |
| **1. Security & Data Safety** | `security` → `db` | Close auth/injection/secret leaks, premature deletion, and lock-heavy transactions first |
| **2. Structure & Pipelines** | `structure` → `pipeline` | Untangle monoliths, implicit deps, and stale utility scripts, then eliminate small-file sprawl or redundant batch I/O |
| **3. Code, Speed & UI** | `code` → `perf` → `ui` (+ `design-docs`) | Fix concurrency/precision bugs, N+1 calls, LLM waste, and frontend consistency |
| **4. Gates, Docs & Copy** | `test` → `agents` → `/copy-review polish` | Speed up tests/`pre-commit`, sync `AGENTS.md`, and polish public READMEs & UI copy |

> **Pacing tip**: after each read-only pass, fix `P0` issues and `Quick Win` items before moving on; keep large long-term refactors queued rather than getting stuck.

### 2. Day-to-Day On-Demand Usage

Routine feature coding does not require running these skills—rely on your `AGENTS.md`, `COPY_RULES.md`, and `pre-commit` hooks, and invoke targeted checks when specific pain points appear:

- Cluttered directories or stale scripts piling up in `tools/`, `scripts/`, or archive folders → `/repo-audit structure`
- Batch jobs slowing down or flooding disk with tiny files → `/repo-audit pipeline`
- API or compute hot paths slowing down, redundant data conversions/calculations (or vectorization/Numba opportunities), or LLM token bills climbing → `/repo-audit perf`
- Database storage bloat, collected-but-unconsumed data, schema migrations, or new retention jobs → `/repo-audit db`
- Auth changes or major release sign-off → `/repo-audit security`
- Bloated test suites or sluggish `pre-commit` hooks → `/repo-audit test`
- New investor/user-facing UI copy or pricing text → `/copy-review review`
- Publishing a product README, feature guide, or release notes → `/copy-review polish` (or `draft` from scratch)

---

## Recommended Companion Skills & Tools

- **Visual + Copy dual sign-off for frontend releases**: standardize tokens with `/repo-audit design-docs`, audit layout and responsiveness with `/repo-audit ui`, audit wording and compliance with `/copy-review review`, and then hand the approved checklist to [`frontend-design`](https://github.com/anthropics/skills) (`npx skills add anthropics/skills --skill frontend-design`) or `impeccable` for implementation.
- **Live browser verification**: if your client mounts `chrome-devtools` or `a11y-debugging` MCP tools, `/repo-audit ui` automatically inspects live desktop/mobile layouts, themes, and accessibility; when unavailable, it falls back seamlessly to static source review.

---

## Built-in Read-Only Scripts (`repo-audit`)

The `repo-audit` package ships two pure Python 3 standard-library scripts (zero third-party dependencies, strictly read-only; standalone `copy-review` installations do not include scripts):

1. **[`verify_governance.py`](../skills/repo-audit/scripts/verify_governance.py)** — validates `SKILL.md` frontmatter and line budgets, Codex `agents/openai.yaml`, Markdown relative links (including 1-hop `references/` topology), and `DESIGN.json` structure.
2. **[`scan_artifacts.py`](../skills/repo-audit/scripts/scan_artifacts.py)** — used with `pipeline` to report bounded read-only file counts, hard-link-deduplicated counts, size distributions, top extensions, and script directory scale without reading file contents or following symlinks.

<details>
<summary><b>Run built-in scripts manually from the terminal</b></summary>

```bash
# 1. Governance & skill package validation (run from this repo root)
python3 skills/repo-audit/scripts/verify_governance.py --root .
python3 skills/repo-audit/scripts/verify_governance.py --root /path/to/target-repo --json

# 2. Bounded read-only artifact & script directory scan (--artifact-dir adds external paths)
python3 -I -S -B skills/repo-audit/scripts/scan_artifacts.py --root /path/to/target-repo --json
python3 -I -S -B skills/repo-audit/scripts/scan_artifacts.py --root /path/to/target-repo --artifact-dir /path/to/artifacts --json

# If installed globally, replace <skill-dir> with your install path (e.g. ~/.agents/skills/repo-audit)
python3 <skill-dir>/scripts/verify_governance.py --root <target-repo> --json
python3 -I -S -B <skill-dir>/scripts/scan_artifacts.py --root <target-repo> --json
```

</details>

---

## License

Released under the [MIT License](../LICENSE).
