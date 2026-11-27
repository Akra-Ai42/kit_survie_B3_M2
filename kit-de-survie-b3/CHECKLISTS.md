# Checklists

> ⚠️ Calendrier de session, durées de soutenance et ordre de passage : à confirmer (voir `POINTS_A_TRANCHER.md`).

## Tout au long de l'année
- [ ] Le dépôt Git est distant, à jour, avec des commits réguliers et attribuables.
- [ ] La veille tourne au moins 1 h par semaine, avec des synthèses datées (C6).
- [ ] Chaque incident rencontré est tracé dans une issue (matière première pour C21).
- [ ] L'onglet Concordance de `03_gabarits/gabarits_certif_B3.xlsx` est mis à jour à chaque projet.

## Avant chaque rendu de rapport
- [ ] Encadré « Ma contribution » en tête du rapport.
- [ ] Une section par compétence, dans l'ordre du référentiel.
- [ ] Chaque critère a sa preuve (lien Git, capture, test, schéma).
- [ ] Les liens Git fonctionnent pour un lecteur extérieur.
- [ ] Format accessible : titres hiérarchisés, texte alternatif, contrastes, tableaux simples.
- [ ] Annexe de concordance complète.
- [ ] Aucune donnée personnelle réelle, aucun mot de passe, aucune clé API en clair.

## E1 : Données
- [ ] Les 5 types de sources sont extraits par script (API REST, fichier, scraping, BDD, big data).
- [ ] Requêtes SQL documentées, optimisations expliquées.
- [ ] Script d'agrégation avec avant / après chiffré.
- [ ] MCD / MPD Merise, registre des traitements, procédures de tri avec fréquence.
- [ ] API REST sécurisée et documentée en OpenAPI.

## E2 : Service d'IA
- [ ] Planning de veille, grille de fiabilité des sources, synthèses accessibles.
- [ ] Benchmark : services étudiés, non étudiés, écartés et pourquoi, éco-responsabilité, prérequis.
- [ ] Service installé, configuré, monitorage du service opérationnel, documentation accessible.

## E3 : Modèle et MLOps
- [ ] API du modèle authentifiée, OWASP, tests sur tous les points de terminaison.
- [ ] Intégration dans l'application, gestion de l'expiration des jetons, tests d'intégration.
- [ ] Monitorage du modèle testé en bac à sable puis opérationnel, restitution en temps réel.
- [ ] Tests du modèle (données, préparation, entraînement, évaluation), couverture calculée.
- [ ] Chaîne de livraison continue du modèle : test des données, entraînement, validation, livraison.
- [ ] Scénario de démonstration écrit et répété ; vidéo de secours.

## E4 : Application
- [ ] User stories avec critères d'accessibilité fondés sur WCAG ou RGAA.
- [ ] Architecture, diagramme de flux, preuve de concept en pré-production et conclusion.
- [ ] Backlog, rituels et pilotage traçables.
- [ ] Code sécurisé (OWASP), éco-conçu, tests des composants métier et de la gestion des accès.
- [ ] CI qui exécute les tests ; CD qui package puis livre.
- [ ] Scénario de démonstration écrit et répété ; vidéo de secours.

## E5 : Monitorage et incident
- [ ] Métriques et seuils d'alerte documentés ; outils installés ; alertes testées.
- [ ] Journalisation respectueuse des données personnelles.
- [ ] Incident : reproduit en dev, débogage tracé dans l'issue, correctif en merge request, test de non-régression.
