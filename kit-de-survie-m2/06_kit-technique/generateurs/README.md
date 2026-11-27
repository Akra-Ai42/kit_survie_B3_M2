# Générateurs de données synthétiques

Règles communes à tous les générateurs :

1. **Graine fixe** (`--seed`) : deux exécutions identiques produisent les mêmes données.
2. **Aucune donnée réelle** ; les identifiants de personnes sont des pseudonymes générés.
3. **Imperfections volontaires** : valeurs manquantes, doublons, horodatages décalés. Le contrôle qualité fait partie de l'évaluation (C30).
4. Sortie en **Parquet partitionné** (par date), plus un **dictionnaire de données**.
5. Une option `--taille` permet de produire un échantillon léger pour le dépôt Git, et le volume complet en local.

| Script | Produit | Utilisable pour |
|---|---|---|
| `generer_series_frequentation.py` | Comptages horaires par entité (ligne, service, station) avec saisonnalité, météo, vacances, anomalies | Canopée (cas A), Clinavia (cas A), Vélia ; modèle pour les autres générateurs |

Exemple :

```bash
pip install pandas numpy pyarrow
python generer_series_frequentation.py --entites 24 --jours 365 --seed 42 --sortie ../data/frequentation
# → ../data/frequentation/donnees/ (Parquet) + ../data/frequentation/DICTIONNAIRE.md
```
