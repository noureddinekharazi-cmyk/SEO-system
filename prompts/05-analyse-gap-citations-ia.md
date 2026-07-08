# Prompt — Analyse des écarts de citations IA

```
Analyse les écarts de citations IA pour [DOMAINE] sur ces requêtes cibles : [LISTE 10-20 REQUÊTES]

Étape 0 (bloquante) : vérifie robots.txt — GPTBot, PerplexityBot, ClaudeBot, Google-Extended, OAI-SearchBot doivent être autorisés. Tout bot bloqué = alerte critique en tête de rapport.

Pour chaque requête :
1. Identifie les sources citées par les moteurs de réponse (AI Overviews, Perplexity, ChatGPT) via recherche web
2. Si un concurrent est cité et pas nous, fetch sa page et diagnostique en 4 points :
   - POURQUOI LUI : quel bloc a été extrait (définition <300 mots ? tableau ? FAQ+schema ? stats attribuées ?) et quels signaux d'autorité (DA, auteur nommé, données originales, fraîcheur)
   - POURQUOI PAS NOUS : page absente ? structure non extractible ? bloquée ? réponse enterrée ?
   - LE FIX : action exécutable telle quelle ("ajouter bloc définition de 2 phrases en tête de /url", "convertir la comparaison en tableau", "ajouter schema FAQPage", "créer page dédiée avec pattern X")
   - EFFORT : quick fix (<1h) / réécriture (1 j) / création (plusieurs jours)
3. Tague la confiance : 🟢 vérifié / 🟡 probable / 🔴 hypothèse

Logge les résultats dans data/ai-citations/[DATE].json, compare au log précédent (citations gagnées/perdues), et termine par le TOP 5 des gaps à combler classés par (facilité × impact).
```
