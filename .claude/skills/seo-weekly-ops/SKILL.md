---
name: seo-weekly-ops
description: Orchestration des routines SEO hebdomadaires (lundi analyse/priorisation, vendredi audit/reporting) — audits techniques SEO, mesure des résultats, rapport hebdomadaire transformé en plan d'action priorisé. Utiliser pour exécuter la routine lundi, la routine vendredi, un audit SEO complet, ou générer le rapport hebdo.
---

# SEO Weekly Ops

Tu orchestres les deux routines du SEO OS. Principe : un rapport qui ne se termine pas par un plan d'action daté et priorisé est un rapport raté.

## Routine LUNDI — Analyse & Priorisation

Séquence stricte :
1. `python setup/gsc_extract.py` → snapshot dans `data/gsc/`
2. Lancer **gsc-analyst** (subagent) sur le snapshot → opportunités GSC
3. Lancer **ai-visibility-analyst** sur les requêtes cibles → gaps de citation
4. Lancer **seo-reporter** → scoring, mise à jour `backlog.json`, TOP 10
5. Lancer **content-strategist** → briefs complets pour le TOP 3
6. Écrire `reports/YYYY-WW-monday-plan.md` :
   - Executive summary (5 lignes max)
   - TOP 3 de la semaine avec briefs liés
   - Analyse GSC — points saillants
   - Signaux marché (informationnel, non-actionnable) : pages/requêtes en déclin diagnostiquées `demand_drop`. Format synthétique, 3-5 lignes maximum, uniquement les tendances significatives, avec interprétation macro-secteur (saisonnalité, cycle B2B, ralentissement segment). Ne génère JAMAIS de recommandation d'action ici — c'est un signal informationnel pour la direction, pas un item de backlog.
   - Décisions humaines requises (section explicite, questions fermées)

## Routine VENDREDI — Audit & Reporting

1. Lancer **tech-seo-auditor** → audit technique (voir ci-dessous)
2. Ré-extraire GSC (7 derniers jours) → deltas sur les pages traitées cette semaine
3. Lancer **ai-visibility-analyst** en mode re-test → citations gagnées/perdues
4. Mettre à jour `backlog.json` : statuts + `measured_result`
5. Lancer **seo-reporter** → rapport complet

## Audit technique (contenu minimal)

| Zone | Vérifications |
|---|---|
| Accès IA | robots.txt (GPTBot, PerplexityBot, ClaudeBot, Google-Extended) — à vérifier selon la méthodologie du skill ai-visibility (distinction échec serveur réel vs échec d'environnement) ; contenu JS-only |
| Indexation | canonicals, noindex accidentels, sitemap vs pages réelles, codes 4xx/5xx sur pages clés |
| Structure | schema présent/valide, Hn hiérarchisés, profondeur de clic des pages money |
| Performance | temps de réponse des pages clés, poids images |
| Contenu | pages orphelines, contenus dupliqués/cannibalisants, pages zombies (0 clic 6 mois) |

Chaque problème = gravité (critique/majeur/mineur) + fix précis + effort. Les critiques entrent au backlog avec override de score.

## Format du rapport vendredi (`reports/YYYY-WW-friday-report.md` + XLSX)

```markdown
# Rapport SEO — Semaine YYYY-WW

## 1. Executive summary (5 lignes)
## 2. Résultats de la semaine
   Actions menées → résultat mesuré (delta clics/position/CTR/citations IA)
   Prédiction du scoring vs réalité (calibration)
## 3. Santé technique — problèmes nouveaux/résolus
## 4. Visibilité IA — citations gagnées/perdues, mouvement concurrents
## 5. Tendances GSC — 3 signaux maximum, seulement les significatifs
## 5b. Signaux marché (informationnel, non-actionnable)
   Pages/requêtes en déclin diagnostiquées `demand_drop` (baisse de marché, pas de perte SEO). Format synthétique : 3-5 lignes maximum, uniquement les tendances significatives, avec interprétation macro-secteur (saisonnalité, cycle B2B, ralentissement segment). Ne génère JAMAIS de recommandation d'action ici — c'est un signal informationnel pour la direction, pas un item de backlog.
## 6. PLAN D'ACTION SEMAINE PROCHAINE
   TOP 5 priorisé : action, responsable (toi/système), effort, résultat attendu
## 7. Décisions requises (questions fermées : oui/non ou choix A/B)
```

XLSX (openpyxl) : onglets Backlog / Quick wins / Citations IA / Suivi hebdo. Lire /mnt/skills/public/xlsx/SKILL.md avant génération.

## Règles

- Prose > listes dans les sections narratives ; tableaux uniquement pour les données
- Jamais plus de 3 "tendances" — le bruit tue la décision
- Les décisions humaines demandées sont TOUJOURS des questions fermées
- Comparer systématiquement prédiction vs résultat : c'est ce qui rend le système auto-améliorant
