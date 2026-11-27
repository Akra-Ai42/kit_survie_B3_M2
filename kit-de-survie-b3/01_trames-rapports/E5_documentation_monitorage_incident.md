# E5 : Documentation du monitorage et de la résolution d'incident

**Candidat** : · **Application** : · **Dépôt Git** :

---

## Partie A : Documentation technique du monitorage (C20)

### A1. Métriques et seuils
| Métrique | Pourquoi elle est à risque | Seuil d'alerte | Canal d'alerte |
|---|---|---|---|
| Taux d'erreur 5xx | | | |
| Temps de réponse p95 | | | |
| Volume de requêtes | | | |

### A2. Choix de l'outillage
Collecteurs, journalisation, agrégateurs, dashboard : choix **argumentés**.

### A3. Journalisation
Règles intégrées au code, format (ex. JSON structuré), **respect des données personnelles** (pas de données sensibles en clair, durée de conservation).

### A4. Alertes
Configuration et preuve de déclenchement.

### A5. Installation et configuration
Procédure pas à pas, au minimum en local.

---

## Partie B : Documentation de résolution d'incident (C21)

### B1. Symptôme et détection
Message d'erreur, log, alerte : comment l'incident a été repéré.

### B2. Reproduction
Étapes pour **reproduire le problème en environnement de développement**.

### B3. Diagnostic
Procédure de débogage, documentée **depuis l'outil de suivi** (ticket, issue). Causes identifiées.

### B4. Solution
Chaque étape de la résolution et de l'implémentation, ressources consultées.

### B5. Validation et versionnement
Test qui prouve la correction, lien vers la **merge request**.

### B6. Prévention
Ce qui évitera que l'incident se reproduise (test, alerte, règle de validation).
