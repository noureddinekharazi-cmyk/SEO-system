# SEO Operating System — Architecture Complète

> Système SEO autonome piloté par Claude Code : GSC → Analyse → Scoring → Briefs → Rapports → Plan d'action.
> Objectif : 95 % automatisé, 5 % de décisions humaines (validation des priorités, arbitrages business, publication).

---

## 1. Vue d'ensemble

```
┌─────────────────────────────────────────────────────────────────┐
│                     COUCHE DONNÉES (MCP + API)                  │
│                                                                 │
│  Google Search Console API ──┐                                  │
│  (service account, OAuth2)   │                                  │
│  Semrush MCP ────────────────┼──► Claude Code (orchestrateur)   │
│  Crawl technique (script)────┤                                  │
│  Tests citations IA ─────────┘                                  │
│  (Perplexity API / web search)                                  │
└──────────────────────────────┬──────────────────────────────────┘
                               │
┌──────────────────────────────▼──────────────────────────────────┐
│                  COUCHE INTELLIGENCE (Subagents)                │
│                                                                 │
│  gsc-analyst          → tendances, quick wins, cannibalisation │
│  ai-visibility-analyst→ citations IA, gap concurrentiel        │
│  tech-seo-auditor     → crawl, schema, robots, Core Web Vitals │
│  content-strategist   → briefs, maillage, autorité thématique  │
│  seo-reporter         → scoring 0-100, rapport, plan d'action  │
└──────────────────────────────┬──────────────────────────────────┘
                               │
┌──────────────────────────────▼──────────────────────────────────┐
│                   COUCHE EXÉCUTION (Skills)                     │
│                                                                 │
│  gsc-analysis / ai-visibility / opportunity-scoring /           │
│  seo-brief-generator / seo-weekly-ops                           │
└──────────────────────────────┬──────────────────────────────────┘
                               │
┌──────────────────────────────▼──────────────────────────────────┐
│                    COUCHE SORTIE (Livrables)                    │
│                                                                 │
│  /seo-os/data/        → snapshots GSC (JSON/CSV, historisés)   │
│  /seo-os/reports/     → rapport hebdo (MD + XLSX)              │
│  /seo-os/briefs/      → briefs SEO prêts pour production       │
│  /seo-os/backlog.json → opportunités scorées 0-100 (persistant)│
└─────────────────────────────────────────────────────────────────┘
```

## 2. Flux hebdomadaire (les 2 routines)

### 🔵 Routine LUNDI — "Analyse & Priorisation" (~30 min machine, 10 min humain)

1. **Extraction GSC** (script Python, service account)
   - 16 derniers mois → détection de tendances ; focus 28 jours vs 28 jours précédents
   - Dimensions : query, page, query+page, device, country
   - Filtre "AI Overviews" quand disponible (searchAppearance)
2. **Subagent `gsc-analyst`** : quick wins (positions 4-15 + impressions élevées), pages en déclin, cannibalisation, requêtes émergentes
3. **Subagent `ai-visibility-analyst`** : test des 10-20 requêtes cibles sur Perplexity/ChatGPT/AI Overviews, log des citations, gap concurrentiel
4. **Subagent `seo-reporter`** : scoring 0-100 de chaque opportunité → mise à jour de `backlog.json`
5. **Subagent `content-strategist`** : génération automatique des briefs pour le TOP 3 des opportunités
6. **Sortie** : `reports/YYYY-WW-monday-plan.md` + briefs + backlog mis à jour

**Ton intervention (5 %)** : valider/réordonner le TOP 3, lancer la production.

### 🟢 Routine VENDREDI — "Audit & Reporting" (~40 min machine, 10 min humain)

1. **Audit technique** (subagent `tech-seo-auditor`) : crawl échantillonné, robots.txt (bots IA !), schema, canonicals, vitesse, contenu JS-only
2. **Suivi des actions de la semaine** : delta GSC sur les pages optimisées (impressions/CTR/position)
3. **Suivi citations IA** : re-test des requêtes, détection des citations gagnées/perdues
4. **Rapport hebdo** (subagent `seo-reporter`) : résultats → plan d'action priorisé pour lundi
5. **Sortie** : `reports/YYYY-WW-friday-report.md` + `report.xlsx`

**Ton intervention** : lire l'executive summary, trancher les arbitrages signalés.

