# Problématique big data et base analytique (C28, C31)
## Question métier

Une phrase, formulée comme le métier la poserait. Ex. : « Combien de passages aux urgences dans les 10 prochains jours ? »

## Les 3 V, chiffrés

| Dimension | Mesure | Valeur | Conséquence technique |
|---|---|---|---|
| **Volume** | Lignes, Go, historique | | (ex. ne tient pas en mémoire → traitement par lots, Parquet partitionné) |
| **Vélocité** | Fréquence d'arrivée, latence attendue | | (ex. flux à la minute → ingestion incrémentale) |
| **Variété** | Types de sources et de formats | | (ex. tabulaire + texte + images → schémas distincts) |

Un projet ML sur un petit fichier ne coche pas ce critère : justifiez pourquoi votre cas relève du big data.

## Stratégie et outils comparés

| Étape | Option 1 | Option 2 | Choix | Justification (volume, coût, sobriété) |
|---|---|---|---|---|
| Stockage | | | | |
| Transformation | (ex. pandas) | (ex. Polars, DuckDB, PySpark) | | |
| Orchestration | | | | |
| Suivi des expériences | | | | |

## Base de données analytique

- Modèle : schéma en étoile (faits / dimensions) ou tables partitionnées.
- Partitionnement et index choisis, et pourquoi.
- **Performances mesurées** : temps des requêtes types avant / après optimisation, taille sur disque.

| Requête type | Avant | Après | Optimisation appliquée |
|---|---|---|---|
| | | | |

## Éco-conception du cycle ETL

Volume réellement traité, fréquence d'exécution, empreinte mesurée (ex. CodeCarbon), choix de sobriété.
