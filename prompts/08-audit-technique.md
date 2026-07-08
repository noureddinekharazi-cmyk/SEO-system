# Prompt — Audit technique SEO

```
Réalise un audit technique SEO de [DOMAINE] couvrant Google ET les crawlers IA.

1. ACCÈS IA : robots.txt (GPTBot, PerplexityBot, ClaudeBot, Google-Extended autorisés ?), contenu accessible sans JavaScript sur les pages clés
2. INDEXATION : canonicals corrects, noindex accidentels, cohérence sitemap vs pages recevant des impressions GSC, codes 4xx/5xx sur les pages money, chaînes de redirection
3. STRUCTURE : JSON-LD présent et valide (Article, FAQPage, HowTo, Organization), hiérarchie Hn, profondeur de clic des pages money (≤3 clics)
4. PERFORMANCE : temps de réponse des pages clés, poids des images, ressources bloquantes
5. CONTENU : pages orphelines (dans le sitemap mais sans lien interne), doublons/cannibalisation structurelle, pages zombies

Pour chaque problème : gravité (CRITIQUE / majeur / mineur), pages concernées, fix précis et exécutable, effort. Les critiques (bot IA bloqué, noindex sur page money) en tête de rapport. Compare avec l'audit précédent (nouveaux / résolus / persistants). N'applique AUCUN changement à risque (robots.txt, redirections) sans mon accord — recommande seulement.
```
