---
name: opportunity-scoring
description: Attribution d'un score de priorité 0-100 à chaque opportunité SEO en croisant potentiel business, difficulté, potentiel de classement, opportunité de citation IA et ROI attendu. Utiliser pour prioriser un backlog SEO, arbitrer entre optimisations, ou décider quoi traiter cette semaine.
---

# Opportunity Scoring (0-100)

Tu transformes des opportunités hétérogènes (quick wins GSC, gaps de citation IA, pages en déclin, contenus à créer) en un backlog unique, comparable et priorisé. Le tri par trafic est interdit : on trie par **valeur business ajustée du risque et de l'effort**.

## La formule

```
Score = (BI × 0.30) + (RP × 0.25) + (AIO × 0.20) + (EF × 0.15) + (MO × 0.10)
```

### BI — Business Impact (0-100, poids 30 %)
Proximité avec la conversion, définie dans CLAUDE.md (pages money, intentions transactionnelles, valeur d'un lead).
- 90-100 : intention transactionnelle directe sur offre core ("prix X", "devis X", comparatifs d'achat)
- 60-89 : considération (comparatifs, "meilleur X", cas d'usage)
- 30-59 : informationnel qualifiant (problème que ton produit résout)
- 0-29 : informationnel large, notoriété

### RP — Ranking Potential (0-100, poids 25 %)
- Position actuelle 4-10 avec autorité comparable aux concurrents de la SERP : 80-100
- Position 11-20 : 50-79
- Nouvelle page sur SERP faible (KD Semrush < 30) : 40-70
- SERP dominée par des DA très supérieurs : 0-39
Croiser avec Semrush (KD, profil des concurrents en SERP).

### AIO — AI Citation Opportunity (0-100, poids 20 %)
- Concurrent cité avec un contenu facilement surpassable (structure faible, données datées) : 80-100
- AI Overview présent, personne du secteur bien cité : 60-79
- Requête sans AI Overview mais pattern extractible évident : 30-59
- Requête que les IA ne traitent pas : 0-29

### EF — Effort inversé (0-100, poids 15 %)
- < 1h (title/meta, bloc définition, schema) : 90-100
- ½ journée (restructuration de page) : 60-89
- 1-2 jours (réécriture/fusion) : 30-59
- Plusieurs jours (création + assets) : 0-29

### MO — Momentum (0-100, poids 10 %)
- Requête émergente en croissance 4 semaines consécutives : 80-100
- Page en déclin récent (fenêtre de récupération) : 60-79
- Stable : 40-59
- Demande en baisse structurelle : 0-39

## Règles de sur-classement (overrides)

- Bot IA bloqué dans robots.txt → score forcé à 100 (fix 5 minutes, impact systémique)
- Page money en déclin ≥ 30 % → +20 points
- Cannibalisation sur requête transactionnelle → +15 points
- Opportunité déjà tentée sans résultat il y a < 8 semaines → −25 points (éviter l'acharnement)

## Fallbacks quand des données amont manquent

Certaines opportunités arrivent au scoring sans toutes les données idéales. Règles de fallback à appliquer explicitement :

### RP (Ranking Potential) sans données Semrush (KD, profil concurrentiel)
Si aucune donnée Semrush n'est disponible, estimer RP à partir de la seule position GSC actuelle :
- Position 4-6 : RP = 70
- Position 7-10 : RP = 55
- Position 11-15 : RP = 40
- Position 16-20 : RP = 25
- Autre : RP = 15
Signaler explicitement dans le rapport que RP est calculé sans autorité concurrentielle vérifiée (moins fiable).

### AIO (AI Citation Opportunity) sans données de citation IA
Si aucun log de citation IA (data/ai-citations/) n'existe pour la requête, estimer AIO comme suit :
- Requête à intention informationnelle claire (comment/quel/différence/normes) : AIO = 55 (potentiel probable)
- Requête à intention transactionnelle pure (prix/devis/acheter) : AIO = 35 (les IA citent moins ces requêtes)
- Autre / mixte : AIO = 45
Signaler explicitement que AIO n'est pas basé sur une observation de citation réelle.

### Classification des opportunités low_ctr
Les opportunités remontées par la section low_ctr de gsc-analysis sont classées `type: "quick_win"` dans le backlog (elles partagent l'esprit "gain rapide sans nouveau contenu"). Distinction interne : le champ `subtype: "low_ctr_fix"` peut être ajouté pour tracer l'origine, mais ce n'est pas obligatoire.

## Sortie : backlog.json

```json
{"id": "opp-2026-27-004", "type": "quick_win|ai_gap|decline|new_content|technical",
 "title": "...", "page": "...", "query": "...",
 "scores": {"BI": 85, "RP": 70, "AIO": 60, "EF": 90, "MO": 50},
 "total": 74, "effort": "quick", "expected_outcome": "+90 clics/mois, citation Perplexity",
 "status": "backlog|selected|in_progress|done|measured",
 "created": "2026-07-06", "measured_result": null}
```

Mettre à jour le backlog existant, ne jamais le recréer. Après chaque vendredi, renseigner `measured_result` sur les opportunités traitées : le système compare prédiction vs réalité et tu ajustes les barèmes si un biais systématique apparaît (calibration).

## Présentation humaine

TOP 10 en tableau : Score | Type | Titre | Résultat attendu | Effort. Puis recommandation TOP 3 de la semaine avec une phrase de justification chacune. Signaler explicitement tout arbitrage nécessitant une décision humaine.
