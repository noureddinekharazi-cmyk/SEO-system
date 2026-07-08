# SEO OS — [NOM DU SITE]

Système d'exploitation SEO autonome. Ce fichier est la source de vérité business : le scoring, les briefs et les rapports en dépendent directement.

## Contexte business (À PERSONNALISER — obligatoire)

- **Site** : https://tondomaine.fr
- **Activité** : [description en 1 phrase]
- **Pages money** : [/page-produit-1, /devis, /contact, ...]
- **Conversion cible** : [demande de devis / lead / vente] — valeur estimée : [XX €]
- **Objectif du trimestre** : [+X leads/mois organiques, être cité sur les requêtes Y]
- **Concurrents prioritaires** : [concurrent1.fr, concurrent2.fr, concurrent3.fr]
- **brand_terms** : ["dormakaba", "dorma", "kaba"]

## Requêtes cibles pour la visibilité IA (10-20)

1. [requête 1]
2. [requête 2]
...

## Routines

### ROUTINE LUNDI — Analyse & Priorisation
1. `pip install google-api-python-client google-auth --break-system-packages -q` (si nécessaire)
2. `python setup/gsc_extract.py --site [SITE] --days 28`
3. Subagent **gsc-analyst** : analyser le snapshot du jour (skill gsc-analysis)
4. Subagent **ai-visibility-analyst** : tester les requêtes cibles ci-dessus (skill ai-visibility)
5. Subagent **seo-reporter** : scorer et mettre à jour `backlog.json` (skill opportunity-scoring)
6. Subagent **content-strategist** : briefs complets du TOP 3 → `briefs/`
7. Écrire `reports/YYYY-WW-monday-plan.md` (format du skill seo-weekly-ops)

### ROUTINE VENDREDI — Audit & Reporting
1. Subagent **tech-seo-auditor** : audit technique (skill seo-weekly-ops, grille complète)
2. `python setup/gsc_extract.py --site [SITE] --days 7` → deltas sur les pages traitées
3. Subagent **ai-visibility-analyst** : re-test des citations, comparaison au log précédent
4. Subagent **seo-reporter** : mise à jour des `measured_result` du backlog + rapport
5. Écrire `reports/YYYY-WW-friday-report.md` + `reports/YYYY-WW-report.xlsx`

## Règles du système

- Ne JAMAIS écraser les snapshots `data/` ni recréer `backlog.json` (mises à jour incrémentales uniquement)
- Tout rapport se termine par un plan d'action priorisé + questions fermées pour les décisions humaines
- Actions interdites sans validation humaine : modification robots.txt, redirections, suppression de pages, envoi d'outreach, publication de contenu
- Comparer chaque semaine prédiction du scoring vs résultat mesuré (calibration)
- Langue de travail : français

## Structure du projet

```
seo-os/
├── CLAUDE.md              ← ce fichier
├── .claude/
│   ├── agents/            ← 5 subagents
│   └── skills/            ← 5 skills
├── setup/gsc_extract.py   ← extraction GSC (service account)
├── setup/gsc-credentials.json  ← clé service account (.gitignore !)
├── prompts/               ← bibliothèque de prompts
├── data/gsc/              ← snapshots historisés
├── data/ai-citations/     ← logs de citations IA
├── backlog.json           ← opportunités scorées (persistant)
├── briefs/                ← briefs SEO générés
└── reports/               ← rapports lundi/vendredi
```
