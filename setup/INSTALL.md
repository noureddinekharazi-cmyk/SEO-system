# Installation — SEO OS dans Claude Code

## 1. Créer le projet
```bash
mkdir seo-os && cd seo-os && git init
mkdir -p .claude/agents .claude/skills data/gsc data/ai-citations reports briefs setup
echo "setup/gsc-credentials.json" > .gitignore
echo '{"opportunities": []}' > backlog.json
```
Copier depuis ce pack :
- `agents/*.md` → `.claude/agents/`
- `skills/*` → `.claude/skills/` (chaque dossier avec son SKILL.md)
- `setup/CLAUDE.md` → `CLAUDE.md` (racine) puis **le personnaliser** (site, pages money, requêtes cibles, concurrents)
- `setup/gsc_extract.py` → `setup/`
- `prompts/` → `prompts/` (usage manuel à la demande)

> Pour un usage multi-clients (agence) : placer skills et agents dans `~/.claude/skills/` et `~/.claude/agents/` (globaux), et ne dupliquer que CLAUDE.md + data par client.

## 2. Accès Google Search Console (10 min, une seule fois)
1. console.cloud.google.com → nouveau projet → API & Services → activer **Google Search Console API**
2. IAM → Comptes de service → créer → Clés → nouvelle clé JSON → sauvegarder dans `setup/gsc-credentials.json`
3. search.google.com/search-console → Paramètres → Utilisateurs et autorisations → Ajouter l'email du service account (xxx@xxx.iam.gserviceaccount.com) en **Accès complet**
4. Test :
```bash
pip install google-api-python-client google-auth --break-system-packages
python setup/gsc_extract.py --site https://tondomaine.fr --days 28
python setup/gsc_extract.py --site https://tondomaine.fr --months 16
```
Note : pour une propriété de domaine GSC, utiliser `--site sc-domain:tondomaine.fr`.

## 3. Créer les deux Routines Claude Code
Dans l'app Claude Code (ou via le planificateur de routines), dans le dossier du projet :

**Routine "SEO OS — Lundi"** (lundi 07:00) :
```
Exécute la ROUTINE LUNDI définie dans CLAUDE.md, étape par étape, en utilisant
les subagents gsc-analyst, ai-visibility-analyst, seo-reporter et content-strategist.
Termine par le fichier reports/ avec le plan de la semaine et les décisions requises.
```

**Routine "SEO OS — Vendredi"** (vendredi 16:00) :
```
Exécute la ROUTINE VENDREDI définie dans CLAUDE.md, étape par étape, en utilisant
les subagents tech-seo-auditor, ai-visibility-analyst et seo-reporter.
Termine par le rapport hebdomadaire complet (MD + XLSX) dans reports/.
```

## 4. Optionnel — enrichissements
- **Semrush MCP** : connecter le MCP Semrush au projet → le scoring RP et l'analyse concurrentielle gagnent en précision (KD, volumes, backlinks)
- **Perplexity API** : pour automatiser les tests de citation à grande échelle (sinon, web search suffit)
- **n8n** : si tu veux notifier les rapports (Slack/email) à la fin de chaque routine, un simple webhook n8n appelé en fin de routine suffit

## 5. Première exécution (recommandé : manuelle)
Lancer la routine lundi une première fois à la main dans Claude Code pour :
- vérifier l'extraction GSC
- calibrer le scoring avec ton feedback (corriger les BI mal évalués → ajuster CLAUDE.md)
- valider le format des rapports
Après 2-3 cycles, le système est calibré et tourne seul.
