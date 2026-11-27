# Rapport E3 : Mise en service et intégration d'un modèle d'IA

**Candidat** : · **Modèle fourni** : · **Application d'accueil** : · **Dépôt(s) Git** :

> **Ma contribution** : 
## 1. Contexte et spécifications
Le modèle fourni, l'application existante, les spécifications fonctionnelles et techniques.

## 2. C9 : API exposant le modèle
Architecture de l'API (points de terminaison, règles d'accès), choix des outils, validation et transformation des paramètres, exécution du modèle, réponse au client, **authentification**, Top 10 OWASP API, tests d'intégration de **tous** les points de terminaison (résultats interprétés), documentation OpenAPI.

## 3. C10 : Intégration dans l'application
Installation de l'application de départ, authentification et renouvellement (expiration des jetons), appels aux points de terminaison, adaptations d'interface, **tests d'accessibilité** des écrans modifiés, tests d'intégration.

## 4. C11 : Monitorage du modèle
| Métrique | Pourquoi | Seuil ou déclencheur | Outil de collecte | Restitution |
|---|---|---|---|---|

Chaîne testée **d'abord en bac à sable**, puis opérationnelle ; restitution en temps réel ; accessibilité de l'outil de restitution ; documentation.

## 5. C12 : Tests automatisés du modèle
| Cas de test | Partie visée (données, préparation, entraînement, évaluation, inférence) | Périmètre | Stratégie |
|---|---|---|---|

Outils (pytest…), fixtures et mocks, résultats d'exécution, **calcul de la couverture**, documentation.

## 6. C13 : Chaîne de livraison continue du modèle
Étapes, tâches et déclencheurs ; test des données ; entraînement, évaluation et validation ; rapports générés ; packaging ; livraison (pull request avec rapport d'évaluation). Fichiers de configuration versionnés, documentation.

## 7. Démonstration prévue
Scénario de la démonstration en soutenance, étape par étape.

## 8. Bilan

## Annexes
Concordance · OpenAPI · rapport de couverture · captures du monitorage et de la chaîne.
