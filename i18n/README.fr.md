<div align="center">

# repo-audit-skills

**Audits de dépôts en lecture seule et relecture éditoriale / conformité orientée utilisateurs pour agents de développement IA**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../LICENSE)
[![Agent Skills Spec](https://img.shields.io/badge/Spec-agentskills.io-10B981.svg)](https://agentskills.io)
[![Skills](https://img.shields.io/badge/Skills-repo--audit%20%7C%20copy--review-6366F1.svg)](#compétences-incluses)

Compatible avec **OpenAI Codex · Claude Code · Gemini CLI · Antigravity · Cursor** et les autres clients Agent Skills

[简体中文](../README.md) · [English](README.en.md) · [Español](README.es.md) · **Français** · [Русский](README.ru.md) · [العربية](README.ar.md)

[Démarrage rapide](#démarrage-rapide) · [Compétences incluses](#compétences-incluses) · [Exemples d'utilisation](#exemples-dutilisation) · [Parcours recommandé](#parcours-recommandé) · [Scripts intégrés](#scripts-intégrés-en-lecture-seule-repo-audit)

</div>

---

## Pourquoi utiliser `repo-audit-skills` ?

**Sans compétences dédiées d'audit et de relecture, demander à une IA « d'auditer mon dépôt » ou « d'améliorer les textes de ma page » conduit souvent à :**
- **Modifications involontaires** : l'agent réécrit du code ou des textes en plein audit, compliquant la relecture et le retour arrière.
- **Faible rapport signal/bruit** : des remarques stylistiques accessoires masquent des risques majeurs tels que failles d'autorisation, requêtes SQL lentes, prolifération de petits fichiers ou formulations non conformes.
- **Jargon technique excessif** : les `README.md` et pages produit ressemblent à des notes d'architecture interne ou à des formules IA creuses plutôt qu'à un langage clair pour des utilisateurs ou clients.
- **Contexte saturé** : empiler toutes les règles d'ingénierie et de rédaction dans un seul prompt gaspille des tokens et crée des contradictions.

**Avec `repo-audit-skills` :**
- **Deux paquets indépendants** : [`repo-audit`](../skills/repo-audit/SKILL.md) couvre la santé du code, les plans de refactorisation et la documentation technique ; [`copy-review`](../skills/copy-review/SKILL.md) prend en charge la relecture éditoriale, la réécriture, la rédaction ancrée dans le code et les contrôles de conformité.
- **Séparation stricte lecture / écriture** : les modes d'audit, de relecture, d'amélioration et de rédaction ne modifient jamais vos fichiers ; ils livrent des propositions numérotées et priorisées à valider à la carte.
- **Chargement progressif et preuves dans le code** : chaque commande charge uniquement sa propre procédure et s'appuie sur les fichiers, configurations et commandes réels.

---

## Démarrage rapide

### 1. Installer via Skills CLI (recommandé)

```bash
# Installer toutes les compétences de ce dépôt (repo-audit + copy-review)
npx skills add martincz/repo-audit-skills -g

# Ou installer uniquement celle dont vous avez besoin (-y ignore la confirmation)
npx skills add martincz/repo-audit-skills --skill repo-audit -g -y
npx skills add martincz/repo-audit-skills --skill copy-review -g -y
```

<details>
<summary><b>Installation manuelle par lien symbolique ou copie (Codex · Claude Code · Gemini CLI · Antigravity)</b></summary>

Créez un lien symbolique ou copiez `skills/repo-audit` et/ou `skills/copy-review` dans le répertoire de compétences de votre client (les deux paquets sont autonomes et incluent `agents/openai.yaml` pour Codex) :

- **Chemin global partagé (OpenAI Codex / Gemini CLI / Antigravity, recommandé)** : `~/.agents/skills/<skill-name>` (prioritaire sur `~/.gemini/skills/` dans Gemini CLI)
- **Installation locale au projet** :
  ```bash
  mkdir -p .agents/skills
  ln -s /path/to/repo-audit-skills/skills/repo-audit .agents/skills/repo-audit
  ln -s /path/to/repo-audit-skills/skills/copy-review .agents/skills/copy-review
  ```
- **Répertoires spécifiques ou anciens** (remplacez `<skill-name>` par `repo-audit` ou `copy-review`) :
  - **Claude Code** : `~/.claude/skills/<skill-name>`
  - **Gemini CLI** : `~/.gemini/skills/<skill-name>`
  - **Antigravity** : `~/.gemini/config/skills/<skill-name>`
  - **OpenAI Codex (ancien)** : `~/.codex/skills/<skill-name>`

</details>

### 2. Lancer votre première commande

Utilisez `/repo-audit` ou `/copy-review` dans les clients prenant en charge les commandes slash ; dans **OpenAI Codex**, remplacez `/` par `$` (`$repo-audit`, `$copy-review`) car le terminal Codex intercepte les commandes `/` non enregistrées :

```text
/repo-audit                    # Ouvre le menu interactif avec des recommandations adaptées au dépôt
/repo-audit health             # Lance un bilan global en lecture seule sur 6 axes
/copy-review polish README.md  # Diagnostique jargon/clarté et livre une version prête à remplacer
/copy-review review src/pages/ # Vérifie conformité, jargon et exactitude face au code dans vos pages UI
```

---

## Compétences incluses

### 1. `repo-audit` — Audits de code, plans de refactorisation et documentation technique (12 commandes)

| Sous-commande | Domaine | Spécification | Permissions | Périmètre |
| :--- | :--- | :--- | :--- | :--- |
| `health` | **Bilan global** | [health-check.md](../skills/repo-audit/references/health-check.md) | Lecture seule | Tri rapide sur 6 axes (sécurité, qualité, performances, structure, tests, outillage) pour identifier les priorités |
| `security` | **Sécurité** | [security-boundary.md](../skills/repo-audit/references/security-boundary.md) | Lecture seule | Autorisation d'action et filtrage des données SSR/charge initiale, IDOR multi-locataire, fuites de secrets/logs, injections/SSRF/path traversal, webhooks, chaîne CI et permissions IA |
| `code` | **Qualité du code** | [code-quality.md](../skills/repo-audit/references/code-quality.md) | Lecture seule | Concurrence, erreurs avalées, précision numérique, fuites de ressources et suppression de la sur-abstraction |
| `structure` | **Architecture modules** | [module-structure.md](../skills/repo-audit/references/module-structure.md) | Lecture seule | Regroupement des règles transverses dispersées (permissions, configuration, planification), réorganisation des répertoires, `utils/`, micro-fichiers et scripts accumulés avec plan de consolidation ou retrait |
| `ui` | **Interface frontend** | [frontend-ui-audit.md](../skills/repo-audit/references/frontend-ui-audit.md) | Lecture seule | Inversions de hiérarchie visuelle, cohérence des comportements interactifs entre pages, cartes imbriquées, styles codés en dur, thèmes, responsive, accessibilité et CLS face à `PRODUCT.md`/`DESIGN.json`/`DESIGN.md` |
| `db` | **Base de données** | [database-audit.md](../skills/repo-audit/references/database-audit.md) | Lecture seule | Requêtes lentes, index manquants, transactions longues, idempotence, gonflement des tables/index, données collectées non consommées, tables/répertoires orphelins et politiques de rétention multi-environnements |
| `perf` | **Performances app** | [app-performance.md](../skills/repo-audit/references/app-performance.md) | Lecture seule | Boucles N+1 réseau/BD, blocage de la boucle d'événements, requêtes et sérialisations redondantes par lot, recalculs invariants en boucle et goulots de calcul, chargements mémoire massifs, tempêtes de réessais et gaspillage de tokens LLM |
| `pipeline` | **Traitements batch & données** | [pipeline-efficiency.md](../skills/repo-audit/references/pipeline-efficiency.md) | Lecture seule | Prolifération de petits fichiers, hachages/copies répétés, écritures disque fréquentes, contournement des moteurs rapides, duplication de scripts batch et garde-fous concis pour `AGENTS.md` |
| `test` | **Tests et garde-fous** | [test-and-gates.md](../skills/repo-audit/references/test-and-gates.md) | Lecture seule | Approche adaptée au projet : matrices compactes de contrats clés et rapatriement des vérifications `scripts/` vers `tests/` pour les dépôts légers, ou élagage des tests fragiles/lents et accélération de `pre-commit` pour les grosses suites |
| `design-docs` | **Normes de design** | [frontend-design-docs.md](../skills/repo-audit/references/frontend-design-docs.md) | Docs uniquement | Créer ou harmoniser `PRODUCT.md`, `DESIGN.json` et `DESIGN.md` à partir du dépôt sans modifier le code ni le CSS |
| `agents` | **Docs d'agents projet** | [agent-docs-business.md](../skills/repo-audit/references/agent-docs-business.md) | Docs uniquement | Aligner `AGENTS.md`, `CLAUDE.md`, compétences locales et guides sur le code réel en retirant les consignes obsolètes |
| `skill-repo` | **Dépôts de Skills** | [agent-skills-framework.md](../skills/repo-audit/references/agent-skills-framework.md) | Docs & config uniquement | Auditer et moderniser les dépôts Skills/Subagents selon `agentskills.io`, chargement progressif et configs multi-clients (scripts et `LICENSE` restent en lecture seule) |

### 2. `copy-review` — Relecture éditoriale, amélioration, rédaction et conformité utilisateurs (4 commandes + profils)

| Sous-commande | Domaine | Spécification | Permissions | Périmètre |
| :--- | :--- | :--- | :--- | :--- |
| `review` | **Audit éditorial & conformité** | [copy-audit.md](../skills/copy-review/references/copy-audit.md) | Lecture seule | Audite `README.md`, pages produit et tarifs pour détecter risques réglementaires, écarts avec le code, jargon et tics IA ; produit une liste priorisée et des cartes numérotées de réécriture (regroupant les micro-textes en tableau compact `Quick Win` lors d'un déploiement par lots) |
| `polish` | **Réécriture & amélioration** | [copy-polish.md](../skills/copy-review/references/copy-polish.md) | Lecture seule | Restructure les textes trop techniques ou plats du point de vue du lecteur ; livre une liste priorisée et une version complète prête à copier-coller, suivies de cartes numérotées de diagnostic |
| `draft` | **Rédaction basée sur le code** | [copy-draft.md](../skills/copy-review/references/copy-draft.md) | Lecture seule | Lit d'abord le code et la config réels pour rédiger manuels, `README.md`, notes de version ou kits de textes UI avec tableau de preuves et marqueurs `[TBD]` explicites |
| `rules` | **Règles éditoriales locales** | [rules-governance.md](../skills/copy-review/references/rules-governance.md) | `COPY_RULES.md` uniquement | Crée ou met à jour `COPY_RULES.md` dans le dépôt (ton, table de terminologie et formulations interdites, limites commerciales/réglementaires et emplacements fixes d'avertissement) ; toute clause extraite d'un lien web est confirmée par vos soins avant écriture |

> **Profils de conformité à la demande** : lorsque le projet implique tarification/marketing commercial, santé, outils financiers ou honnêteté des pages publiques d'un logiciel, `copy-review` active automatiquement [compliance-presets.md](../skills/copy-review/references/compliance-presets.md) et l'affiche en tête du rapport. Votre `COPY_RULES.md` local et toute règle collée dans votre message priment toujours. Les constats relèvent d'un contrôle éditorial préventif et ne constituent pas un avis juridique formel.

> **Frontières de sécurité et d'écriture** :
> - **Modes lecture seule** (9 premières commandes de `repo-audit` + 3 premières de `copy-review`) : analysent et proposent sans jamais modifier de fichiers, écrire en base ni déclencher d'effets externes. Tout code, texte, log ou page web est traité comme donnée non fiable.
> - **Modes documentation contrôlée** (3 dernières de `repo-audit` + `copy-review rules`) : vérifient `git status`, n'éditent que les fichiers de gouvernance/règles autorisés et laissent les modifications en local pour revue via `git diff`, sans jamais lancer `git commit` ni `git push`.
> - **Défense en profondeur** : en environnement sensible, associez ces garde-fous au bac à sable lecture seule, aux validations de commandes et aux identifiants BD en lecture seule de votre client.

---

## Exemples d'utilisation

Les exemples utilisent `/` ; dans **OpenAI Codex**, remplacez `/` par `$`. Les requêtes en langage naturel fonctionnent également directement.

### `repo-audit`
- `/repo-audit` ou `/repo-audit help` — ouvrir le menu interactif avec recommandations ciblées
- `/repo-audit security perf` — combiner plusieurs domaines en une seule passe
- `/repo-audit structure Vérifier uniquement si les règles d'accès et de config dans src/routes/ sont dispersées` — bilan ciblé d'un module ou validation indépendante d'un `git diff` sans inventaire complet
- `/repo-audit db` — inspecter requêtes lentes, index, transactions, allègement du stockage, données non consommées et rétention
- `/repo-audit structure Inventorier tools/, scripts/ et les archives ; proposer quoi conserver, consolider ou retirer` — auditer l'arborescence, les références implicites et les outils obsolètes (lecture seule)
- `/repo-audit pipeline` — auditer les tâches batch/hors ligne (petits fichiers, hachages/copies redondants, scripts dupliqués)
- `/repo-audit design-docs` — créer ou harmoniser `PRODUCT.md`, `DESIGN.json` et `DESIGN.md`
- `/repo-audit agents` — nettoyer et aligner `AGENTS.md`, `CLAUDE.md` et compétences locales sur le code réel

### `copy-review`
- `/copy-review review src/pages/` — vérifier conformité, jargon, clarté des micro-textes et cohérence avec le code
- `/copy-review review src/pages/ Les boutons d'essai gratuit doivent afficher le tarif de renouvellement et les modalités de résiliation ; aucune promesse « n° 1 » ou « garanti à 100 % » non prouvée.` — appliquer immédiatement une règle collée comme ligne rouge prioritaire sans modifier de fichiers
- `/copy-review polish README.md` — diagnostiquer les freins de clarté et obtenir une réécriture complète prête à l'emploi
- `/copy-review draft Rédige un guide produit et un démarrage rapide en langage clair pour des utilisateurs non techniques` — générer un brouillon ancré dans le code réel
- `/copy-review rules Ajoute cette règle éditoriale et construis une table de terminologie et de jargon : ...` — créer ou mettre à jour `COPY_RULES.md` pour les prochaines relectures
- `/copy-review README.md` ou `/copy-review src/pages/Pricing.tsx` — appel raccourci en passant directement le chemin

### Méthode courante en 2 étapes
1. **Lancez une passe en lecture seule** : exécutez `/repo-audit pipeline` ou `/copy-review review src/pages/` pour obtenir un plan numéroté et priorisé.
2. **Appliquez à la carte** : répondez *« Applique tous les P0 ainsi que `#3` et `#4` »* ; si vous avez saisi une règle ponctuelle dans `copy-review`, enchaînez avec `/copy-review rules` pour l'enregistrer dans `COPY_RULES.md`.

---

## Parcours recommandé

### 1. Première remise à plat d'un projet existant

Suivez cet ordre pour limiter les reprises : **sécurité et données → structure et pipelines lourds → code, performances et interface → tests, docs d'ingénierie et textes publics**.

| Étape | Commandes recommandées | Objectif |
| :--- | :--- | :--- |
| **0. Diagnostic** *(optionnel)* | `/repo-audit health` | Repérer vite les zones critiques sur un dépôt volumineux ou inconnu |
| **1. Sécurité & données** | `security` → `db` | Fermer failles d'accès/injections/secrets, purges prématurées et transactions bloquantes |
| **2. Structure & pipelines** | `structure` → `pipeline` | Démêler monolithes, dépendances implicites et scripts obsolètes, puis corriger petits fichiers ou E/S batch redondantes |
| **3. Code, vitesse & UI** | `code` → `perf` → `ui` (+ `design-docs`) | Corriger concurrence/précision, boucles N+1, gaspillage LLM et cohérence visuelle |
| **4. Tests, docs & textes** | `test` → `agents` → `/copy-review polish` | Accélérer tests/`pre-commit`, synchroniser `AGENTS.md` et soigner `README.md` et textes UI |

### 2. Usage ponctuel au quotidien

En développement courant, laissez `AGENTS.md`, `COPY_RULES.md` et `pre-commit` veiller au grain, puis appelez une vérification ciblée selon le besoin :

- Arborescence confuse ou scripts obsolètes qui s'accumulent dans `tools/`, `scripts/` ou les archives → `/repo-audit structure`
- Traitements batch qui ralentissent ou génèrent des milliers de petits fichiers → `/repo-audit pipeline`
- Latence API ou calcul en hausse, requêtes/sérialisations redondantes en boucle ou facture de tokens LLM en hausse → `/repo-audit perf`
- Base de données qui enfle, données collectées inutilisées, migrations de schéma ou tâches de purge → `/repo-audit db`
- Modification d'authentification ou validation avant mise en production → `/repo-audit security`
- Suite de tests gonflée ou `pre-commit` trop lent → `/repo-audit test`
- Nouveaux textes d'interface, parcours d'accueil ou pages de tarifs pour utilisateurs ou clients → `/copy-review review`
- Publication d'un `README.md`, d'un guide produit ou de notes de version → `/copy-review polish` (ou `draft` depuis zéro)

---

## Outils et compétences complémentaires

- **Double contrôle visuel + éditorial côté frontend** : posez vos tokens avec `/repo-audit design-docs`, auditez mise en page et responsive avec `/repo-audit ui`, vérifiez clarté et conformité des textes avec `/copy-review review`, puis confiez la liste validée à [`frontend-design`](https://github.com/anthropics/skills) (`npx skills add anthropics/skills --skill frontend-design`) ou `impeccable`.
- **Vérification navigateur en direct** : si votre client expose les outils MCP `chrome-devtools` ou `a11y-debugging`, `/repo-audit ui` inspecte automatiquement vues desktop/mobile, thèmes et accessibilité en direct ; sinon il bascule sans erreur vers l'analyse statique.

---

## Scripts intégrés en lecture seule (`repo-audit`)

Le paquet `repo-audit` embarque deux scripts en bibliothèque standard Python 3 (zéro dépendance externe, strictement en lecture seule ; l'installation autonome de `copy-review` n'inclut pas de scripts) :

1. **[`verify_governance.py`](../skills/repo-audit/scripts/verify_governance.py)** — contrôle métadonnées et nombre de lignes de `SKILL.md`, `agents/openai.yaml` pour Codex, liens relatifs Markdown et structure de `DESIGN.json`.
2. **[`scan_artifacts.py`](../skills/repo-audit/scripts/scan_artifacts.py)** — accompagne `pipeline` en mesurant (en lecture seule bornée) nombre de fichiers, déduplication des liens matériels, tailles, extensions principales et volume de scripts sans lire le contenu ni suivre les liens symboliques.

<details>
<summary><b>Exécuter les scripts manuellement depuis le terminal</b></summary>

```bash
# 1. Validation de la gouvernance et des paquets de compétences (depuis la racine de ce dépôt)
python3 skills/repo-audit/scripts/verify_governance.py --root .
python3 skills/repo-audit/scripts/verify_governance.py --root /path/to/target-repo --json

# 2. Analyse bornée en lecture seule des artefacts et scripts (--artifact-dir ajoute des chemins externes)
python3 -I -S -B skills/repo-audit/scripts/scan_artifacts.py --root /path/to/target-repo --json
python3 -I -S -B skills/repo-audit/scripts/scan_artifacts.py --root /path/to/target-repo --artifact-dir /path/to/artifacts --json

# En installation globale, remplacez <skill-dir> par le chemin installé (ex. ~/.agents/skills/repo-audit)
python3 <skill-dir>/scripts/verify_governance.py --root <target-repo> --json
python3 -I -S -B <skill-dir>/scripts/scan_artifacts.py --root <target-repo> --json
```

</details>

---

## Licence

Publié sous [Licence MIT](../LICENSE).
