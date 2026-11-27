# Critères d'évaluation, compétence par compétence

Version checklist du référentiel d'évaluation RNCP37827. Les formulations sont condensées : **en cas de doute, le PDF officiel fait foi** (lien dans [`README.md`](README.md)).

Cochez une case quand la preuve existe **et** que vous pouvez la montrer au jury.

---

## E1 : Mise en situation (C1 à C5) · Bloc 1

**Critères transverses à l'épreuve**
- [ ] Présentation du projet complète : acteurs, objectifs fonctionnels et techniques, environnements, contraintes, budget, organisation, planification
- [ ] Spécifications techniques : technologies, services externes, langages, accessibilité (disponibilité, accès)
- [ ] Périmètre des spécifications complet : tous les moyens d'extraction et d'agrégation jusqu'au jeu de données brutes final

**C1 : Extraction automatisée**
- [ ] Le script récupère toutes les données visées
- [ ] Le script comprend : point de lancement, initialisation des dépendances et connexions, règles de traitement, gestion des erreurs et exceptions, fin de traitement et sauvegarde
- [ ] Le script est versionné sur un dépôt Git
- [ ] Sources mixées : **API REST + fichier + scraping + base de données + système big data**

**C2 : Requêtes SQL**
- [ ] Les requêtes extraient effectivement les données visées
- [ ] La documentation explique sélections, filtrages, conditions, jointures
- [ ] La documentation explicite les **optimisations** appliquées

**C3 : Agrégation**
- [ ] Le script agrège, nettoie et normalise en un seul jeu de données
- [ ] Le script est versionné sur Git
- [ ] Documentation : dépendances, commandes, logique de l'algorithme, choix de nettoyage et d'homogénéisation

**C4 : Base de données RGPD**
- [ ] Modélisation au formalisme **Merise**
- [ ] Le modèle physique s'intègre sans erreur à la création de la base
- [ ] Choix du SGBD justifié par la modélisation et les contraintes
- [ ] Les procédures d'installation décrites (base et API) sont reproductibles
- [ ] Le script d'import fonctionne ; sa documentation est à la racine du même dépôt Git
- [ ] La documentation couvre dépendances et commandes d'exécution
- [ ] **Registre des traitements** de données personnelles complet
- [ ] **Procédures de tri** des données personnelles rédigées, avec traitements et **fréquence**

**C5 : API de mise à disposition**
- [ ] Documentation couvrant tous les points de terminaison
- [ ] Documentation des règles d'authentification et/ou d'autorisation
- [ ] Documentation conforme à un standard (ex. OpenAPI)
- [ ] L'API restreint l'accès par authentification ou autorisation
- [ ] L'API permet de récupérer toutes les données prévues par les spécifications

---

## E2 : Cas pratique (C6 à C8) · Bloc 2

**C6 : Veille**
- [ ] Thématique portant sur un outil ou une réglementation mobilisé dans la mise en situation
- [ ] Temps de veille planifiés, **au moins 1 h par semaine**
- [ ] Outils d'agrégation cohérents avec les sources et le budget (RSS, réseaux sociaux, newsletters…)
- [ ] Synthèses communiquées dans un **format accessible**
- [ ] Synthèses répondant à la thématique
- [ ] Sources fiables : auteur identifié et compétent, sans intérêt personnel ; contenu daté, sourcé, bien rédigé ; site structuré ; sources accessibles privilégiées ; information recoupée

**C7 : Benchmark de services d'IA**
- [ ] Expression de besoin reformulée : objectifs et contraintes
- [ ] Liste des services **étudiés et non étudiés**
- [ ] Raisons d'écarter chaque service explicitées
- [ ] Niveau d'adéquation de chaque service pour chaque ensemble fonctionnel
- [ ] Démarche **éco-responsable** de chaque service évaluée
- [ ] Contraintes techniques et prérequis de chaque solution
- [ ] Conclusions séparant clairement les services adaptés (avantages / inconvénients) des services inadaptés

**C8 : Paramétrage d'un service**
- [ ] Service installé et accessible (authentification éventuelle)
- [ ] Service configuré conformément aux besoins et contraintes
- [ ] **Monitorage du service opérationnel**
- [ ] Documentation : gestion des accès, installation, tests, dépendances, interconnexions, données impliquées
- [ ] Documentation communiquée dans un format accessible

---

## E3 : Mise en situation (C9 à C13) · Bloc 2 · avec démonstration

**C9 : API exposant un modèle**
- [ ] Accès au modèle restreint par authentification
- [ ] Accès aux fonctions du modèle conforme aux spécifications
- [ ] Recommandations Top 10 OWASP API intégrées quand nécessaire
- [ ] Sources versionnées sur un dépôt Git distant
- [ ] Tests couvrant **tous** les points de terminaison ; ils s'exécutent sans bug ; résultats correctement interprétés
- [ ] Documentation : architecture, tous les points de terminaison, règles d'authentification
- [ ] Documentation et API conformes à un standard (ex. OpenAPI) ; documentation accessible

**C10 : Intégration dans une application**
- [ ] Application de départ installée et fonctionnelle en développement
- [ ] Communication avec l'API fonctionnelle
- [ ] Authentification et renouvellement (expiration de jetons) gérés selon la documentation
- [ ] Tous les points de terminaison concernés intégrés selon les spécifications
- [ ] Adaptations d'interface intégrées
- [ ] Tests d'intégration couvrant tous les points de terminaison exploités ; exécution complète ; résultats interprétés
- [ ] Sources versionnées sur le dépôt de l'application

