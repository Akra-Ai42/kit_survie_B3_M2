# Comprendre l'examen

## Documents officiels

- Fiche France Compétences : <https://www.francecompetences.fr/recherche/rncp/37827/>
- Référentiel d'activités, de compétences et d'évaluation (PDF, 25 p.) : <https://www.francecompetences.fr/wp-json/api/v1/activity/export/24367/472339>
- Version checklist de tous les critères : [`CRITERES_PAR_COMPETENCE.md`](CRITERES_PAR_COMPETENCE.md)

**Le référentiel d'évaluation est le document le plus important** : chaque critère est une case que le jury coche.

---

## La certification en bref

- **Titre** : Développeur en intelligence artificielle, RNCP37827, niveau 6 (bac+3).
- **Certificateur** : Simplon.co. La Plateforme_ est organisme de formation habilité.
- **Enregistrement** : 19/07/2023, valable jusqu'au 19/07/2028.
- **Structure** : 3 blocs de compétences, **tous obligatoires**. Chaque bloc se valide indépendamment et reste acquis.
- **Modalités** : uniquement des **mises en situation** et des **cas pratiques**, avec livrables rendus avant une **soutenance orale individuelle**.

## Les 3 blocs et les 21 compétences

| Bloc | Intitulé | Compétences |
|---|---|---|
| BC01 | Réaliser la collecte, le stockage et la mise à disposition des données d'un projet en IA | C1 à C5 |
| BC02 | Intégrer des modèles et des services d'IA | C6 à C13 |
| BC03 | Réaliser une application intégrant un service d'IA | C14 à C21 |

| Code | Compétence (formulation courte) |
|---|---|
| C1 | Automatiser l'extraction de données (API REST, scraping, fichier, base de données, système big data) |
| C2 | Développer des requêtes SQL d'extraction (SGBD et système big data) |
| C3 | Développer des règles d'agrégation : suppression des entrées corrompues, homogénéisation des formats |
| C4 | Créer une base de données dans le respect du RGPD (Merise, import, registre, procédures de tri) |
| C5 | Développer une API REST mettant à disposition le jeu de données |
| C6 | Organiser et réaliser une veille technique et réglementaire |
| C7 | Identifier des services d'IA préexistants par un benchmark |
| C8 | Paramétrer un service d'IA |
| C9 | Développer une API REST exposant un modèle d'IA |
| C10 | Intégrer l'API d'un modèle ou d'un service d'IA dans une application |
| C11 | Monitorer un modèle d'IA |
| C12 | Programmer les tests automatisés d'un modèle d'IA |
| C13 | Créer une chaîne de livraison continue d'un modèle d'IA (MLOps) |
| C14 | Analyser le besoin d'application (spécifications fonctionnelles, modélisation, accessibilité) |
| C15 | Concevoir le cadre technique (architecture, flux de données, preuve de concept) |
| C16 | Coordonner la réalisation technique en agile et en contexte MLOps |
| C17 | Développer les composants techniques et les interfaces |
| C18 | Automatiser les tests via une intégration continue |
| C19 | Créer un processus de livraison continue de l'application |
| C20 | Surveiller une application d'IA (monitorage, journalisation, alertes) |
| C21 | Résoudre les incidents techniques et documenter les solutions |

## Les 5 épreuves

| Épreuve | Type | Compétences | Ce qu'on vous demande | Livrable | Soutenance |
|---|---|---|---|---|---|
| **E1** | Mise en situation | C1 à C5 | À partir du cadrage d'un service numérique, automatiser, pérenniser et mettre à disposition les flux de données | Rapport professionnel individuel | Orale individuelle |
| **E2** | Cas pratique | C6 à C8 | À partir d'un besoin en fonctionnalités d'IA : veille, benchmark, installation et configuration du service préconisé | Rapport professionnel individuel | Orale individuelle |
| **E3** | Mise en situation | C9 à C13 | À partir d'un **modèle fourni** : le mettre en service (API, tests, monitorage, packaging) et l'intégrer dans une application existante | Rapport professionnel individuel | Orale individuelle **avec démonstration** |
| **E4** | Mise en situation | C14 à C19 | Analyser un besoin, concevoir, développer, tester et livrer une application intégrant un service d'IA | Rapport professionnel individuel | Orale individuelle **avec démonstration** |
| **E5** | Cas pratique | C20, C21 | À partir d'une **application existante avec au moins une erreur** : mettre en place le monitorage et résoudre l'incident | Documentation du monitorage + documentation de résolution | Orale individuelle |

> ⚠️ Les durées de soutenance ne figurent pas dans le référentiel : elles seront communiquées par l'équipe pédagogique.

## Le jury

- Au moins **2 professionnels**, avec au moins 2 ans d'expérience en développement ou en data/IA.
- Au moins **50 % de jurés extérieurs** à Simplon et à La Plateforme_.
- Aucun lien professionnel ou personnel avec le candidat ; **aucun membre n'a participé à votre formation**. Vos formateurs ne seront donc pas dans le jury : le rapport doit se comprendre sans eux.

## Ce qui revient dans presque tous les critères

| Exigence | Compétences concernées | Ce que ça veut dire concrètement |
|---|---|---|
| **Versionnement Git** | C1, C3, C4, C9 à C13, C17 à C19, C21 | Lien vers un dépôt distant, historique lisible, correctifs en merge request |
| **Documentation** | Presque toutes | Installation, dépendances, commandes, architecture, points de terminaison |
| **Accessibilité** | C6, C8 à C14, C17 à C20 | Interfaces (WCAG / RGAA) **et** documentation communiquée dans un format accessible (recommandations Valentin Haüy, AcceDe ou Microsoft) |
| **Sécurité OWASP** | C5, C9, C17 | Top 10 OWASP API appliqué et explicité |
| **RGPD** | C4, C20 | Registre des traitements, procédures de tri, journalisation respectueuse des données personnelles |
| **Éco-responsabilité** | C7, C15, C17 | Démarche éco-responsable des services, bonnes pratiques d'éco-conception |
| **Tests qui passent et résultats interprétés** | C9, C10, C12, C17, C18 | Pas seulement « les tests existent » : ils s'exécutent et vous savez lire leurs résultats |

## Les critères qu'on oublie le plus

- **C1** : l'extraction doit mixer **5 types de sources** : API REST, fichier, scraping, base de données **et système big data**.
- **C2** : la documentation doit **expliciter les optimisations** appliquées aux requêtes.
- **C4** : modélisation au **formalisme Merise**, **registre des traitements** et **procédures de tri** des données personnelles avec leur fréquence.
- **C6** : veille planifiée **au moins une heure par semaine**, sources qualifiées sur leur fiabilité.
- **C7** : le benchmark liste aussi les **services non étudiés**, explique pourquoi on en écarte et évalue leur **démarche éco-responsable**.
- **C8** : le **monitorage du service** paramétré doit être opérationnel.
- **C11** : la chaîne de monitorage est **d'abord testée dans un bac à sable**.
- **C14** : objectifs d'accessibilité **dans les critères d'acceptation** des user stories, en citant un standard (WCAG, RGAA).
- **C15** : une **preuve de concept accessible en pré-production** et une **conclusion qui aide à décider** de la suite.
- **C19** : l'étape de livraison (pull request) ne s'exécute **qu'après validation du packaging**.
- **C20** : **seuils d'alerte** documentés pour chaque métrique à risque, et alertes **en état de marche**.
- **C21** : problème **reproduit en environnement de développement**, procédure de débogage documentée **depuis l'outil de suivi**.