## 3. Stack technique

| Composant | Choix | Rôle |
|---|---|---|
| Orchestrateur | **Claude Code** (Routines planifiées) | Exécute les 2 routines, appelle subagents et skills |
| GSC | **API Search Console** via service account (script Python `setup/gsc_extract.py`) — ou MCP GSC (ex : `mcp-server-gsc`) | Impressions, clics, CTR, positions, AI Overviews |
| Données concurrence/keywords | **Semrush MCP** (déjà connecté à ton compte) | Difficulté, volume, backlinks, positions concurrents |
| Citations IA | Web search + Perplexity API (optionnel) + filtre AI Overviews GSC | Qui est cité, sur quelles requêtes |
| Crawl technique | Script Python (`requests` + `beautifulsoup4`) ou Screaming Frog export | robots.txt, schema, canonicals, structure |
| Persistance | `backlog.json` + snapshots CSV historisés dans le repo | Comparaisons semaine/semaine, tendances |
| Reporting | Markdown + XLSX (openpyxl) | Lisible + partageable |

### Pourquoi un service account GSC plutôt qu'un MCP tiers ?
- Zéro friction OAuth à chaque exécution (crucial pour une routine planifiée)
- Contrôle total des dimensions/filtres (query+page, searchAppearance)
- Les données sont historisées localement → le système apprend semaine après semaine

## 4. Setup pas à pas (Claude Code)

### Étape 1 — Créer le projet
```bash
mkdir seo-os && cd seo-os
git init
# Copier le contenu de ce pack :
# .claude/agents/  .claude/skills/  prompts/  setup/  CLAUDE.md
mkdir -p data reports briefs
```

### Étape 2 — Accès Google Search Console
1. Google Cloud Console → nouveau projet → activer **Search Console API**
2. Créer un **service account** → télécharger la clé JSON → `setup/gsc-credentials.json` (ajouter au `.gitignore` !)
3. Dans GSC → Paramètres → Utilisateurs → ajouter l'email du service account en **accès complet**
4. Tester : `python setup/gsc_extract.py --site https://tondomaine.fr --days 28`

### Étape 3 — Configurer les Routines Claude Code
Dans Claude Code (app desktop ou `claude` CLI), créer deux routines planifiées :

**Routine 1 — Lundi 07:00**
```
Exécute la routine LUNDI du SEO OS telle que définie dans CLAUDE.md :
extraction GSC, analyse quick wins, visibilité IA, scoring du backlog,
génération des briefs TOP 3, et plan d'action dans reports/.
Site : https://tondomaine.fr
```

**Routine 2 — Vendredi 16:00**
```
Exécute la routine VENDREDI du SEO OS telle que définie dans CLAUDE.md :
audit technique, mesure des deltas GSC de la semaine, re-test des citations IA,
rapport hebdomadaire complet + XLSX dans reports/.
Site : https://tondomaine.fr
```

### Étape 4 — Personnaliser `CLAUDE.md`
Renseigner : domaine, requêtes cibles prioritaires, concurrents, pages money, objectifs business (leads, devis, etc.). C'est ce fichier qui rend le scoring "orienté ROI" et non générique.

## 5. Le modèle de scoring 0-100 (résumé)

```
Score = (Business Impact × 0.30) + (Ranking Potential × 0.25)
      + (AI Citation Opportunity × 0.20) + (Effort inversé × 0.15)
      + (Momentum × 0.10)
```
Détail complet et prompts dans `skills/opportunity-scoring/SKILL.md` et `prompts/03-scoring-opportunites.md`.

## 6. Les 5 % humains (par design)

Le système NE fait PAS sans toi :
1. Validation du TOP 3 hebdo (le scoring propose, tu disposes)
2. Publication de contenu (le brief est prêt, la mise en ligne reste humaine)
3. Envoi d'outreach (messages générés, envoi validé par toi)
4. Arbitrages business (canibalisation volontaire, pages à sacrifier)
5. Changements techniques à risque (robots.txt, redirections massives)

## 7. Évolutivité (agences / multi-clients)

- 1 dossier `seo-os/` par client, mêmes skills/agents partagés (skills globaux dans `~/.claude/skills/`)
- `CLAUDE.md` = seul fichier client-spécifique
- Le backlog.json historisé devient un actif : chaque semaine, le scoring s'affine avec les deltas réels observés
