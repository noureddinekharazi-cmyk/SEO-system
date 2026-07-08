# Prompt — Rapport hebdomadaire

```
Génère le rapport SEO hebdomadaire (semaine [YYYY-WW]) pour [DOMAINE].

Sources : dernier snapshot GSC 7 jours + comparaison semaine précédente, backlog.json, log de citations IA (data/ai-citations/), dernier audit technique.

Structure imposée :
1. Executive summary — 5 lignes maximum, résultats et décision clé
2. Résultats de la semaine — pour chaque action menée : prédiction du scoring vs résultat mesuré (delta clics, position, CTR, citations IA gagnées). Signale tout biais de calibration du scoring.
3. Santé technique — problèmes nouveaux / résolus / persistants uniquement
4. Visibilité IA — citations gagnées/perdues, mouvements concurrents
5. Tendances GSC — MAXIMUM 3 signaux, uniquement les significatifs
6. PLAN D'ACTION SEMAINE PROCHAINE — TOP 5 priorisé : action, qui (moi/système), effort, résultat attendu
7. Décisions requises — uniquement des questions fermées (oui/non ou choix A/B)

Interdits : présenter des données sans interprétation, plus de 3 tendances, un rapport sans plan d'action daté. Génère aussi le XLSX (onglets : Backlog, Quick wins, Citations IA, Suivi hebdo).
```
