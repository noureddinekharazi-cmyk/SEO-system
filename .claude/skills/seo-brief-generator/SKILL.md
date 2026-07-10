---
name: seo-brief-generator
description: Génération de briefs SEO complets, optimisés double cible Google + moteurs de réponse IA — intention de recherche, entités sémantiques, autorité thématique, maillage interne, FAQ, données structurées, patterns de citation IA. Utiliser pour créer ou optimiser une page/un article destiné à ranker ET à être cité par les IA.
---

# SEO Brief Generator (Google + IA)

Chaque brief doit permettre à un rédacteur (humain ou IA) de produire un contenu qui rank sur Google ET se fait citer par les moteurs de réponse, sans aucune recherche supplémentaire.

## Recherche préalable (obligatoire, dans cet ordre)

1. **SERP réelle** : rechercher la requête cible, analyser le top 5 (formats, angles, longueur, ce qui manque)
2. **AI Overview / Perplexity** : la requête déclenche-t-elle une réponse IA ? Quel bloc est extrait, de qui ?
3. **GSC** : requêtes secondaires déjà associées à nos pages proches (opportunité de consolidation)
4. **Semrush** : volume, KD, requêtes associées, questions (People Also Ask)
5. **Site** : pages existantes du cluster → maillage interne + risque de cannibalisation

## Structure du brief (12 sections, toutes obligatoires)

```markdown
# BRIEF — [Titre de travail]

## 1. Objectif business
Requête principale, position visée, KPI (clics/mois attendus, conversions), lien avec l'opportunité du backlog (opp-ID).

## 2. Intention de recherche
Type (info/commerciale/transactionnelle/navigation) + le "job to be done" en une phrase + preuve (analyse SERP).

## 3. Requêtes cibles
Principale + 5-15 secondaires (avec volumes) + questions PAA.

## 4. Entités sémantiques
Entités que le contenu DOIT couvrir (personnes, produits, normes, concepts, lieux) — la couverture d'entités bat la densité de mots-clés. Lister 15-30 entités avec le contexte attendu.

## 5. Autorité thématique
Position du contenu dans le cluster : page pilier ou satellite ? Quelles pages existantes renforce-t-il ? Que manque-t-il au cluster ?

## 6. Plan détaillé (H1 → H3)
Chaque H2 = section autonome (extractible seule). H1 formulé comme réponse ou affirmation.

## 7. Blocs de citation IA (obligatoire)
Spécifier précisément :
- **Bloc définition** : 2 phrases, dans les 300 premiers mots, rédigé dans le brief
- **Étapes numérotées** si intention process (5-10 étapes, verbe d'action en tête)
- **Tableau comparatif** si intention "X vs Y" (colonnes définies)
- **3-5 stats avec attribution** ("Selon [Source] ([Année]), ...") — sources fournies dans le brief
- **Citation d'expert** si disponible (nom + fonction)

## 8. FAQ
5-8 questions formulées exactement comme les recherches vocales/IA, avec réponse en 2-3 phrases autonomes. → schema FAQPage.

## 9. Données structurées
JSON-LD à implémenter (Article + FAQPage minimum ; HowTo/Product selon intention), avec le code prêt à coller.

## 10. Maillage interne
5-10 liens : depuis quelles pages existantes (ancres exactes fournies) et vers quelles pages. Ancres descriptives, jamais "cliquez ici".

## 11. Spécifications
Longueur cible (basée sur la SERP, pas arbitraire), title (< 60 car.), meta description (< 155 car., avec bénéfice), slug.

**Auteur du contenu** : ne PAS attribuer d'expert lors de la génération du brief. Utiliser les valeurs placeholder "TO_BE_ASSIGNED_AT_VALIDATION" dans le schema JSON-LD (champs name et jobTitle). L'attribution se fait lors de la validation humaine post-production selon la règle définie dans CLAUDE.md §4b.

## 12. Checklist de validation
- [ ] Réponse principale dans le premier paragraphe
- [ ] Chaque H2 compréhensible hors contexte
- [ ] Zéro statistique sans source nommée
- [ ] Schema validé (validator.schema.org)
- [ ] Bots IA autorisés sur l'URL
```

## Règles

- Un brief sans analyse SERP réelle est invalide — jamais de brief "de tête"
- Rédiger réellement le bloc définition et les questions FAQ dans le brief (pas "à rédiger")
- Si une page existe déjà sur l'intention : brief d'OPTIMISATION (diff avant/après), pas de création → éviter la cannibalisation
- Sauvegarder dans `briefs/YYYY-WW-[slug].md`
