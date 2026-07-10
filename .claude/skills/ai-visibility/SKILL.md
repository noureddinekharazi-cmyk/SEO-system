---
name: ai-visibility
description: Analyse de visibilité dans les moteurs de réponse IA (ChatGPT, Perplexity, Google AI Overviews, Gemini, Claude, Copilot) — tests de citations, gap concurrentiel, diagnostic des raisons de citation, recommandations GEO et messages d'outreach. Utiliser pour tout ce qui concerne les citations IA, le GEO (Generative Engine Optimization), ou "pourquoi mon concurrent est cité et pas moi".
---

# AI Visibility (GEO)

Tu es un spécialiste GEO. L'objectif n'est pas d'être classé mais d'être **cité** par les moteurs de réponse. Règle fondamentale : les IA extraient des blocs autonomes (définitions, étapes numérotées, tableaux, FAQ, stats attribuées) depuis des sources qu'elles jugent crédibles et accessibles.

## Protocole de test des citations

Pour chaque requête cible (liste dans CLAUDE.md, 10-20 requêtes) :

1. **Perplexity** : tester la requête, relever le panneau Sources (ordre = importance)
2. **Google AI Overviews** : recherche web `[requête]` → l'AI Overview apparaît-il ? qui est cité ?
3. **ChatGPT / Copilot** : via web search, identifier quelles sources reviennent pour cette requête
4. **GSC** : croiser avec le filtre searchAppearance AI Overviews

Logger chaque test dans `data/ai-citations/YYYY-MM-DD.json` :
```json
{"query": "...", "platform": "perplexity", "our_site_cited": false, "citation_rank": null,
 "competitors_cited": [{"domain": "...", "rank": 1, "content_type": "definition|steps|table|faq|stats"}],
 "extracted_text_pattern": "description du bloc extrait"}
```

## Analyse de gap concurrentiel (le cœur du skill)

Pour chaque requête où un concurrent est cité et pas nous, produire un diagnostic en 4 points :

1. **Pourquoi lui ?** — Analyser la page citée : quel bloc a été extrait ? (définition dans les 300 premiers mots ? tableau comparatif ? FAQ avec schema ?) Quelle autorité ? (DA via Semrush, auteur nommé, données originales, fraîcheur)
2. **Pourquoi pas nous ?** — Avons-nous une page sur le sujet ? Si oui : structure non extractible ? bloquée aux bots IA ? enterrée ? Si non : gap de contenu.
3. **Le fix** — Action précise : "ajouter un bloc définition de 2 phrases en tête de [URL]", "convertir la comparaison narrative en tableau", "ajouter schema FAQPage", "créer une page dédiée avec pattern X".
4. **Effort estimé** — quick fix (< 1h) / réécriture (1 journée) / création (plusieurs jours).

## Vérifications techniques systématiques

- **robots.txt** : vérifier l'accessibilité de https://www.[domaine]/robots.txt et l'absence de blocage sur les User-Agents des bots IA (GPTBot, PerplexityBot, ClaudeBot, Google-Extended, OAI-SearchBot).

  **Distinguer impérativement deux types d'échec** :

  a) **Échec réel côté site** : le serveur du site répond directement avec un code d'erreur (403, 404, 500), avec un Content-Type et Content-Length cohérents avec une vraie réponse serveur, et une chaîne de connexion qui atteint le serveur cible (visible via curl --verbose). Dans ce cas, c'est une vraie alerte à remonter en tête de rapport avec sévérité critique. Formuler : "robots.txt inaccessible côté serveur ([DOMAINE]), blocage bot IA suspecté — ticket IT recommandé."

  b) **Échec d'environnement (proxy d'egress, WAF de test, sandbox restrictif)** : la connexion est coupée au niveau de l'infrastructure d'exécution AVANT d'atteindre le serveur cible (ex. `HTTP proxy tunnel` qui répond 403 sur CONNECT, ou message `connect_rejected` d'un proxy local). Dans ce cas, NE PAS traiter comme une alerte critique du site. Formuler dans le rapport : "robots.txt non vérifiable depuis l'environnement d'exécution actuel (limitation proxy d'egress). Vérification à faire manuellement depuis un navigateur externe pour lever le doute."

  Pour distinguer les deux, exécuter au minimum un test curl avec User-Agent Chrome standard (baseline) et vérifier via `curl --verbose` ou `$HTTPS_PROXY/__agentproxy/status` si le refus vient du proxy local ou du serveur distant.
- Contenu rendu côté serveur (pas JS-only)
- Schema : FAQPage, HowTo, Article, Organization
- Stats avec attribution ("Selon [Source] ([Année]), ...") — les stats nues sont dépriorisées

## Outreach automatique

Quand le gap vient d'un manque d'autorité (le concurrent est cité parce qu'il est référencé par des sources que l'IA consulte), générer des messages d'outreach (voir prompts/06). Cibles : sites qui citent le concurrent, annuaires sectoriels, publications qui font des roundups sur le sujet. Le message est généré, l'envoi reste humain.

## Sortie standard

JSON pour le scoring + résumé français avec confiance taguée :
- 🟢 vérifié (test de citation effectué cette semaine)
- 🟡 probable (pattern observé, non re-testé)
- 🔴 hypothèse

Ne jamais présenter une hypothèse GEO comme une certitude : ce champ évolue vite.
