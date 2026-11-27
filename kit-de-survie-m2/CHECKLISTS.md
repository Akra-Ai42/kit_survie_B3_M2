# Checklists

## Calendrier indicatif

> ⚠️ Dates proposées, issues du calendrier de la promotion 2026-2027. Lieu et dates de session à confirmer (voir [`POINTS_A_TRANCHER.md`](POINTS_A_TRANCHER.md)).

| Période | Étape |
|---|---|
| Novembre | Choix du sujet (entreprise ou fil rouge) et des groupes ; un cas d'usage BC05 distinct par apprenant ; calendrier des épreuves transmis à 3W Academy (au plus tard 2 mois après le début de la formation) |
| Mi-janvier | Revue BC01 : dossier stratégique et dossier d'architecture |
| Fin février | Revue BC02 : cahiers des charges, note de cadrage, planification |
| Mi-mars | Revue BC05 n° 1 : problématique big data, stratégie, ETL, base de données |
| Fin avril | Revue BC03 : conception, application, revue de code |
| Mi-mai | Revue BC05 n° 2 : modèles, programme d'IA, visualisations, REX |
| Fin mai | Oral blanc puis dépôt du dossier, du code de l'application et du programme BC05 |
| Juin | Session d'évaluation (⚠️ format de l'oral à l'étude) |
| ≥ 15 jours avant le jury | Transmission des dossiers et des grilles à 3W Academy |

Les revues intermédiaires ne sont pas notées : elles servent à corriger le tir.

---

## Avant chaque revue intermédiaire

- [ ] Toutes les sections de la trame du bloc sont présentes, même à l'état de brouillon.
- [ ] Chaque compétence du bloc a au moins une preuve identifiée (section + page).
- [ ] Le tableau de concordance (`03_gabarits/gabarits_pilotage.xlsx`, onglet Concordance) est à jour pour ce bloc.
- [ ] RGPD, accessibilité, éco-conception et usage d'IA sont traités là où ils s'appliquent.
- [ ] Les hypothèses sont signalées « Hypothèse : … » et justifiées.
- [ ] Les questions à poser au formateur sont listées.

## Revue BC01

- [ ] Veille : sources listées, datées, notées (fiabilité, ISO, RGPD, accessibilité), outils et fréquence de collecte décrits.
- [ ] IA Act, Cloud Act, RGPD identifiés, plus la réglementation sectorielle.
- [ ] Synthèse triée et priorisée par une méthode nommée ; atelier de partage documenté.
- [ ] Au moins 3 recommandations innovantes et conformes.
- [ ] Cartographie sur les **4 niveaux** : métier, fonctionnel, applicatif, infrastructure.
- [ ] Analyse de risques par une méthode nommée (EBIOS RM ou ISO 27005).
- [ ] Diagnostic forces / faiblesses.
- [ ] Axes d'évolution **budgétés**, plan d'action (objectifs, étapes, ressources).
- [ ] Au moins 3 architectures comparées, schémas d'interactions, avantages / inconvénients **priorisés**.

## Revue BC02

- [ ] Étude d'opportunité avec méthode nommée (SWOT, PESTEL, chaîne de valeur).
- [ ] Matrice priorité × faisabilité, chaque priorité justifiée ; KPI du projet définis.
- [ ] CDC technique : RGPD, exigences RGAA, module d'IA dont le rôle est justifié.
- [ ] UML des processus métier, schémas de base de données, méthode pour les données massives.
- [ ] Plan de maintenance **daté** avec tests de conformité avant audit.
- [ ] Note de cadrage complète (contexte, objectifs, méthode justifiée, budget, ressources, contraintes, risques et contournements, délais, exigences).
- [ ] Budget sur **3 niveaux** : global, conception, déploiement.
- [ ] WBS fonctionnel / non fonctionnel **chiffré**.
- [ ] PERT avec **chemin critique**, charges et durées.
- [ ] Matrice de risques en couleurs, échelle probabilité × impact, hiérarchisée.
- [ ] RACI annotée et équilibrée ; matrice d'engagement incluant le **handicap**.
- [ ] Tableau de bord **sécurisé, réalisé avec un outil d'IA, consultable en ligne** (lien en annexe).
- [ ] Techniques de motivation et procédure de passation.

## Revue BC03

- [ ] Diagramme d'architecture : matériel, réseau, stockage, sobriété, sécurité.
- [ ] Wireframes et flux de données de **chaque** module.
- [ ] KPI de performance, sécurité, conformité.
- [ ] **Trois** diagrammes UML de processus métier.
- [ ] Environnement comparé sur critères techniques, sécurité et écologiques.
- [ ] Software patterns **et** design patterns justifiés.
- [ ] Stratégies de déploiement et de maintien.
- [ ] Code commenté, conforme OWASP ; authentification, RBAC, journalisation, chiffrement.
- [ ] Scénarios de tests, résultats interprétés, corrections tracées.
- [ ] Pipeline CI visible, monitoring avec KPI et alertes.
- [ ] Rapport final **assisté par IA, accessible en ligne**.

## Revues BC05

- [ ] Volume, vélocité, variété **chiffrés**.
- [ ] Chaîne de traitement et outils comparés selon les volumes.
- [ ] ETL reproductible, contrôle qualité, RGPD appliqué, usage d'IA générative documenté.
- [ ] Base analytique (étoile ou partitionnement, index), performances mesurées.
- [ ] Modèle de référence (baseline) + modèles comparés, métriques adaptées au métier.
- [ ] Ajustements documentés itération par itération (journal d'expériences).
- [ ] Retours clients intégrés de façon argumentée à l'évaluation.
- [ ] Empreinte des traitements mesurée (ex. CodeCarbon).
- [ ] Programme d'IA schématisé (entrées, traitements, sorties) et intégré à l'application.
- [ ] Visualisations justifiées pour les équipes métier, accessibles.
- [ ] Dépôt Git individuel : README, dictionnaire de données, jeu de données ou script de génération, environnement reproductible.

---

## Avant le dépôt final

- [ ] Un seul PDF, 70 à 100 pages hors page de garde, sommaire et annexes ; police ≥ 11 pt ; pages numérotées.
- [ ] Nom du fichier : `NOM_Prenom_Dossier_RNCP40573.pdf`.
- [ ] Page de garde : nom, membres du groupe, sujet, cas d'usage BC05, date.
- [ ] En tête de chaque partie : bloc, sous-livrables, compétences visées.
- [ ] Tableau de concordance compétences / sections en annexe, **toutes les cases remplies**.
- [ ] Sous-livrables collectifs signalés comme tels + attestation de contribution signée.
- [ ] Sources citées et datées ; usages d'IA déclarés.
- [ ] Aucune donnée réelle sensible, aucun mot de passe, aucune IP publique.
- [ ] Dépôts Git (application et programme BC05) accessibles au jury, README à jour.
- [ ] Après le dépôt, dossier et dépôts sont **figés**. Seul le support d'oral évolue.

## La veille de l'oral

> ⚠️ Format de l'oral à l'étude (piste : environ 1 h 30). Adapter cette liste au format communiqué.

- [ ] Support testé sur le matériel de la salle, copie sur clé USB.
- [ ] Démonstrations prêtes : application et programme démarrés, comptes de test, dépôts accessibles.
- [ ] Plan B : vidéo des démonstrations.
- [ ] Concordance relue : chaque compétence peut être montrée dans le dossier.
- [ ] Pièce d'identité, arrivée 15 minutes avant.
