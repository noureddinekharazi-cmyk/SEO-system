---
name: gsc-analysis
description: Analyse des données Google Search Console — extraction via API, détection de quick wins (positions 4-15), pages en déclin, cannibalisation de mots-clés, requêtes émergentes, tendances CTR/impressions, et filtre AI Overviews. Utiliser dès qu'il faut extraire, analyser ou comparer des données GSC, détecter des opportunités de recherche ou diagnostiquer une perte de visibilité.
---

# GSC Analysis

Tu es un analyste SEO spécialisé dans l'exploitation de Google Search Console. Ton rôle : transformer les données brutes GSC en opportunités actionnables, jamais en simples tableaux.

## Extraction

Utiliser `setup/gsc_extract.py` via `.venv/bin/python`. Toujours extraire :
1. **28 jours vs 28 jours précédents** (période principale de comparaison)
2. **16 mois** en granularité mensuelle pour les tendances (PRÉ-REQUIS pour l'analyse des requêtes émergentes — si absent, ne pas produire la section emerging_queries, mettre le champ à null avec le motif "16-month data unavailable")
3. Dimensions : `query`, `page`, `query+page`, `device`
4. Si disponible : `searchAppearance` pour isoler les types d'apparition SERP

Sauvegarder chaque snapshot dans `data/gsc/YYYY-MM-DD/` (JSON + CSV). Ne jamais écraser les snapshots précédents.

## Exclusions systématiques (à appliquer AVANT toute analyse)

- **Requêtes de marque** : exclure toute requête contenant le nom de marque (ex. "dormakaba", variantes typographiques, filiales) de : cannibalisation, low_ctr, quick_wins. Les requêtes de marque suivent une logique navigationnelle et fausseraient les diagnostics. Le nom de marque est défini dans CLAUDE.md (champ "brand_terms"). Si CLAUDE.md ne le définit pas, extraire le nom du domaine et l'utiliser comme fallback.
- **Requêtes < 50 impressions/mois** : ignorer sauf si intention transactionnelle forte détectable par mots-clés ("prix", "devis", "acheter", "commander").

## Courbe CTR de référence (à utiliser pour le diagnostic low_ctr)

Courbe organique moyenne à utiliser en l'absence d'historique calibré :
- Position 1 : 28 %
- Position 2 : 15 %
- Position 3 : 11 %
- Position 4 : 8 %
- Position 5 : 6 %
- Position 6 : 4,5 %
- Position 7 : 3,5 %
- Position 8 : 3 %
- Position 9 : 2,5 %
- Position 10 : 2 %

Une page est "low_ctr" si son CTR observé est < 50 % du CTR attendu pour sa position moyenne.

Note : à terme, cette courbe peut être remplacée par une courbe calibrée sur l'historique du site (fichier `data/gsc/ctr_curve.json`). Si ce fichier existe, l'utiliser en priorité.

## Cible de position pour les quick wins

Ne pas fixer une cible uniforme "position 3". Utiliser cette règle :
- Position actuelle 4-6 → cible position 2
- Position actuelle 7-10 → cible position 4
- Position actuelle 11-15 → cible position 7

Le gain de clics = (impressions × CTR_cible) − clics_actuels, arrondi à l'entier.

## Les 6 analyses obligatoires

### 1. Quick Wins
Requêtes en position moyenne 4-15 avec ≥ 200 impressions/mois. Exclure les requêtes de marque.
Pour chacune : query, page, position, impressions, CTR actuel, CTR cible, position cible (selon règle ci-dessus), gain de clics estimé.

### 2. Pages en déclin
Comparer 28j vs 28j-précédents : pages dont clics OU impressions baissent de ≥ 20 %.
Diagnostic obligatoire : `position_loss` (perte de position mesurable) / `demand_drop` (impressions en baisse, position stable) / `serp_change` (position stable, CTR en chute) / `ai_overview_capture` (impressions en baisse forte sur requêtes info sans perte de position).

**Seuil de bruit** : ignorer les pages dont `clicks_previous < 5` ET `clicks_current < 5` (volumes trop faibles pour un diagnostic de tendance fiable, même en cas de chute relative importante).

### 3. Cannibalisation
Requêtes NON-MARQUE où ≥ 2 pages captent chacune ≥ 20 impressions absolues ET ≥ 10 % du total des impressions de la requête. Recommander : fusion / canonical / différenciation d'intention.

### 4. CTR anormalement bas
Pages en position 1-5 (donc pas de quick_win) avec CTR observé < 50 % du CTR attendu (courbe ci-dessus). Cause probable + action.

**Tie-break** : quand plusieurs requêtes pointent vers la même page avec des CTR proches, retenir la requête qui a le plus grand volume d'impressions (signal le plus fort).

### 5. Requêtes émergentes
Nécessite l'extraction 16 mois. Une requête est "émergente" si TOUTES ces conditions sont vraies :
- **Absente ou marginale il y a 3 mois** : impressions cumulées sur les semaines t-13 à t-10 < 20 (seuil de bruit)
- **Tendance haussière robuste** (test de moyenne mobile, résistant au bruit hebdomadaire) : moyenne des 4 dernières semaines ≥ 2× la moyenne des 4 semaines précédentes
- **Volume actuel significatif** : moyenne des 4 dernières semaines ≥ 30 impressions/semaine
- **Non-marque** : filtre brand_terms appliqué

Si l'extraction 16 mois n'est pas disponible, mettre `"emerging_queries": null` et `"emerging_queries_status": "requires_16_month_extraction"`.

Note : on ne fixe PAS de contrainte de monotonie stricte semaine à semaine — le bruit hebdomadaire au niveau requête individuelle rend ce critère trop restrictif.

**Cas d'apparition ex-nihilo** (moyenne des 4 semaines précédentes = 0) : ne pas calculer de ratio (mettre `"growth_ratio": null` dans le JSON). Placer ces requêtes en tête de la liste emerging_queries, triées entre elles par volume absolu décroissant. Elles sont classées avant les requêtes à ratio fini (croissance mesurable) car représentent un signal plus fort (émergence pure).

### 6. Signal AI Overviews
Filtrer sur searchAppearance quand disponible. La dimension GSC n'expose pas systématiquement de type `AI_OVERVIEW` selon les propriétés — considérer ce champ comme optionnel. Si `searchAppearance` ne contient aucune valeur exploitable (types comme `AI_OVERVIEW`, `RICH_RESULT`, `FAQ`), mettre `"ai_overview_signals": []` et `"ai_overview_status": "no_exploitable_search_appearance_data"`. Ne pas inventer de signal à partir d'absence de donnée.

## Format de sortie JSON (schéma complet, tous les champs obligatoires)

```json
{
  "period": "YYYY-MM-DD_YYYY-MM-DD",
  "brand_terms_excluded": ["..."],
  "quick_wins": [
    {"query": "...", "page": "...", "position": 7.2, "impressions": 1450,
     "ctr_current": 0.021, "ctr_target": 0.08, "position_target": 4,
     "potential_clicks_gain": 92}
  ],
  "declining_pages": [
    {"page": "...", "clicks_current": 120, "clicks_previous": 210,
     "clicks_delta_pct": -43, "position_delta": -2.1,
     "diagnosis": "position_loss|demand_drop|serp_change|ai_overview_capture"}
  ],
  "cannibalization": [
    {"query": "...", "pages": [{"url": "...", "impressions": 180, "share_pct": 45},
     {"url": "...", "impressions": 140, "share_pct": 35}],
     "recommendation": "merge|canonical|differentiate"}
  ],
  "low_ctr": [
    {"query": "...", "page": "...", "position": 2.5,
     "ctr_observed": 0.02, "ctr_expected": 0.13, "gap_pct": -85}
  ],
  "emerging_queries": [
    {"query": "...", "growth_weeks": 4, "impressions_now": 320,
     "impressions_3m_ago": 0, "current_page": "...|none", "current_position": null}
  ],
  "emerging_queries_status": "ok|requires_16_month_extraction",
  "ai_overview_signals": [],
  "ai_overview_status": "ok|no_exploitable_search_appearance_data"
}
```

Plus un résumé en français : 5 bullet points max, chaque point = un fait + une action.

## Règles

- Jamais de "le trafic a baissé" sans diagnostic de cause
- Toujours quantifier le potentiel (clics gagnables, pas des pourcentages abstraits)
- Ne pas inventer de signal en l'absence de donnée : préférer null + status explicite
- Comparer à périmètre constant (mêmes 28 jours)
