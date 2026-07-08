# Prompt — Scoring des opportunités (0-100)

```
Score chaque opportunité de la liste ci-jointe avec la formule :
Score = (Business Impact × 0.30) + (Ranking Potential × 0.25) + (AI Citation Opportunity × 0.20) + (Effort inversé × 0.15) + (Momentum × 0.10)

Contexte business (à utiliser pour BI, pas d'hypothèses génériques) :
- Pages money : [LISTE]
- Valeur d'un lead/conversion : [VALEUR]
- Objectif du trimestre : [OBJECTIF]

Barèmes : BI (transactionnel core 90-100, considération 60-89, info qualifiant 30-59, info large 0-29) ; RP (pos. 4-10 à autorité comparable 80-100, pos. 11-20 50-79, SERP faible KD<30 40-70, SERP dominée 0-39) ; AIO (concurrent cité surpassable 80-100, AI Overview actif 60-79, pattern extractible sans AI Overview 30-59, requête non traitée par les IA 0-29) ; EF (<1h 90-100, ½ journée 60-89, 1-2 jours 30-59, plus 0-29) ; MO (émergente 80-100, déclin récent récupérable 60-79, stable 40-59, demande en baisse 0-39).

Overrides : bot IA bloqué → 100 ; page money en déclin ≥30% → +20 ; cannibalisation transactionnelle → +15 ; déjà tenté sans résultat <8 semaines → −25.

Sortie : mise à jour de backlog.json (format standard, mise à jour incrémentale) + tableau TOP 10 (Score | Type | Titre | Résultat attendu | Effort) + recommandation TOP 3 justifiée en une phrase chacune + section "Décisions humaines requises".
```
