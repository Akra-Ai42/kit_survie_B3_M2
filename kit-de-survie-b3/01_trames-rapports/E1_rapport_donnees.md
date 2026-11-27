# Rapport E1 : Collecte, stockage et mise à disposition des données

**Candidat** : · **Projet support** : · **Dépôt(s) Git** :

> **Ma contribution** : ce que j'ai fait moi-même / ce qui a été fait par l'équipe.

## 1. Présentation du projet et de son contexte
Acteurs, objectifs fonctionnels et techniques, environnements et contraintes techniques, **budget**, organisation du travail et **planification**.

## 2. Spécifications techniques
Technologies et outils, services externes, langages, exigences d'accessibilité (disponibilité, accès). Périmètre complet : tous les moyens d'extraction et d'agrégation jusqu'au jeu de données brutes final.

## 3. C1 : Automatiser l'extraction des données
| Source | Type | Contraintes (documentation, confidentialité, quotas) | Script |
|---|---|---|---|
| | API REST | | |
| | Fichier de données | | |
| | Scraping | | |
| | Base de données | | |
| | Système big data | | |

Structure du script : point de lancement → initialisation (dépendances, connexions) → règles de traitement → gestion des erreurs et exceptions → fin de traitement et sauvegarde. Preuve que **toutes** les données visées sont récupérées.

## 4. C2 : Requêtes SQL d'extraction
Pour chaque requête (SGBD et système big data) : objectif, sélections, filtrages, conditions, jointures, **optimisations appliquées** (index, filtrage précoce, partitions…) et leur effet mesuré.

## 5. C3 : Agrégation et nettoyage
Règles d'agrégation, détection et suppression des entrées corrompues (manquantes, partielles), homogénéisation des formats (dates, unités, types). Avant / après chiffré. Documentation : dépendances, commandes, logique de l'algorithme.

## 6. C4 : Base de données conforme au RGPD
- MCD et MPD au formalisme **Merise**
- Choix du SGBD justifié
- Procédure d'installation reproductible
- Script d'import et sa documentation (à la racine du dépôt)
- **Registre des traitements** de données personnelles
- **Procédures de tri** : quelles données, quels traitements, quelle fréquence

## 7. C5 : API REST de mise à disposition
Points de terminaison, règles d'authentification et d'autorisation, sécurisation (Top 10 OWASP API), documentation OpenAPI, preuve que l'API sert toutes les données prévues.

## 8. Bilan
Ce qui fonctionne, limites, améliorations.

## Annexes
Concordance critère → preuve · liens Git · extraits de documentation.
