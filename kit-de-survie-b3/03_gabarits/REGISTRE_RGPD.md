# Registre des traitements et procédures de tri (C4)
Le jury vérifie que le registre couvre **tous** les traitements de données personnelles de la base, et que les procédures de tri précisent les traitements et leur **fréquence**. Version tableur : onglet « Registre RGPD » de `gabarits_certif_B3.xlsx`.

## Registre (une fiche par traitement)

| Champ | Contenu |
|---|---|
| Nom du traitement | ex. Gestion des abonnés aux alertes |
| Finalité | Pourquoi ces données sont traitées |
| Base légale | Contrat, intérêt légitime, consentement, obligation légale… |
| Catégories de personnes | ex. abonnés au service d'alerte |
| Données traitées | ex. identifiant, nom, e-mail, langue, clé API (hachée) |
| Données sensibles ? | Oui / Non |
| Destinataires | Qui y accède (rôles) |
| Durée de conservation | ex. durée du contrat + 3 ans |
| Mesures de sécurité | Hachage des clés, contrôle d'accès, journalisation, chiffrement… |
| Transferts hors UE | Oui / Non (attention aux services externes, ex. un service d'IA générative hébergé hors UE) |

## Procédures de tri

| Procédure | Données visées | Règle | Traitement | Automatisé ? | Fréquence |
|---|---|---|---|---|---|
| Purge des journaux d'accès | Logs avec clé API et IP | Plus anciens que N mois | Suppression | Oui (tâche planifiée) | Hebdomadaire |
| Comptes inactifs | Clients sans activité | Inactifs depuis N mois | Anonymisation | Oui | Mensuelle |
| Données inutiles | Champs non utilisés par le service | Revue manuelle | Suppression de colonne | Non | À chaque version |