**C11 : Monitorage du modèle**
- [ ] Métriques expliquées sans erreur d'interprétation
- [ ] Outils adaptés au contexte et aux contraintes
- [ ] Au moins un vecteur de restitution **en temps réel** (dashboard, feuille de calcul…)
- [ ] Accessibilité prise en compte dans le choix de l'outil de restitution
- [ ] Chaîne **d'abord testée en bac à sable**
- [ ] Chaîne en état de marche : métriques évaluées et restituées
- [ ] Sources versionnées ; documentation d'installation, configuration et utilisation ; format accessible

**C12 : Tests automatisés du modèle**
- [ ] Cas de test listés : partie visée, périmètre, stratégie
- [ ] Outils de test cohérents avec l'environnement
- [ ] Tests intégrés selon la couverture établie
- [ ] Tests exécutés sans problème technique
- [ ] Sources versionnées (Git, DVC…)
- [ ] Documentation : installation de l'environnement de test, dépendances, exécution, **calcul de la couverture** ; format accessible

**C13 : Livraison continue du modèle**
- [ ] Documentation de toutes les étapes, tâches et déclencheurs
- [ ] Déclencheurs intégrés comme prévu
- [ ] Fichiers de configuration reconnus et exécutés
- [ ] Étape de **test des données** intégrée, sans erreur
- [ ] Étapes de test, entraînement et validation du modèle intégrées, sans erreur
- [ ] Sources de la chaîne versionnées
- [ ] Documentation d'installation, configuration et test de la chaîne ; format accessible

---

## E4 : Mise en situation (C14 à C19) · Bloc 3 · avec démonstration

**C14 : Analyse du besoin**
- [ ] Modélisation des données selon un formalisme (Merise, entités-relations…)
- [ ] Modélisation des parcours utilisateurs selon un formalisme (schéma fonctionnel, wireframes…)
- [ ] Chaque spécification : contexte, scénarios d'utilisation, critères de validation
- [ ] Objectifs d'accessibilité **dans les critères d'acceptation** des user stories
- [ ] Objectifs d'accessibilité fondés sur un standard (WCAG, RGAA…)

**C15 : Cadre technique**
- [ ] Spécifications : architecture, dépendances, environnement d'exécution
- [ ] Services et prestataires éco-responsables favorisés
- [ ] **Diagramme de flux de données**
- [ ] **Preuve de concept** accessible et fonctionnelle en pré-production
- [ ] Conclusion de la preuve de concept permettant une décision sur la suite

**C16 : Coordination agile**
- [ ] Cycles, étapes, rôles, rituels et outils de la méthode respectés tout au long du projet
- [ ] Outils de pilotage disponibles (kanban, burndown, backlog…)
- [ ] Objectifs et modalités des rituels partagés avec les parties prenantes
- [ ] Éléments de pilotage accessibles à toutes les parties pendant tout le projet

**C17 : Développement**
- [ ] Environnement conforme aux spécifications techniques
- [ ] Interfaces conformes aux maquettes ; comportements et navigation conformes aux spécifications
- [ ] Composants métier fonctionnels
- [ ] Gestion des droits d'accès conforme
- [ ] Flux de données intégrés conformément aux spécifications
- [ ] Bonnes pratiques d'**éco-conception** respectées
- [ ] Top 10 OWASP implémenté quand nécessaire
- [ ] Tests couvrant au moins les composants métier et la **gestion des accès**
- [ ] Sources versionnées ; documentation (environnement, architecture, dépendances, tests) ; format accessible

**C18 : Intégration continue**
- [ ] Documentation : outils, étapes, tâches, déclencheurs
- [ ] Outil d'IC cohérent avec l'environnement
- [ ] Toutes les étapes préalables aux tests intégrées (build, configuration…)
- [ ] La chaîne exécute les tests disponibles
- [ ] Configurations versionnées ; documentation d'installation, configuration et test ; format accessible

**C19 : Livraison continue**
- [ ] Documentation de toutes les étapes, tâches et déclencheurs
- [ ] Fichiers de configuration reconnus et exécutés
- [ ] Étapes de **packaging** (build de conteneurs, minification…) sans erreur
- [ ] Étape de **livraison** (pull request…) exécutée **après** validation du packaging
- [ ] Sources versionnées ; documentation d'installation, configuration et test ; format accessible

---

## E5 : Cas pratique (C20, C21) · Bloc 3

**C20 : Surveillance de l'application**
- [ ] Liste des métriques avec **seuils d'alerte** pour chaque métrique à risque
- [ ] Choix d'outillage argumentés
- [ ] Outils installés et opérationnels, au minimum en local
- [ ] Règles de journalisation intégrées aux sources selon les métriques
- [ ] Alertes configurées et en état de marche
- [ ] Documentation d'installation et de configuration ; format accessible

**C21 : Résolution d'incident**
- [ ] Causes identifiées correctement
- [ ] Problème **reproduit en environnement de développement**
- [ ] Procédure de débogage documentée **depuis l'outil de suivi**
- [ ] Solution documentée étape par étape
- [ ] Solution versionnée (ex. merge request)
