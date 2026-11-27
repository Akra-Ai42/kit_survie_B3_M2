# Processus métier en UML (C13, C22)
La grille du BC03 exige **trois** diagrammes de processus métier. Les diagrammes d'activité (avec couloirs par acteur) et de séquence sont les plus lisibles pour un jury. Pour chaque diagramme, ajoutez sous le schéma : les contraintes, l'existant, les **vulnérabilités identifiées et priorisées**.

## Diagramme d'activité (exemple)

```mermaid
flowchart TD
  start((Début)) --> A[Saisie de l'événement par l'utilisateur]
  A --> B{Données valides ?}
  B -- Non --> C[Message d'erreur accessible] --> A
  B -- Oui --> D[Enregistrement + journalisation]
  D --> E[Calcul du score par le modèle]
  E --> F{Seuil d'alerte dépassé ?}
  F -- Oui --> G[Alerte au responsable]
  F -- Non --> H[Mise à jour du tableau de bord]
  G --> H --> fin((Fin))
```

## Diagramme de séquence (exemple)

```mermaid
sequenceDiagram
  actor U as Utilisateur
  participant W as Application web
  participant API as API
  participant M as Service modèle
  participant DB as Base de données
  U->>W: Soumet une demande
  W->>API: Requête authentifiée (jeton)
  API->>API: Contrôle des droits (RBAC)
  API->>M: Demande de prédiction
  M-->>API: Score + facteurs explicatifs
  API->>DB: Enregistre résultat + trace d'accès
  API-->>W: Réponse
  W-->>U: Affiche le résultat expliqué
```

| Diagramme | Processus | Vulnérabilité identifiée | Priorité | Mesure |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
