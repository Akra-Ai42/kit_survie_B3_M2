# Évaluation des modèles et programme d'IA (C29, C32)
## 1. Métrique principale

| Métrique | Pourquoi pour ce métier | Coût d'une erreur |
|---|---|---|
| (ex. WAPE) | | (ex. sous-prévoir = renforts trop tardifs) |

## 2. Tableau comparatif

| Itération | Modèle | Données / features | Métrique principale | Métriques secondaires | Temps d'entraînement | Empreinte | Décision |
|---|---|---|---|---|---|---|---|
| 0 | **Modèle de référence** (ex. naïf saisonnier, régression simple) | | | | | | Référence |
| 1 | | | | | | | |
| 2 | | | | | | | |

Chaque ligne correspond à une entrée du journal d'expériences (ex. MLflow). **Les ajustements entre deux itérations sont expliqués.**

## 3. Retours clients

| Date | Interlocuteur métier | Retour | Ce qui a changé dans le modèle ou l'affichage |
|---|---|---|---|
| | | | |

Ce critère est souvent oublié : la grille demande que l'évaluation **intègre de façon argumentée** ces retours.

## 4. Analyse critique

- Biais : sur quels sous-groupes le modèle se trompe-t-il davantage ?
- Explicabilité : quels facteurs pèsent le plus ? Comment l'utilisateur le voit-il ?
- Limites et conditions de validité.

## 5. Programme d'IA

```mermaid
flowchart LR
  S[(Sources)] --> E[ETL] --> Q{Contrôle qualité}
  Q -- OK --> FS[Features] --> MD[Modèle] --> P[Prédiction + explication]
  Q -- KO --> AL[Alerte qualité]
  P --> APP[Application BC03]
  P --> MON[Suivi de dérive]
```

Entrées, traitements, sorties, fréquence d'exécution, intégration à l'application, surveillance en production.
