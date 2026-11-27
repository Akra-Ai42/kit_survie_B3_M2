# PERT et chemin critique (C15)
## Table des tâches

| Code | Tâche | Fonctionnel / non fonctionnel | Durée (j) | Charge (j/h) | Coût (€) | Antécédents |
|---|---|---|---|---|---|---|
| A | Cadrage | Non fonctionnel | 5 | 10 | | Aucun |
| B | Cahier des charges | Non fonctionnel | 10 | 20 | | A |
| C | Plateforme de données | Fonctionnel | 15 | 30 | | B |
| D | Application | Fonctionnel | 20 | 60 | | B |
| E | Intégration du modèle | Fonctionnel | 10 | 20 | | C, D |
| F | Recette et déploiement | Non fonctionnel | 5 | 15 | | E |

*Valeurs d'exemple, à remplacer. Les coûts et charges se reportent dans l'onglet WBS de `gabarits_pilotage.xlsx`.*

## Calcul

Pour chaque tâche : date au plus tôt (début, fin), date au plus tard, **marge totale**. Le chemin critique est la suite des tâches de marge nulle. Montrez le calcul, pas seulement le résultat.

## Diagramme (exemple)

```mermaid
flowchart LR
  A["A · Cadrage · 5 j"] --> B["B · CDC · 10 j"]
  B --> C["C · Plateforme · 15 j"]
  B --> D["D · Application · 20 j"]
  C --> E["E · Intégration · 10 j"]
  D --> E
  E --> F["F · Recette · 5 j"]
  classDef critique fill:#ffd6d6,stroke:#c00,stroke-width:2px
  class A,B,D,E,F critique
```

Ici, le chemin critique est A → B → D → E → F (50 jours) ; C a 5 jours de marge.
