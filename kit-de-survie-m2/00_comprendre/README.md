# Comprendre l'examen

## Fichiers de ce dossier

| Fichier | Statut | Usage |
|---|---|---|
| `referentiel_3W_RNCP40573.pdf` | Officiel (3W Academy, 2024) | Activités, compétences, modalités et critères d'évaluation de chaque bloc |
| Grille d'évaluation du jury (modèle partenaires 3W Academy) | Officiel, non publié ici | Réservée aux écoles partenaires : disponible auprès de l'équipe pédagogique. Son contenu (unités E1 à E7B, règles de validation) est résumé plus bas |
| `deck_annee_M2.pptx` | École (campus de Lille, 2026-2027) | Présentation de l'année de M2 aux apprenants |

**La grille est le document le plus important** : c'est littéralement ce que le jury coche.

---

## La certification en bref

- **Titre** : Expert en informatique et systèmes d'information, RNCP40573, niveau 7 (bac+5).
- **Certificateur** : 3W Academy. Enregistrement France Compétences du 30/04/2025, pour 5 ans.
- **Structure** : 3 blocs communs + 1 bloc optionnel au choix. **Les 4 blocs doivent être validés** pour obtenir le titre. Un bloc validé reste acquis.
- **Épreuves** : uniquement des **mises en situation professionnelles reconstituées** (dossiers + oral). Pas d'examen sur table, pas d'épreuve pratique pour l'option Big Data et IA.

## Les 4 blocs de l'option Big Data et IA

| Bloc | Intitulé | Compétences |
|---|---|---|
| BC01 | Définir une stratégie de systèmes d'information | C1 à C9 |
| BC02 | Piloter des projets informatiques | C10 à C20 |
| BC03 | Concevoir et développer une application informatique | C21 à C27 |
| BC05 (= BC04B sur la grille) | Construire et implémenter des modèles de big data et d'IA | C28 à C32 |

> **Attention à la numérotation.** Les compétences C28 à C32 existent dans **chacune** des trois options (cyber, big data, DevOps) avec des contenus différents. Écrivez toujours « C29 du BC05 », jamais « C29 » seul.
> L'option s'appelle `RNCP40573BC05` chez France Compétences et `BC04B` sur la grille du jury : c'est le même bloc.

## Ce que vous rendez : 7 sous-livrables

| Bloc | Sous-livrable | Format | Unité de la grille |
|---|---|---|---|
| BC01 | Dossier stratégique (veille, synthèse, recommandations, cartographie, risques, diagnostic, exposé) | **Individuel** | E1 (C1 à C3) |
| BC01 | Dossier d'architecture SI | Écrit à 3 max. + oral individuel | E2 (C4 à C9) |
| BC02 | Dossier technique et opérationnel (CDC fonctionnel, CDC technique, note de cadrage) | Écrit à 3 max. + oral individuel | E3 (C10 à C14) |
| BC02 | Dossier de planification | Écrit à 3 max. + oral individuel | E4 (C15 à C20) |
| BC03 | Dossier de conception | Écrit à 3 max. + oral individuel | E5 (C21 à C24) |
| BC03 | Application livrée + dossier technique | Écrit à 3 max. + oral individuel | E6 (C25 à C27) |
| BC05 | Programme big data et IA + dossier REX | **Individuel** (écrit + oral) | E7B (C28 à C32) |

> **Subtilité E2.** La grille rattache C4 (cartographie du SI avec analyse de risques) à E2, l'unité du dossier d'architecture. Or la cartographie et le diagnostic sont rédigés dans le dossier stratégique. Ils comptent donc pour E2 : faites le lien explicitement dans votre concordance.

À l'école, ces 7 sous-livrables sont réunis dans **un dossier unique de 70 à 100 pages** par apprenant, une partie par bloc (⚠️ format à confirmer avec 3W, voir `POINTS_A_TRANCHER.md`).

## Les seuils de validation (grille officielle)

Chaque compétence est cochée **acquise** ou **non acquise**. Un bloc est validé si chacune de ses unités atteint son seuil.

