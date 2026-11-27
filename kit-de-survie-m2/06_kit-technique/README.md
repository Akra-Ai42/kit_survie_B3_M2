# Kit technique

> Statut : **squelette à compléter par l'équipe pédagogique.** Les dossiers fil rouge annoncent une plateforme de données et des jeux synthétiques « fournis ». Ce dossier en pose la base.

## La plateforme de données commune

| Service | Rôle | Port local |
|---|---|---|
| PostgreSQL | Base applicative (BC03) et base analytique (BC05) | 5432 |
| Stockage Parquet | Fichiers partitionnés dans `./data/` (volume monté) | Aucun |
| Airflow | Orchestration des pipelines ETL | 8080 |
| MLflow | Suivi des expériences et des modèles | 5000 |
| Grafana | Visualisation et monitoring | 3000 |

Lancement :

```bash
cp .env.example .env      # puis changer les mots de passe
docker compose up -d
```

> Ne jamais committer le fichier `.env`. Aucun mot de passe ni adresse IP publique dans le dossier ou les dépôts.

## Données synthétiques

Le dossier [`generateurs/`](generateurs/README.md) contient les scripts qui produisent les jeux de données des fils rouges. Un premier générateur générique de séries temporelles de fréquentation est fourni comme modèle.

| Fil rouge | Jeux à générer | Volume cible | État |
|---|---|---|---|
| Clinavia | Séjours, passages aux urgences, événements horodatés (format proche PMSI) | ≈ 60 M d'événements / 5 ans | À faire |
| Canopée Agglo | Validations pseudonymisées, positions de bus, états des stations vélos, GTFS | ≈ 70 M positions / an | Base : `generer_series_frequentation.py` |
| Cartonord | Mesures de supervision à la seconde, images avec et sans défauts | ≈ 6 Md mesures / an (échantillon), images | À faire |
| Vélia, Mutuelle Opale | À définir | À définir | À faire |

Pour les apprenants, on livre un **échantillon** et le **script de génération** avec une graine fixe : le volume complet se régénère localement. C'est aussi ce que la grille accepte comme « jeu de données disponible sur Git ».

## Hébergement : piste à étudier

Le cluster GPU interne de l'école pourrait héberger une instance partagée de la plateforme et fournir le GPU nécessaire au cas d'usage vision de Cartonord, plutôt que chaque groupe monte son propre environnement.

## Exigences pour les dépôts des apprenants

- **Application (BC03)** : README, historique des contributions, pipeline CI visible (lint, tests, analyse de sécurité).
- **Programme (BC05)** : dépôt individuel, README, dictionnaire de données, jeu de données ou échantillon + script de génération, environnement reproductible (`requirements.txt` ou `pyproject.toml` versionné, ou Docker), journal des expériences (MLflow exporté).
