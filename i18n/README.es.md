<div align="center">

# repo-audit-skills

**Auditorías de repositorios en solo lectura y revisión editorial y de cumplimiento orientada a usuarios para agentes de programación con IA**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../LICENSE)
[![Agent Skills Spec](https://img.shields.io/badge/Spec-agentskills.io-10B981.svg)](https://agentskills.io)
[![Skills](https://img.shields.io/badge/Skills-repo--audit%20%7C%20copy--review-6366F1.svg)](#habilidades-incluidas)

Compatible con **OpenAI Codex · Claude Code · Gemini CLI · Antigravity · Cursor** y otros clientes de Agent Skills

[简体中文](../README.md) · [English](README.en.md) · **Español** · [Français](README.fr.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

[Inicio rápido](#inicio-rápido) · [Habilidades incluidas](#habilidades-incluidas) · [Ejemplos de uso](#ejemplos-de-uso) · [Flujo recomendado](#flujo-de-trabajo-recomendado) · [Scripts integrados](#scripts-integrados-de-solo-lectura-repo-audit)

</div>

---

## ¿Por qué usar `repo-audit-skills`?

**Sin habilidades especializadas de auditoría y redacción, pedirle a una IA que «revise mi repositorio» o «mejore el texto de la página» suele provocar:**
- **Ediciones no deseadas**: el agente modifica código fuente o textos a mitad de la revisión, dificultando la verificación y el retroceso.
- **Ruido en lugar de señal**: consejos genéricos de estilo ocultan riesgos críticos como fallos de autorización, consultas SQL lentas, explosión de archivos pequeños o frases que incumplen normativas.
- **Exceso de jerga técnica**: los archivos `README.md` y las páginas de producto suenan a especificaciones internas o clichés de IA en lugar de un lenguaje claro para usuarios o clientes.
- **Contexto sobrecargado**: meter todas las reglas de ingeniería y redacción en un solo prompt desperdicia tokens y genera contradicciones.

**Con `repo-audit-skills`:**
- **Dos paquetes independientes**: [`repo-audit`](../skills/repo-audit/SKILL.md) cubre auditorías de código, planos de refactorización y documentación de ingeniería; [`copy-review`](../skills/copy-review/SKILL.md) se encarga de la revisión editorial, pulido, redacción basada en código y cumplimiento normativo.
- **Separación estricta entre lectura y escritura**: los modos de auditoría, revisión, pulido y borrador nunca modifican archivos; entregan listas numeradas y priorizadas para que tú decidas qué aplicar.
- **Carga progresiva y evidencia en el código**: cada comando carga únicamente su especificación correspondiente y respalda cada hallazgo en archivos, configuraciones y comandos reales.

---

## Inicio rápido

### 1. Instalación con Skills CLI (recomendada)

```bash
# Instalar todas las habilidades del repositorio (repo-audit + copy-review)
npx skills add martincz/repo-audit-skills -g

# O instalar solo la que necesites (-y omite la confirmación)
npx skills add martincz/repo-audit-skills --skill repo-audit -g -y
npx skills add martincz/repo-audit-skills --skill copy-review -g -y
```

<details>
<summary><b>Instalación manual por enlace simbólico o copia (Codex · Claude Code · Gemini CLI · Antigravity)</b></summary>

Crea un enlace simbólico o copia `skills/repo-audit` y/o `skills/copy-review` en el directorio de habilidades de tu cliente (ambos paquetes son autónomos e incluyen `agents/openai.yaml` para Codex):

- **Ruta global compartida (OpenAI Codex / Gemini CLI / Antigravity, recomendada)**: `~/.agents/skills/<skill-name>` (tiene prioridad sobre `~/.gemini/skills/` en Gemini CLI)
- **Solo para el proyecto actual**:
  ```bash
  mkdir -p .agents/skills
  ln -s /path/to/repo-audit-skills/skills/repo-audit .agents/skills/repo-audit
  ln -s /path/to/repo-audit-skills/skills/copy-review .agents/skills/copy-review
  ```
- **Directorios específicos o heredados** (sustituye `<skill-name>` por `repo-audit` o `copy-review`):
  - **Claude Code**: `~/.claude/skills/<skill-name>`
  - **Gemini CLI**: `~/.gemini/skills/<skill-name>`
  - **Antigravity**: `~/.gemini/config/skills/<skill-name>`
  - **OpenAI Codex (heredado)**: `~/.codex/skills/<skill-name>`

</details>

### 2. Ejecuta tu primer comando

Usa `/repo-audit` o `/copy-review` en clientes con comandos de barra; en **OpenAI Codex**, sustituye `/` por `$` (`$repo-audit`, `$copy-review`), ya que la terminal de Codex intercepta comandos `/` no registrados:

```text
/repo-audit                    # Abre el menú interactivo con recomendaciones para tu repositorio
/repo-audit health             # Diagnóstico general de solo lectura en 6 dimensiones
/copy-review polish README.md  # Diagnostica jerga/claridad y entrega un borrador completo listo para pegar
/copy-review review src/pages/ # Audita textos de interfaz por cumplimiento, jerga y veracidad frente al código
```

---

## Habilidades incluidas

### 1. `repo-audit` — Auditoría de código, planos de refactorización y documentación técnica (12 comandos)

| Subcomando | Área | Especificación | Permisos | Qué cubre |
| :--- | :--- | :--- | :--- | :--- |
| `health` | **Diagnóstico general** | [health-check.md](../skills/repo-audit/references/health-check.md) | Solo lectura | Evaluación rápida en 6 áreas (seguridad, calidad, rendimiento, estructura, pruebas y configuración) para priorizar esfuerzos |
| `security` | **Seguridad** | [security-boundary.md](../skills/repo-audit/references/security-boundary.md) | Solo lectura | Autorización de acciones y recorte de datos SSR/carga inicial, IDOR multiinquilino, secretos y logs, inyección/SSRF/path traversal, webhooks, cadena CI y permisos de herramientas IA |
| `code` | **Calidad de código** | [code-quality.md](../skills/repo-audit/references/code-quality.md) | Solo lectura | Condiciones de carrera, errores silenciados, precisión numérica, fugas de recursos y eliminación de sobre-ingeniería |
| `structure` | **Estructura de módulos** | [module-structure.md](../skills/repo-audit/references/module-structure.md) | Solo lectura | Unificar reglas transversales dispersas (permisos, configuración, tareas programadas), ordenar directorios, `utils/` inflados, microarchivos y scripts acumulados para proponer integración, archivo o retirada |
| `ui` | **Interfaz frontend** | [frontend-ui-audit.md](../skills/repo-audit/references/frontend-ui-audit.md) | Solo lectura | Jerarquía visual invertida, coherencia de interacciones entre páginas, tarjetas anidadas, colores/espaciados fijos, temas, diseño adaptable, accesibilidad y CLS frente a `PRODUCT.md`/`DESIGN.json`/`DESIGN.md` |
| `db` | **Base de datos y ciclo de vida** | [database-audit.md](../skills/repo-audit/references/database-audit.md) | Solo lectura | Consultas lentas, índices faltantes, transacciones largas, idempotencia, inflación de tablas/índices, datos recopilados sin consumo, tablas/directorios sin dueño y ventanas de retención multientorno |
| `perf` | **Rendimiento de app** | [app-performance.md](../skills/repo-audit/references/app-performance.md) | Solo lectura | Bucles N+1 de red/BD, bloqueo del event loop, consultas y serializaciones redundantes en lote, recálculo invariante en bucles y cuellos de botella de cómputo, cargas completas en memoria, tormentas de reintentos y gasto innecesario de tokens LLM |
| `pipeline` | **Procesos por lotes y datos** | [pipeline-efficiency.md](../skills/repo-audit/references/pipeline-efficiency.md) | Solo lectura | Explosión de archivos pequeños, hash/copias repetidas, escrituras excesivas, abandono de motores rápidos, duplicación de scripts por lotes y sugerencias concisas para `AGENTS.md` |
| `test` | **Pruebas y controles** | [test-and-gates.md](../skills/repo-audit/references/test-and-gates.md) | Solo lectura | Gobernanza adaptada al tamaño: matrices compactas de contratos clave y reunificación de scripts sueltos en `tests/` para proyectos ligeros, o limpieza de pruebas frágiles/duplicadas y aceleración de `pre-commit` para suites pesadas |
| `design-docs` | **Guías de diseño** | [frontend-design-docs.md](../skills/repo-audit/references/frontend-design-docs.md) | Solo docs | Crear o unificar `PRODUCT.md`, `DESIGN.json` y `DESIGN.md` a partir del proyecto sin tocar código ni CSS |
| `agents` | **Documentación de agentes** | [agent-docs-business.md](../skills/repo-audit/references/agent-docs-business.md) | Solo docs | Alinear `AGENTS.md`, `CLAUDE.md`, habilidades locales y guías con el código real, eliminando instrucciones obsoletas |
| `skill-repo` | **Repositorios de Skills** | [agent-skills-framework.md](../skills/repo-audit/references/agent-skills-framework.md) | Solo docs y config | Auditar y actualizar repositorios de Skills/Subagents según `agentskills.io`, carga progresiva y configuración multicliente (scripts y `LICENSE` siguen en solo lectura) |

### 2. `copy-review` — Revisión editorial, pulido, redacción y cumplimiento para usuarios (4 comandos + perfiles)

| Subcomando | Área | Especificación | Permisos | Qué cubre |
| :--- | :--- | :--- | :--- | :--- |
| `review` | **Revisión y cumplimiento** | [copy-audit.md](../skills/copy-review/references/copy-audit.md) | Solo lectura | Audita `README.md`, páginas de producto y precios frente a normas, código real y jerga técnica; entrega una lista priorizada y tarjetas numeradas de corrección (agrupando textos cortos en una tabla compacta `Quick Win` al desplegar por lotes) |
| `polish` | **Reescritura y pulido** | [copy-polish.md](../skills/copy-review/references/copy-polish.md) | Solo lectura | Reorganiza textos técnicos o planos desde el punto de vista del lector; entrega lista de prioridades, borrador completo listo para reemplazar y tarjetas numeradas de diagnóstico al final |
| `draft` | **Borrador desde el código** | [copy-draft.md](../skills/copy-review/references/copy-draft.md) | Solo lectura | Lee primero el código y la configuración reales para redactar manuales, `README.md`, notas de versión o textos de UI con tabla de evidencia y marcadores `[TBD]` explícitos |
| `rules` | **Reglas editoriales locales** | [rules-governance.md](../skills/copy-review/references/rules-governance.md) | Solo `COPY_RULES.md` | Crea o actualiza `COPY_RULES.md` en el proyecto (tono, tabla de términos y expresiones prohibidas, límites comerciales/normativos y puntos fijos de aviso); las cláusulas obtenidas de enlaces web requieren tu confirmación antes de guardarse |

> **Perfiles de cumplimiento bajo demanda**: cuando el proyecto implica precios/marketing comercial, salud, herramientas financieras o transparencia en páginas públicas de software, `copy-review` carga automáticamente [compliance-presets.md](../skills/copy-review/references/compliance-presets.md) y lo declara al inicio del informe. Tu `COPY_RULES.md` local y las reglas pegadas en el prompt siempre tienen prioridad. Los hallazgos normativos son controles editoriales preventivos y no constituyen asesoría legal formal.

> **Límites de seguridad y escritura**:
> - **Modos de solo lectura** (primeros 9 comandos de `repo-audit` + primeros 3 de `copy-review`): solo analizan y proponen cambios, sin editar archivos, escribir en bases de datos ni generar efectos secundarios externos. Todo código, texto, log o página web se trata como dato no confiable.
> - **Modos de documentación controlada** (últimos 3 de `repo-audit` + `copy-review rules`): verifican `git status`, editan únicamente los archivos de normas autorizados y dejan los cambios en tu copia local para revisar con `git diff`, sin ejecutar `git commit` ni `git push`.
> - **Defensa en profundidad**: en entornos sensibles, combínalo con el sandbox de solo lectura, aprobación de comandos y credenciales de solo lectura de tu cliente.

---

## Ejemplos de uso

Los ejemplos usan `/`; en **OpenAI Codex** reemplaza `/` por `$`. También puedes describir tu objetivo en lenguaje natural.

### `repo-audit`
- `/repo-audit` o `/repo-audit help` — abrir el menú interactivo con recomendaciones para el repositorio actual
- `/repo-audit security perf` — combinar varios dominios en una sola ejecución
- `/repo-audit structure Revisar solo si las reglas de permisos y configuración en src/routes/ están dispersas` — revisión focalizada de un módulo o verificación del `git diff` sin tablas de todo el repositorio
- `/repo-audit db` — revisar consultas lentas, índices, transacciones, adelgazamiento de almacenamiento, datos sin consumo y retención
- `/repo-audit structure Inventariar tools/, scripts/ y archivos; proponer qué conservar, consolidar o retirar` — auditar estructura de directorios, referencias implícitas y herramientas obsoletas (solo lectura)
- `/repo-audit pipeline` — auditar procesos por lotes por archivos pequeños, copias/hashes repetidos y scripts duplicados
- `/repo-audit design-docs` — crear o unificar `PRODUCT.md`, `DESIGN.json` y `DESIGN.md`
- `/repo-audit agents` — limpiar y alinear `AGENTS.md`, `CLAUDE.md` y habilidades locales con el código real

### `copy-review`
- `/copy-review review src/pages/` — auditar textos de interfaz por cumplimiento, jerga, claridad y coherencia con el código
- `/copy-review review src/pages/ Los botones de prueba gratuita deben indicar el precio de renovación y cómo cancelar; prohibido usar «n.º 1» o «100 % garantizado» sin pruebas.` — aplicar una regla puntual como línea roja prioritaria sin modificar archivos
- `/copy-review polish README.md` — diagnosticar problemas de claridad y obtener una versión pulida lista para sustituir
- `/copy-review draft Redacta una guía de funciones e inicio rápido en lenguaje claro para usuarios no técnicos` — generar un borrador respaldado por el código real
- `/copy-review rules Añade esta regla editorial y organiza la tabla de términos y jerga: ...` — crear o actualizar `COPY_RULES.md` para futuras revisiones
- `/copy-review README.md` o `/copy-review src/pages/Pricing.tsx` — acceso directo indicando solo la ruta

### Flujo habitual en 2 pasos
1. **Ejecuta una pasada de solo lectura**: lanza `/repo-audit pipeline` o `/copy-review review src/pages/` para obtener una lista numerada y priorizada.
2. **Aplica solo lo que apruebes**: responde *«Aplica todos los P0 y los puntos `#3` y `#4`»*; si incluiste una norma nueva en `copy-review`, puedes guardarla después con `/copy-review rules` en `COPY_RULES.md`.

---

## Flujo de trabajo recomendado

### 1. Primera puesta a punto de un proyecto existente

Sigue este orden para evitar retrabajo: **seguridad y datos → estructura y procesos pesados → código, latencia e interfaz → pruebas, documentación técnica y textos públicos**.

| Fase | Comandos recomendados | Objetivo |
| :--- | :--- | :--- |
| **0. Diagnóstico** *(opcional)* | `/repo-audit health` | Detectar rápido los puntos críticos en un repositorio grande o desconocido |
| **1. Seguridad y datos** | `security` → `db` | Cerrar fallos de autorización, inyecciones, secretos, borrados prematuros y bloqueos en BD |
| **2. Estructura y pipelines** | `structure` → `pipeline` | Desenredar monolitos, dependencias implícitas y scripts obsoletos, y luego corregir archivos pequeños o E/S redundante |
| **3. Código, velocidad y UI** | `code` → `perf` → `ui` (+ `design-docs`) | Corregir concurrencia/precisión, llamadas N+1, gasto de tokens LLM y consistencia visual |
| **4. Pruebas, docs y textos** | `test` → `agents` → `/copy-review polish` | Acelerar pruebas/`pre-commit`, actualizar `AGENTS.md` y pulir `README.md` y textos de UI |

### 2. Uso puntual en el día a día

En el desarrollo rutinario no hace falta invocar estas habilidades manualmente; confía en `AGENTS.md`, `COPY_RULES.md` y `pre-commit`, y lanza revisiones puntuales cuando surja un síntoma concreto:

- Directorios desordenados o scripts obsoletos acumulados en `tools/`, `scripts/` o carpetas de archivo → `/repo-audit structure`
- Procesos por lotes lentos o saturados de archivos pequeños → `/repo-audit pipeline`
- Aumento de latencia en API o cálculo, consultas/serializaciones repetidas en bucles o mayor consumo de tokens LLM → `/repo-audit perf`
- Crecimiento excesivo de la base de datos, datos recopilados sin uso, migraciones de esquema o tareas de purga → `/repo-audit db`
- Cambios en autenticación o revisión previa a un lanzamiento → `/repo-audit security`
- Pruebas lentas o `pre-commit` pesado → `/repo-audit test`
- Nuevos textos de interfaz, guías de bienvenida o páginas de precios para usuarios o clientes → `/copy-review review`
- Publicación de `README.md`, guía de funciones o notas de versión → `/copy-review polish` (o `draft` desde cero)

---

## Complementos recomendados

- **Doble revisión visual + editorial en frontend**: define tokens con `/repo-audit design-docs`, audita diseño y adaptabilidad con `/repo-audit ui`, verifica claridad y cumplimiento de textos con `/copy-review review` y pasa la lista aprobada a [`frontend-design`](https://github.com/anthropics/skills) (`npx skills add anthropics/skills --skill frontend-design`) o `impeccable`.
- **Verificación en navegador real**: si tu cliente tiene MCP de `chrome-devtools` o `a11y-debugging`, `/repo-audit ui` inspecciona vistas de escritorio/móvil, temas y accesibilidad en vivo; si no están disponibles, cambia automáticamente a análisis estático.

---

## Scripts integrados de solo lectura (`repo-audit`)

El paquete `repo-audit` incluye dos scripts en biblioteca estándar de Python 3 (sin dependencias externas y estrictamente de solo lectura; la instalación independiente de `copy-review` no incluye scripts):

1. **[`verify_governance.py`](../skills/repo-audit/scripts/verify_governance.py)** — valida encabezados y extensión de `SKILL.md`, `agents/openai.yaml` para Codex, enlaces relativos en Markdown y la estructura de `DESIGN.json`.
2. **[`scan_artifacts.py`](../skills/repo-audit/scripts/scan_artifacts.py)** — apoya a `pipeline` midiendo recuentos de archivos (con deduplicación de hard links), distribución de tamaños, extensiones frecuentes y escala de scripts sin leer contenidos ni seguir enlaces simbólicos.

<details>
<summary><b>Ejecutar los scripts manualmente desde la terminal</b></summary>

```bash
# 1. Validación de documentación y paquetes de habilidades (desde la raíz de este repositorio)
python3 skills/repo-audit/scripts/verify_governance.py --root .
python3 skills/repo-audit/scripts/verify_governance.py --root /path/to/target-repo --json

# 2. Escaneo acotado en solo lectura de artefactos y scripts (--artifact-dir añade rutas externas)
python3 -I -S -B skills/repo-audit/scripts/scan_artifacts.py --root /path/to/target-repo --json
python3 -I -S -B skills/repo-audit/scripts/scan_artifacts.py --root /path/to/target-repo --artifact-dir /path/to/artifacts --json

# En instalación global, sustituye <skill-dir> por tu ruta (p. ej. ~/.agents/skills/repo-audit)
python3 <skill-dir>/scripts/verify_governance.py --root <target-repo> --json
python3 -I -S -B <skill-dir>/scripts/scan_artifacts.py --root <target-repo> --json
```

</details>

---

## Licencia

Distribuido bajo la [Licencia MIT](../LICENSE).