| Unité | Compétences | Seuil minimal | Ce qu'on vise |
|---|---|---|---|
| E1 | C1 à C3 | 2 sur 3 | 3 sur 3 |
| E2 | C4 à C9 | 5 sur 6 | 6 sur 6 |
| E3 | C10 à C14 | 1 sur 5 ⚠️ probable coquille, à confirmer | 5 sur 5 |
| E4 | C15 à C20 | 4 sur 6 | 6 sur 6 |
| E5 | C21 à C24 | 3 sur 4 | 4 sur 4 |
| E6 | C25 à C27 | 2 sur 3 | 3 sur 3 |
| E7B | C28 à C32 | 3 sur 5 | 5 sur 5 |

Les marges sont **faibles** sur E2 (une seule compétence ratée autorisée) et E5. Un seuil n'est pas un objectif : un critère non prouvé dans une unité peut suffire à faire tomber un bloc entier.

## Les exigences qui reviennent partout

| Exigence | Où le jury la cherche |
|---|---|
| **RGPD** | Veille (BC01), CDC technique (BC02), mécanismes de sécurité (BC03), ETL et solution big data (BC05) |
| **Accessibilité (PSH)** | Évaluation des sources (BC01), CDC technique (BC02), matrice d'engagement (BC02), solution big data (BC05) |
| **Éco-conception** | Veille et recommandations (BC01), architecture (BC01), environnement (BC03), cycle ETL (BC05) |
| **Usage d'outils d'IA** | Solution du CDC technique (BC02, réf. p. 4), tableau de bord en ligne (BC02, réf. p. 6), rapport final en ligne (BC03, réf. p. 8), tout le BC05 |

Les outils cités par le référentiel (DataRobot, Airflow, Tableau, MLflow, CodeCarbon, Azure ML…) sont des **suggestions**, pas des obligations.

## Les critères qu'on oublie le plus

Ces critères sont très précis et faciles à rater :

- Cartographie sur **les 4 niveaux** (métier, fonctionnel, applicatif, infrastructure).
- Analyse de risques avec une **méthode nommée** (EBIOS RM, ISO 27005).
- Axes d'évolution **budgétés**.
- Budget sur **3 niveaux** (global, conception, déploiement).
- WBS séparant fonctionnel et non fonctionnel, **avec le coût des tâches**.
- PERT **avec chemin critique**.
- Plan de maintenance **daté**.
- Tableau de bord **réalisé avec un outil d'IA et consultable en ligne**.
- Matrice d'engagement qui **tient compte du handicap**.
- **Trois** diagrammes UML de processus métier.
- Software patterns **et** design patterns.
- Rapport final **assisté par IA et accessible en ligne**.
- Retours clients **intégrés** à l'évaluation des modèles.

## Le jury et le règlement

> Éléments repris du règlement d'examen. ⚠️ Le format de l'oral est à l'étude (piste : environ 1 h 30) et sera tranché ultérieurement.

- **Jury d'évaluation** : au moins deux membres, majoritairement des professionnels (5 ans d'expérience au moins) qui ne sont pas vos formateurs. Ils remplissent et signent la grille.
- **Jury de certification 3W Academy** : délibère à partir des dossiers et des grilles, sans vous revoir.
- **Convocation** par courriel 15 jours avant l'épreuve.
- **Seconde session** : rattrapage en fin de parcours ; deux passages maximum par bloc.
- **Handicap** : aménagements (temps majoré, aide, salle adaptée) à demander au référent handicap avant la session. Le référentiel prévoit aussi des exemptions de critères sur avis motivé.
- **Fraude ou plagiat** : épreuve annulée, pas de certification sur la session.

## FAQ

**Je suis en alternance avec un sujet d'entreprise. Ce kit s'applique ?**
Oui. Utilisez la trame générique (`01_trame-generique`) plutôt qu'un dossier fil rouge. Vérifiez la confidentialité avec votre entreprise : aucune donnée réelle sensible dans le dossier.

**Je travaille en groupe : qui défend quoi à l'oral ?**
L'oral est toujours individuel. Vous devez pouvoir défendre **tout** le travail commun, pas seulement vos parties.

**Le BC05 est individuel : puis-je réutiliser les données du groupe ?**
Oui, le même SI et la même plateforme. Mais chaque membre traite un **cas d'usage différent**, avec son propre programme, son propre dépôt et son propre dossier REX.

**Faut-il obligatoirement utiliser les outils cités par le référentiel ?**
Non. Ce qui compte, c'est de justifier vos choix et de couvrir le critère.
