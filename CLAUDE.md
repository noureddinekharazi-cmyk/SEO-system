# SEO OS — dormakaba France

Système d'exploitation SEO autonome. Ce fichier est la source de vérité business : le scoring, les briefs et les rapports en dépendent directement.

## 1. Contexte business

- **Site** : https://www.dormakaba.fr
- **Propriété GSC** : `https://www.dormakaba.com/fr-fr/` (à utiliser comme argument `--site` du script d'extraction)

> **Note historique** : la seule propriété GSC accessible est https://www.dormakaba.com/fr-fr/. Le système suit donc directement le contenu français réel (dormakaba.fr redirige au niveau infrastructure vers cette URL). Il n'y a pas de split d'autorité à gérer — la note structurelle ci-dessous documente uniquement la préférence des IA entre contenu FR et EN, pas un problème de tracking.

- **Activité** : solutions de contrôle d'accès, portes automatiques, ferme-portes, serrures et systèmes de sécurité pour bâtiments professionnels (B2B).
- **brand_terms** : `["dormakaba", "dorma", "kaba"]`

### Page de conversion finale (hors périmètre GSC)
Le formulaire de contact/devis est hébergé sur `https://www.dormakaba.com/fr-fr/general-contact-form` — domaine `.com` distinct de la propriété GSC `.fr`. Ce que ça implique pour le système :
- Les clics organiques vers ce formulaire n'apparaissent pas dans GSC
- Le seo-reporter ne doit PAS chercher à mesurer la conversion via GSC
- La mesure des conversions se fait via GA4 (hors périmètre de ce système à ce stade)
- Le funnel type organique = page catégorie/fiche produit → menu → formulaire contact

### Note structurelle — compétitivité contenu FR vs EN sur .com (à trancher fin juillet 2026)
Constat du run de 2026-07-08 : les citations IA de dormakaba (tests sur 20 requêtes cibles) pointent systématiquement vers [www.dormakaba.com](https://www.dormakaba.com), et il reste à confirmer si elles renvoient vers le contenu français (`/fr-fr/...`, déjà suivi par GSC) ou vers le contenu anglais international (`/en/...`). Ce n'est pas un problème de propriété GSC à basculer — la propriété `https://www.dormakaba.com/fr-fr/` suit déjà le bon périmètre — mais potentiellement un problème de compétitivité du contenu FR face au contenu EN dans les citations IA.

Investigation à mener : identifier si les citations `.com` renvoient vers le contenu français (`dormakaba.com/fr-fr/...`) ou vers le contenu anglais international (`.com/en/...`), et arbitrer la stratégie :
- Cas contenu FR déjà cité : pas d'action de tracking nécessaire, suivre l'évolution normalement
- Cas contenu EN cité sur des requêtes FR : problème de compétitivité du contenu FR, à traiter par production/optimisation de contenu (hreflang, autorité thématique, fraîcheur)

Cette décision est en attente — le système continue de tracker `https://www.dormakaba.com/fr-fr/` en attendant l'arbitrage sur la stratégie de contenu.

### Valeur d'un lead qualifié
Fourchette large : 10 k€ à 1 M€ selon la taille du projet (petits installateurs → grands comptes bâtiment tertiaire).

**Indicateur de valeur potentielle par requête** (à appliquer par le seo-reporter dans le calcul du BI) : `lead_size_indicator = "high"` si la requête contient l'un des termes suivants → **+5 au Business Impact** :
- "entreprise", "grand", "grande", "tertiaire", "erp", "bâtiment", "industrie", "industriel", "professionnel", "hôtel", "hôtellerie", "hospitalier", "hôpital", "administratif", "administration"

### Objectif trimestriel (Q3 2026)
- **100 leads qualifiés / mois** via canal organique (SEO + citations IA)
- **Croissance de la part de trafic organique** sur les clusters prioritaires (voir §3)
- Le seo-reporter utilise cet objectif pour arbitrer les priorités : à effort égal, une opportunité qui contribue plausiblement à ces 100 leads/mois passe devant une opportunité de pur volume sans conversion.

## 2. Concurrents

### Prioritaires (analyse hebdo par ai-visibility-analyst)
- **Assa Abloy** (leader mondial, présent sur tous les clusters)
- **GEZE** (spécialiste ferme-portes et portes automatiques — concurrent frontal sur les 2 plus gros clusters)
- **Portalp** (français, portes automatiques + tourniquets, forte visibilité SERP FR)

### Observation trimestrielle (revue tous les 3 mois)
Record, Vachette, Fichet, Yale, Bricard, Allegion.

Un concurrent en observation peut être promu en prioritaire s'il commence à être cité sur ≥ 3 requêtes cibles du §4.

## 3. Clusters produits et verticaux

Le scoring et les briefs utilisent cette taxonomie pour le maillage et l'autorité thématique.

| # | Cluster | Type | Volume GSC 28j (impr.) | Pages principales |
|---|---|---|---|---|
| 1 | Ferme-portes & fermeture de porte | Produit | 7 024 | `/ferme-portes-et-verrouillages/ferme-portes` + fiches TS-93, TS-90, TS-91, TS-9291, BTS-80, ITS-96 |
| 2 | Portes automatiques coulissantes/vitrées | Produit | 3 735 | `/portes-coulissantes-automatiques`, fiches ED-100/250, ES-200 |
| 3 | Portes tambour & tourniquets | Produit | 2 839 | `/portes-tambour`, `/tourniquets` |
| 4 | Serrures & verrouillage | Produit | 1 557 | `/serrures-a-verrouillage-automatique`, `/serrures-mecaniques`, EM ventouses |
| 5 | Contrôle d'accès & identification | Produit | 808 | `/cylindres-electroniques`, `/lecteurs-controle-d'acces` |
| 6 | Couloirs de contrôle d'accès rapide | Produit | 485 | `/couloirs-de-controle-d'acces-et-de-passage` |
| 7 | Sécurité incendie / anti-panique / PMR | Transversal réglementaire | 368 | `/barres-anti-panique-et-plaques-de-poussee`, TV-200, portillons PMR |
| 8 | Hôtellerie | Vertical business | 279 | `/serrures-d'hotel-electroniques`, `/secteurs/hotellerie` |

**Règle pour le content-strategist** : les briefs du cluster 7 (réglementaire) sont angle "norme + solution conforme". Les briefs du cluster 8 (hôtellerie) sont angle "décisionnel sectoriel : sécurité client, expérience, normes ERH". Les briefs des clusters produits (1-6) sont angle "choix technique + comparaison".

## 4. Pages money

Pages à intention d'achat B2B — leur BI est calculé à 85-100.

**Catégories produits (BI 90-100)** :
- `/offre/produits/ferme-portes-et-verrouillages/ferme-portes`
- `/offre/produits/portes-automatiques-et-obstacles-physiques/portes-coulissantes-automatiques`
- `/offre/produits/ferme-portes-et-verrouillages/serrures-a-verrouillage-automatique`
- `/offre/produits/portes-tambour`
- `/offre/produits/tourniquets`
- `/offre/produits/couloirs-de-controle-d'acces-et-de-passage`
- `/offre/produits/cylindres-electroniques`
- `/offre/produits/lecteurs-controle-d'acces`
- `/offre/produits/barres-anti-panique-et-plaques-de-poussee`
- `/offre/produits/serrures-d'hotel-electroniques`
- `/secteurs/hotellerie`

**Fiches produits phares (BI 85-95)** :
- `/.../ferme-portes/ferme-porte-encastre-its-96--do_88`
- `/.../operateurs-de-portes-battantes/ed-100ed-250--do_342`
- `/.../ferme-portes/ferme-porte-a-glissiere-ts-93-systeme--do_207`
- `/.../ferme-portes/ferme-porte-a-glissiere-ts-90-impulse--do_190`
- `/.../mecanismes-pour-portes-coulissantes/es-200-es-200-co48--do_172`
- `/.../ferme-portes/pivot-de-sol-bts-80-systeme--do_286`
- `/.../ferme-portes/ferme-porte-ts-9291--do_197`
- `/.../systemes-pour-issues-de-secours/tv-200-tv-200-dcw--do_3010`
- `/.../ferme-portes/ferme-porte-ts-91-pack-metal--do_41406`
- `/.../ferme-portes-et-verrouillages/verrouillage/em-ventouses-electromagnetiques--do_9904`

**Pages institutionnelles (BI 30-50)** : `/a-propos-de`, `/service` — présentes au reporting mais pas des priorités d'optimisation SEO tant que les pages produits n'ont pas été traitées.

## 4b. Attribution des experts à la validation (post-brief)

Les experts dormakaba ne sont PAS attribués automatiquement par le content-strategist lors de la génération des briefs. Ils sont attribués par Oussama au moment de la validation humaine du contenu produit à partir du brief.

### Règle pour le content-strategist
Lors de la génération d'un brief, laisser le champ `author` du schema JSON-LD avec cette valeur explicite :

```json
"author": {
  "@type": "Person",
  "name": "TO_BE_ASSIGNED_AT_VALIDATION",
  "jobTitle": "TO_BE_ASSIGNED_AT_VALIDATION"
}
```

Ne PAS lever de décision humaine dans le rapport lundi pour l'attribution d'auteur — ce n'est plus une décision bloquante, mais un geste post-validation.

### Commande d'attribution
Quand Oussama valide un contenu et souhaite y attacher un expert, il utilise la commande naturelle suivante à Claude Code :

> "Attribue l'expert [Nom Prénom, Fonction] au brief/contenu [nom du fichier ou URL]. Applique la substitution dans le schema JSON-LD (name + jobTitle), ajoute une bio courte de 1-2 phrases en tête ou pied d'article, et propose-moi le contenu final prêt à publier."

Claude Code doit alors :
1. Localiser le fichier du brief ou du contenu concerné
2. Remplacer les deux TO_BE_ASSIGNED_AT_VALIDATION par les vraies valeurs
3. Générer une bio courte cohérente avec la fonction et le cluster du brief
4. Retourner le contenu final actualisé (ne pas commit automatiquement — Oussama valide et publie)

### Historique des experts utilisés (à alimenter au fil des attributions)
Cette section se remplira au fur et à mesure que des experts seront attribués et validés. Format à chaque nouvel expert utilisé :
- **Nom Prénom** — Fonction officielle — Clusters d'expertise — Date de première attribution — Contenu associé

(Aucun expert enregistré pour l'instant — la liste s'alimente naturellement à chaque validation.)

## 5. Requêtes cibles pour la visibilité IA (20 requêtes)

Classées par angle stratégique. Le subagent ai-visibility-analyst teste les 20 chaque semaine et priorise les actions selon le groupe.

### Groupe 1 — Ancrage immédiat (position forte, optim GEO priorité 1)
1. maintenance porte tambour (pos. 3,1 — `/checklist-portes-automatiques`)
2. couloir de passage (pos. 4,3 — `/couloirs-de-controle-d'acces-et-de-passage`)
3. serrure hotel (pos. 4,9 — `/serrures-d'hotel-electroniques`)
4. porte automatique antipanique (pos. 4,9 — fiche antipanique)

### Groupe 2 — Émergentes (à saisir avant les concurrents)
5. porte d'intérieur automatique (pos. 8,3 — `/portes-coulissantes-automatiques`) [ex-nihilo]
6. groom porte lourde (pos. 10,4 — `/ferme-portes`) [×22,6]
7. lecteur de badge (pos. 9,4 — `/lecteurs-controle-d'acces`) [ex-nihilo]

### Groupe 3 — Volume + potentiel de citation
8. tourniquet (pos. 8,3 — `/tourniquets`)
9. serrure automatique (pos. 6,0 — `/serrures-a-verrouillage-automatique`)
10. barre anti panique (pos. 8,1 — `/barres-anti-panique-et-plaques-de-poussee`)
11. verrou automatique (pos. 12,1 — `/serrures-a-verrouillage-automatique`)

### Groupe 4 — Réglementaire (les IA traitent bien ces contenus)
12. porte coupe feu fermeture automatique (pos. 29,5)
13. ferme porte coupe feu (pos. 12,8)
14. portillon pmr (pos. 16,9)
15. porte automatique pmr (pos. 15,7)

### Groupe 5 — Sectoriel B2B à ancrer
16. contrôle d'accès entreprise (pos. 10,8)
17. cylindre électronique (pos. 29,4)
18. serrure rfid (pos. 26,1)
19. serrure connectée hotel (pos. 7,4)
20. porte automatique hotel (pos. 15,3)

## 6. Stratégie GEO à deux niveaux

Constat métier : les acheteurs B2B industriels tapent des mots-clés produits ("serrure automatique") plutôt que des questions naturelles ("comment choisir une serrure automatique"). Mais les IA reformulent en interne les recherches en questions naturelles quand elles produisent leurs réponses.

**Niveau 1 — Ancrage (piloté par le suivi hebdo ai-visibility-analyst)**
Objectif : être cité sur les 20 requêtes du §5. Actions : optimisation GEO des pages ancres existantes (bloc définition, FAQ, schema, stats attribuées, autorité auteur).

**Niveau 2 — Offensive (piloté par les briefs content-strategist)**
Objectif : être cité sur des questions longues absentes de GSC mais massivement traitées par les IA. Actions : création de blocs de contenu répondant explicitement à des questions du type "quelle différence entre X et Y", "quelle norme pour Z", "comment choisir W pour ERP".

Un brief produit par content-strategist doit **toujours contenir les deux niveaux** : optimisation ancrage sur la requête cible ET blocs de contenu répondant à 3-5 questions longues connexes.

## 7. Règles opérationnelles

### Extraction GSC
- Utiliser `.venv/bin/python setup/gsc_extract.py --site https://www.dormakaba.com/fr-fr/`
- Environnement Python isolé dans `.venv/` (venv du projet, ne jamais utiliser le Python système)
- Ne JAMAIS écraser les snapshots dans `data/gsc/` — chaque snapshot est daté et conservé pour la calibration prédiction vs réalité

### Backlog
- `backlog.json` en racine — mise à jour incrémentale, jamais de recréation
- Après chaque routine vendredi : renseigner `measured_result` sur les opportunités traitées

### Actions interdites sans validation humaine
- Modification robots.txt
- Redirections (301/302 massives)
- Suppression de pages
- Envoi d'outreach (les messages sont générés, l'envoi est humain)
- Publication de contenu (les briefs sont générés, la publication est humaine)

### Routines
Voir §8.

### Langue de travail : français.

## 8. Routines

### ROUTINE LUNDI — Analyse & Priorisation
1. `.venv/bin/pip install --quiet google-api-python-client google-auth-oauthlib google-auth openpyxl` (si venv fraîchement recréé)
2. `.venv/bin/python setup/gsc_extract.py --site https://www.dormakaba.com/fr-fr/ --days 28`
3. Une fois par mois (le premier lundi) : lancer aussi `--months 16` pour rafraîchir la base tendancielle
4. Subagent **gsc-analyst** : analyse du snapshot du jour (skill gsc-analysis)
5. Subagent **ai-visibility-analyst** : tests des 20 requêtes cibles du §5 sur AI Overviews / Perplexity / ChatGPT (skill ai-visibility)
6. Subagent **seo-reporter** : scoring + mise à jour incrémentale de backlog.json (skill opportunity-scoring, en appliquant le `lead_size_indicator` du §1)
7. Subagent **content-strategist** : briefs complets pour le TOP 3 → `briefs/YYYY-WW-[slug].md`
8. Écrire `reports/YYYY-WW-monday-plan.md` (skill seo-weekly-ops)

### ROUTINE VENDREDI — Audit & Reporting
1. Subagent **tech-seo-auditor** : audit technique (skill seo-weekly-ops)
2. `.venv/bin/python setup/gsc_extract.py --site https://www.dormakaba.com/fr-fr/ --days 7` → deltas sur pages traitées
3. Subagent **ai-visibility-analyst** en mode re-test → citations gagnées/perdues
4. Subagent **seo-reporter** : mise à jour des `measured_result` du backlog + rapport (skill opportunity-scoring + seo-weekly-ops)
5. Écrire `reports/YYYY-WW-friday-report.md` et `reports/YYYY-WW-report.xlsx`
