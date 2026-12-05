<div align="center">

# repo-audit-skills

**أدوات تدقيق مستودعات للقراءة فقط ومراجعة المحتوى والامتثال الموجّه للمستخدمين لوكلاء البرمجة بالذكاء الاصطناعي**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../LICENSE)
[![Agent Skills Spec](https://img.shields.io/badge/Spec-agentskills.io-10B981.svg)](https://agentskills.io)
[![Skills](https://img.shields.io/badge/Skills-repo--audit%20%7C%20copy--review-6366F1.svg)](#المهارات-المتضمنة)

متوافق مع **OpenAI Codex · Claude Code · Gemini CLI · Antigravity · Cursor** وباقي عملاء Agent Skills

[简体中文](../README.md) · [English](README.en.md) · [Español](README.es.md) · [Français](README.fr.md) · [Русский](README.ru.md) · **العربية**

[البدء السريع](#البدء-السريع) · [المهارات المتضمنة](#المهارات-المتضمنة) · [أمثلة الاستخدام](#أمثلة-الاستخدام) · [سير العمل الموصى به](#سير-العمل-الموصى-به) · [السكربتات المدمجة](#السكربتات-المدمجة-للقراءة-فقط-repo-audit)

</div>

---

## لماذا `repo-audit-skills`؟

**عندما تطلب من الذكاء الاصطناعي «راجع مشروعي» أو «حسّن نصوص الصفحة» دون مهارات مخصّصة، غالباً ما تواجه:**
- **تعديلات غير مقصودة**: يغيّر الوكيل الشيفرة أو النصوص أثناء المراجعة، مما يصعّب التحقق والتراجع.
- **ضجيج بدلاً من القيمة**: ملاحظات أسلوبية هامشية تُخفي مخاطر حقيقية مثل ثغرات الصلاحيات أو استعلامات SQL البطيئة أو تضخّم الملفات الصغيرة أو عبارات مخالفة للأنظمة.
- **مصطلحات تقنية معقّدة**: تبدو ملفات `README.md` وصفحات المنتج كمذكرات معمارية داخلية أو عبارات ذكاء اصطناعي جوفاء بدل لغة واضحة يفهمها المستخدم العادي أو المستثمر.
- **تضخّم السياق**: تكديس جميع قواعد الهندسة والكتابة في موجه واحد يستهلك التوكنات ويولّد تعليمات متعارضة.

**مع `repo-audit-skills`:**
- **حزمتان مستقلتان يمكن تثبيت كل منهما بمفرده أو معاً**: تغطي [`repo-audit`](../skills/repo-audit/SKILL.md) فحص الشيفرة ومخططات إعادة الهيكلة ووثائق الهندسة، بينما تتولّى [`copy-review`](../skills/copy-review/SKILL.md) المراجعة التحريرية والصقل وكتابة المسودات انطلاقاً من الشيفرة وفحص الامتثال.
- **فصل صارم بين القراءة والكتابة**: أوضاع التدقيق والمراجعة والصقل والمسودات لا تعدّل أي ملف إطلاقاً؛ بل تقدّم مقترحات مرقّمة ومرتّبة حسب الأولوية لتختار بنفسك ما يُطبّق.
- **تحميل عند الحاجة وأدلة من الشيفرة الفعلية**: يحمّل كل أمر دليله الخاص فقط، وتستند جميع النتائج إلى الملفات والإعدادات والأوامر الحقيقية دون تخمين.

---

## البدء السريع

### 1. التثبيت عبر Skills CLI (موصى به)

```bash
# تثبيت جميع المهارات في هذا المستودع (repo-audit + copy-review)
npx skills add martincz/repo-audit-skills -g

# أو تثبيت المهارة التي تحتاجها فقط (-y لتجاوز التأكيد)
npx skills add martincz/repo-audit-skills --skill repo-audit -g -y
npx skills add martincz/repo-audit-skills --skill copy-review -g -y
```

<details>
<summary><b>التثبيت اليدوي بالربط الرمزي أو النسخ (Codex · Claude Code · Gemini CLI · Antigravity)</b></summary>

اربط أو انسخ `skills/repo-audit` و/أو `skills/copy-review` إلى مجلد المهارات في عميلك (كلا الحزمتين مستقلتان وتتضمنان ملف `agents/openai.yaml` الخاص بـ Codex):

- **المسار العام المشترك (OpenAI Codex / Gemini CLI / Antigravity، موصى به)**: `~/.agents/skills/<skill-name>` (له أولوية على `~/.gemini/skills/` في Gemini CLI)
- **للمشروع الحالي فقط**:
  ```bash
  mkdir -p .agents/skills
  ln -s /path/to/repo-audit-skills/skills/repo-audit .agents/skills/repo-audit
  ln -s /path/to/repo-audit-skills/skills/copy-review .agents/skills/copy-review
  ```
- **المسارات الخاصة بكل عميل أو القديمة** (استبدل `<skill-name>` بـ `repo-audit` أو `copy-review`):
  - **Claude Code**: `~/.claude/skills/<skill-name>`
  - **Gemini CLI**: `~/.gemini/skills/<skill-name>`
  - **Antigravity**: `~/.gemini/config/skills/<skill-name>`
  - **OpenAI Codex (المسار القديم)**: `~/.codex/skills/<skill-name>`

</details>

### 2. شغّل أمرك الأول

استخدم `/repo-audit` أو `/copy-review` في العملاء الداعمين لأوامر الشرطة المائلة؛ وفي **OpenAI Codex** استبدل `/` بـ `$` (`$repo-audit`، `$copy-review`) لأن طرفية Codex تعترض أوامر `/` غير المسجّلة:

```text
/repo-audit                    # فتح القائمة التفاعلية مع توصيات تناسب المستودع الحالي
/repo-audit health             # فحص شامل سريع للقراءة فقط عبر 6 محاور
/copy-review polish README.md  # تشخيص المصطلحات والوضوح + نسخة مصقولة كاملة جاهزة للاستبدال
/copy-review review src/pages/ # فحص نصوص الواجهة من حيث الامتثال والوضوح ومطابقة الشيفرة
```

---

## المهارات المتضمنة

### 1. `repo-audit` — تدقيق المستودع ومخططات إعادة الهيكلة ووثائق الهندسة (12 أمراً)

| الأمر الفرعي | المجال | الدليل | الصلاحية | نطاق الفحص |
| :--- | :--- | :--- | :--- | :--- |
| `health` | **الفحص الشامل** | [health-check.md](../skills/repo-audit/references/health-check.md) | قراءة فقط | تقييم سريع عبر 6 محاور (الأمان، جودة الشيفرة، الأداء، البنية، الاختبارات، الأدوات) لتحديد الأولويات |
| `security` | **حدود الأمان** | [security-boundary.md](../skills/repo-audit/references/security-boundary.md) | قراءة فقط | الصلاحيات وIDOR متعدد المستأجرين، تسريب الأسرار والسجلات، الحقن/SSRF/اختراق المسارات، الويب هوك، سلسلة CI وصلاحيات أدوات الذكاء الاصطناعي |
| `code` | **جودة الشيفرة** | [code-quality.md](../skills/repo-audit/references/code-quality.md) | قراءة فقط | سباقات التزامن، إخفاء الأخطاء، الدقة العددية، تسرب الموارد وإزالة التجريد المفرط غير الضروري |
| `structure` | **بنية الوحدات** | [module-structure.md](../skills/repo-audit/references/module-structure.md) | قراءة فقط | ترتيب مجلدات `utils/` المتضخمة، تقسيم الملفات الضخمة، دمج الملفات المفتّتة ووضع مخطط DAG دون تغيير المنطق |
| `ui` | **واجهة المستخدم** | [frontend-ui-audit.md](../skills/repo-audit/references/frontend-ui-audit.md) | قراءة فقط | انقلاب التسلسل البصري، تداخل البطاقات، الألوان والمسافات الثابتة، السمات، الاستجابة، إمكانية الوصول وCLS مقارنة بـ `PRODUCT.md`/`DESIGN.json`/`DESIGN.md` |
| `db` | **قواعد البيانات** | [database-audit.md](../skills/repo-audit/references/database-audit.md) | قراءة فقط | استعلامات SQL البطيئة، الفهارس المفقودة، المعاملات الطويلة، التكرار الآمن، تضخّم الجداول/الفهارس، البيانات المجمّعة دون استهلاك، الجداول/المجلدات غير المدارة وفترات الاحتفاظ عبر البيئات |
| `perf` | **أداء التطبيق** | [app-performance.md](../skills/repo-audit/references/app-performance.md) | قراءة فقط | حلقات N+1 للشبكة وقواعد البيانات، حظر حلقة الأحداث، الاستعلامات المكررة، تحميل الملفات الضخمة في الذاكرة، عواصف إعادة المحاولة وهدر توكنات LLM |
| `pipeline` | **المعالجة الدفعية والبيانات** | [pipeline-efficiency.md](../skills/repo-audit/references/pipeline-efficiency.md) | قراءة فقط | تضخّم الملفات الصغيرة، تكرار التجزئة والنسخ، الكتابة المتكررة على القرص، تجاوز المحركات السريعة، تكاثر السكربتات ومقترحات موجزة لـ `AGENTS.md` |
| `test` | **الاختبارات والبوابات** | [test-and-gates.md](../skills/repo-audit/references/test-and-gates.md) | قراءة فقط | جرد حجم الاختبارات وأزمنتها، تنظيف الاختبارات الهشّة والمكررة و`sleep` الثابتة والاختبارات البطيئة قبل الإصدار، سد فجوات التغطية وتسريع `pre-commit` وبوابات الإصدار |
| `design-docs` | **مواصفات التصميم** | [frontend-design-docs.md](../skills/repo-audit/references/frontend-design-docs.md) | وثائق فقط | إنشاء أو توحيد `PRODUCT.md` و`DESIGN.json` و`DESIGN.md` من المشروع الفعلي دون المساس بالشيفرة أو CSS |
| `agents` | **وثائق وكلاء المشروع** | [agent-docs-business.md](../skills/repo-audit/references/agent-docs-business.md) | وثائق فقط | مواءمة `AGENTS.md` و`CLAUDE.md` ومهارات المشروع والأدلة مع الشيفرة الحقيقية وإزالة التعليمات القديمة |
| `skill-repo` | **مستودعات المهارات** | [agent-skills-framework.md](../skills/repo-audit/references/agent-skills-framework.md) | وثائق وإعدادات فقط | تدقيق وترقية مستودعات Skills/Subagents وفق `agentskills.io` والتحميل التدريجي وإعدادات العملاء (تبقى السكربتات و`LICENSE` للقراءة فقط) |

### 2. `copy-review` — المراجعة التحريرية والصقل والكتابة والامتثال للمستخدمين (4 أوامر + ملفات قطاعية)

| الأمر الفرعي | المجال | الدليل | الصلاحية | نطاق الفحص |
| :--- | :--- | :--- | :--- | :--- |
| `review` | **التدقيق التحريري والامتثال** | [copy-audit.md](../skills/copy-review/references/copy-audit.md) | قراءة فقط | يفحص `README.md` وصفحات المنتج والأسعار من حيث خطوط الامتثال الحمراء، ومطابقة الشيفرة، والمصطلحات المعقّدة وعبارات الذكاء الاصطناعي؛ ويُخرج قائمة أولويات وبطاقات تعديل مرقّمة (مع تجميع العبارات القصيرة في جدول `Quick Win` مختصر عند العرض الجماعي) |
| `polish` | **إعادة الصياغة والصقل** | [copy-polish.md](../skills/copy-review/references/copy-polish.md) | قراءة فقط | يعيد تنظيم النصوص التقنية أو الجافة من منظور القارئ؛ يقدّم قائمة أولويات ونسخة مصقولة كاملة جاهزة للاستبدال، تليها بطاقات تشخيص مرقّمة في الأسفل |
| `draft` | **مسودة مستندة إلى الشيفرة** | [copy-draft.md](../skills/copy-review/references/copy-draft.md) | قراءة فقط | يقرأ الشيفرة والإعدادات الفعلية أولاً ثم يكتب `README.md` أو دليل ميزات أو ملاحظات إصدار أو حزمة نصوص واجهة مع جدول أدلة الشيفرة وعناصر `[TBD]` الصريحة دون اختلاق ميزات غير موجودة |
| `rules` | **صيانة قائمة القواعد المحلية** | [rules-governance.md](../skills/copy-review/references/rules-governance.md) | `COPY_RULES.md` فقط | ينشئ أو يحدّث `COPY_RULES.md` في المشروع (النبرة، الخطوط الحمراء النظامية، جدول استبدال المصطلحات، عبارات إخلاء المسؤولية)؛ وتُعرض البنود المستخرجة من الروابط لتأكيدك قبل الحفظ دون المساس بالشيفرة أو النصوص |

> **ملفات الامتثال القطاعية عند الحاجة**: عندما يتصل المشروع بمجال منظّم أو حساس (أدوات المال والاستثمار، الصحة، التسعير والتسويق التجاري، أو صدق وصف البرمجيات)، يفعّل `copy-review` تلقائياً [compliance-presets.md](../skills/copy-review/references/compliance-presets.md) ويعلن ذلك في أعلى التقرير. وتبقى الأولوية القصوى دائماً لملف `COPY_RULES.md` المحلي وأي نص نظامي تلصقه في رسالتك. هذه النتائج فحص تحريري وقائي ولا تُعدّ استشارة قانونية رسمية.

> **حدود الأمان والكتابة**:
> - **أوضاع القراءة فقط** (أول 9 أوامر في `repo-audit` + أول 3 أوامر في `copy-review`): تحلّل وتقترح فقط دون تعديل أي ملف أو الكتابة في قواعد البيانات أو إحداث آثار خارجية، وتعامل كل الشيفرات والنصوص والسجلات وصفحات الويب كبيانات غير موثوقة.
> - **أوضاع الوثائق المضبوطة** (آخر 3 أوامر في `repo-audit` + `copy-review rules`): تفحص `git status` أولاً، وتعدّل فقط ملفات الحوكمة أو القواعد المصرّح بها، وتترك التغييرات محلياً لمراجعتها عبر `git diff` دون تنفيذ `git commit` أو `git push`.
> - **الحماية المتعددة الطبقات**: في البيئات الحساسة، يُنصح بدمج هذه الضوابط مع وضع العزل للقراءة فقط وموافقات الأوامر وبيانات اعتماد قواعد البيانات للقراءة فقط في عميلك.

---

## أمثلة الاستخدام

تستخدم الأمثلة `/`؛ وفي **OpenAI Codex** استبدل `/` بـ `$`. كما يمكنك ببساطة طرح طلبك بلغة طبيعية.

### `repo-audit`
- `/repo-audit` أو `/repo-audit help` — عرض القائمة التفاعلية مع توصيات تناسب المستودع الحالي
- `/repo-audit security perf` — الجمع بين أكثر من محور في فحص واحد
- `/repo-audit db` — فحص الاستعلامات البطيئة والفهارس والمعاملات وتقليص حجم التخزين والبيانات غير المستهلكة وسياسات الاحتفاظ
- `/repo-audit pipeline` — فحص المهام الدفعية من تضخّم الملفات الصغيرة وتكرار النسخ والتجزئة وتكاثر السكربتات
- `/repo-audit design-docs` — إنشاء أو توحيد `PRODUCT.md` و`DESIGN.json` و`DESIGN.md`
- `/repo-audit agents` — تنظيم ومواءمة `AGENTS.md` و`CLAUDE.md` ومهارات المشروع مع الشيفرة الفعلية

### `copy-review`
- `/copy-review review src/pages/` — فحص نصوص الواجهة من حيث الامتثال والوضوح ومطابقة الشيفرة
- `/copy-review review src/pages/ لا يجوز للأفراد غير المرخّصين تقديم توصيات بيع أو شراء أسهم أو توقعات أسعار مقابل رسوم.` — تطبيق النص النظامي المُلصق فوراً كخط أحمر أعلى دون تعديل الملفات
- `/copy-review polish README.md` — تشخيص مشاكل الوضوح والقيمة والحصول على نسخة كاملة جاهزة للاستبدال
- `/copy-review draft اكتب دليل ميزات وبدء سريع بلغة بسيطة للمستخدمين غير التقنيين` — إنشاء مسودة موثّقة بالشيفرة الفعلية
- `/copy-review rules أضف هذا البند النظامي وأنشئ جدول استبدال المصطلحات: ...` — إنشاء أو تحديث `COPY_RULES.md` لتفعيله تلقائياً مستقبلاً
- `/copy-review README.md` أو `/copy-review src/pages/Pricing.tsx` — استدعاء مختصر بتمرير المسار مباشرة

### سير العمل الشائع من خطوتين
1. **شغّل فحصاً للقراءة فقط**: مثل `/repo-audit pipeline` أو `/copy-review review src/pages/` للحصول على قائمة مرقّمة ومرتّبة حسب الأولوية.
2. **طبّق ما توافق عليه فقط**: ردّ بعبارة مثل *«طبّق جميع بنود P0 بالإضافة إلى `#3` و`#4`»*؛ وإذا ألصقت قاعدة امتثال جديدة في `copy-review` يمكنك حفظها لاحقاً في `COPY_RULES.md` عبر `/copy-review rules`.

---

## سير العمل الموصى به

### 1. أول مراجعة شاملة لمشروع قائم

اتّبع هذا الترتيب لتقليل إعادة العمل: **الأمان والبيانات أولاً ← ثم البنية والمهام الثقيلة ← ثم الشيفرة والأداء والواجهة ← وأخيراً الاختبارات والوثائق والنصوص العامة**.

| المرحلة | الأوامر الموصى بها | الهدف |
| :--- | :--- | :--- |
| **0. الاستكشاف** *(اختياري)* | `/repo-audit health` | تحديد أبرز مواطن الخلل بسرعة عند استلام مشروع كبير أو غير مألوف |
| **1. الأمان والبيانات** | `security` ← `db` | إغلاق ثغرات الصلاحيات والحقن وتسريب الأسرار والحذف المبكر وقفْل الجداول |
| **2. البنية والمهام الدفعية** | `structure` ← `pipeline` | تفكيك الملفات الضخمة والاعتماديات الخفية وحل تضخّم الملفات الصغيرة وعمليات الإدخال/الإخراج المكررة |
| **3. الشيفرة والأداء والواجهة** | `code` ← `perf` ← `ui` (+ `design-docs`) | إصلاح التزامن والدقة وحلقات N+1 وهدر LLM وتوحيد اتساق الواجهة |
| **4. الاختبارات والوثائق والنصوص** | `test` ← `agents` ← `/copy-review polish` | تسريع الاختبارات و`pre-commit` وتحديث `AGENTS.md` وصقل `README.md` ونصوص الواجهة |

### 2. الاستخدام اليومي عند الحاجة

لا يتطلب التطوير الاعتيادي للميزات تشغيل هذه المهارات يدوياً؛ اعتمد على `AGENTS.md` و`COPY_RULES.md` و`pre-commit`، واستدعِ الفحص المحدّد عند ظهور حاجة فعلية:

- تباطؤ المهام الدفعية أو امتلاء القرص بملفات صغيرة → `/repo-audit pipeline`
- ارتفاع زمن استجابة API أو تكلفة توكنات LLM → `/repo-audit perf`
- تضخّم حجم قاعدة البيانات أو جمع بيانات غير مستهلكة أو ترحيل جداول ومهام تنظيف → `/repo-audit db`
- تعديل المصادقة أو المراجعة قبل إصدار رئيسي → `/repo-audit security`
- تضخّم الاختبارات أو بطء `pre-commit` → `/repo-audit test`
- نصوص واجهة أو تسعير جديدة موجّهة للمستخدمين أو المستثمرين → `/copy-review review`
- نشر `README.md` أو دليل ميزات أو ملاحظات إصدار → `/copy-review polish` (أو `draft` من الصفر)

---

## أدوات ومهارات مكمّلة موصى بها

- **مراجعة مزدوجة للواجهة (البصريات + النصوص والامتثال)**: ثبّت رموز التصميم عبر `/repo-audit design-docs`، وراجع التخطيط والاستجابة عبر `/repo-audit ui`، وافحص وضوح النصوص والامتثال عبر `/copy-review review`، ثم سلّم القائمة المعتمدة إلى [`frontend-design`](https://github.com/anthropics/skills) (`npx skills add anthropics/skills --skill frontend-design`) أو `impeccable` للتنفيذ.
- **الفحص الحي عبر المتصفح**: إذا وفّر عميلك أدوات MCP مثل `chrome-devtools` أو `a11y-debugging`، يفحص `/repo-audit ui` تلقائياً العرض الفعلي على سطح المكتب والهاتف والسمات وإمكانية الوصول؛ وعند عدم توفرها ينتقل تلقائياً إلى الفحص الساكن للشيفرة دون توقف.

---

## السكربتات المدمجة للقراءة فقط (`repo-audit`)

تتضمن حزمة `repo-audit` سكربتين بلغة Python 3 باستخدام المكتبة القياسية فقط (دون أي اعتماديات خارجية وللقراءة فقط تماماً؛ التثبيت المستقل لـ `copy-review` لا يتضمن سكربتات):

1. **[`verify_governance.py`](../skills/repo-audit/scripts/verify_governance.py)** — يتحقق من بيانات وحدود أسطر `SKILL.md` وملف `agents/openai.yaml` لـ Codex والروابط النسبية في Markdown وبنية `DESIGN.json`.
2. **[`scan_artifacts.py`](../skills/repo-audit/scripts/scan_artifacts.py)** — يُستخدم مع `pipeline` لإحصاء الملفات (مع إزالة تكرار الروابط الصلبة) وتوزيع الأحجام والامتدادات الشائعة وحجم مجلدات السكربتات دون قراءة المحتوى أو تتبّع الروابط الرمزية.

<details>
<summary><b>تشغيل السكربتات المدمجة يدوياً من الطرفية</b></summary>

```bash
# 1. التحقق من وثائق الحوكمة وحزم المهارات (من جذر هذا المستودع)
python3 skills/repo-audit/scripts/verify_governance.py --root .
python3 skills/repo-audit/scripts/verify_governance.py --root /path/to/target-repo --json

# 2. مسح محدود للقراءة فقط لمجلدات المخرجات والسكربتات (--artifact-dir لإضافة مسارات خارجية)
python3 -I -S -B skills/repo-audit/scripts/scan_artifacts.py --root /path/to/target-repo --json
python3 -I -S -B skills/repo-audit/scripts/scan_artifacts.py --root /path/to/target-repo --artifact-dir /path/to/artifacts --json

# عند التثبيت العام، استبدل <skill-dir> بمسار التثبيت (مثل ~/.agents/skills/repo-audit)
python3 <skill-dir>/scripts/verify_governance.py --root <target-repo> --json
python3 -I -S -B <skill-dir>/scripts/scan_artifacts.py --root <target-repo> --json
```

</details>

---

## الرخصة

مرخّص بموجب [رخصة MIT](../LICENSE).
