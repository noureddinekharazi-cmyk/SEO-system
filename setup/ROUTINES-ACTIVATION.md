# Activation des Routines planifiées — SEO OS dormakaba

## Prérequis vérifiés avant activation

- [ ] robots.txt de dormakaba.fr accessible en 200 (à vérifier côté navigateur)
- [ ] Split .fr/.com investigué (cas A ou B identifié)
- [ ] Au moins 2 experts dormakaba renseignés dans CLAUDE.md §4b
- [ ] backlog.json à {"opportunities": []} au moment de l'activation
- [ ] Le venv .venv/ est présent et fonctionnel

## Routine 1 — "SEO OS — Lundi"

**Fréquence** : chaque lundi à 07:00 (Europe/Paris)
**Projet** : SEO-system

**Prompt à copier dans la Routine** :

Exécute la ROUTINE LUNDI définie dans CLAUDE.md §8, étape par étape, sans t'écarter du process.

1. Vérifie que .venv existe et est fonctionnel. Si non, recrée-le avec les dépendances (google-api-python-client, google-auth-oauthlib, google-auth, openpyxl).
2. Lance l'extraction GSC 28 jours : .venv/bin/python setup/gsc_extract.py --site https://www.dormakaba.com/fr-fr/ --days 28
3. Si aujourd'hui est le premier lundi du mois, lance AUSSI l'extraction 16 mois : .venv/bin/python setup/gsc_extract.py --site https://www.dormakaba.com/fr-fr/ --months 16
4. Utilise en PARALLÈLE le subagent gsc-analyst (skill gsc-analysis) et le subagent ai-visibility-analyst (skill ai-visibility, 20 requêtes cibles CLAUDE.md §5).
5. Une fois les deux terminés, utilise le subagent seo-reporter (skill opportunity-scoring) — appliquer le lead_size_indicator, respecter la mise à jour incrémentale de backlog.json.
6. Sur le TOP 3 recommandé, utilise le subagent content-strategist (skill seo-brief-generator, 12 sections rédigées, briefs dans briefs/YYYY-WW-*.md).
7. Assemble le plan lundi dans reports/YYYY-WW-monday-plan.md selon le format du skill seo-weekly-ops (section signaux marché incluse si des demand_drop existent).
8. Ne commit rien automatiquement. Termine par un résumé en 5 lignes maximum : nombre d'opportunités scorées, TOP 3, décisions humaines requises.

## Routine 2 — "SEO OS — Vendredi"

**Fréquence** : chaque vendredi à 16:00 (Europe/Paris)
**Projet** : SEO-system

**Prompt à copier dans la Routine** :

Exécute la ROUTINE VENDREDI définie dans CLAUDE.md §8, étape par étape.

1. Vérifie .venv fonctionnel.
2. Utilise le subagent tech-seo-auditor (skill seo-weekly-ops, grille complète : accès IA, indexation, structure, performance, contenu).
3. Lance l'extraction GSC 7 jours : .venv/bin/python setup/gsc_extract.py --site https://www.dormakaba.com/fr-fr/ --days 7
4. Utilise le subagent ai-visibility-analyst en mode re-test — compare aux logs data/ai-citations/ précédents pour identifier citations gagnées/perdues.
5. Utilise le subagent seo-reporter pour :
   - Mettre à jour measured_result dans backlog.json pour les opportunités traitées cette semaine
   - Produire le rapport hebdomadaire selon le format seo-weekly-ops (7 sections incluant signaux marché)
   - Générer aussi reports/YYYY-WW-report.xlsx (lire /mnt/skills/public/xlsx/SKILL.md avant génération)
6. Ne commit rien automatiquement. Termine par l'executive summary du rapport et la liste des décisions requises pour lundi prochain.

## Après la première exécution — stratégie git

Pour ne pas polluer le repo :
- backlog.json : peut être commité chaque vendredi si tu veux tracer l'historique du backlog (recommandé)
- reports/, briefs/, data/ : restent gitignorés, à télécharger manuellement depuis Claude Code chaque semaine si tu veux les archiver localement

Alternative si tu veux automatiser l'archivage : ajouter un webhook n8n en fin de routine pour envoyer le rapport MD + XLSX par email — ton MCP n8n est déjà connecté.

## Point de contrôle après 4 semaines

Après 4 cycles complets (4 lundis + 4 vendredis), faire une revue de calibration :
- Comparer prédictions du scoring vs measured_result observés
- Identifier tout biais systématique (BI mal évalué sur un cluster, RP trop optimiste, AIO trop bas)
- Ajuster les barèmes du skill opportunity-scoring ou les pondérations si nécessaire
