# Fil rouge : Coup de Mistral

Prévoir dès la veille si le mistral va souffler à Marseille le lendemain, et avec quelle force, puis en faire une application d'alerte pour les usagers de la mer et des massifs. Un projet sur toute l'année, en cinq phases, une par épreuve du titre.

C'est une **proposition** : un projet d'alternance qui couvre les mêmes compétences reste possible, à valider avec votre accompagnateur. Mais c'est Coup de Mistral que l'équipe accompagne de bout en bout.

## Les cinq phases

| Phase | Ce que vous construisez | Épreuve préparée | Sujet |
|---|---|---|---|
| 1. La collecte | Historique et temps réel du vent depuis cinq types de sources, base PostgreSQL conforme au RGPD, API REST sécurisée | E1 (C1 à C5) | [`Phase_1_Collecte_sujet.docx`](Phase_1_Collecte_sujet.docx) |
| 2. Le service d'IA | Veille, benchmark et paramétrage d'un service d'IA générative qui rédige un bulletin « alerte mistral » clair, accessible et multilingue | E2 (C6 à C8) | À venir |
| 3. Le modèle en production | Mise en service d'un modèle de prévision du mistral : API, tests automatisés, monitorage, chaîne de livraison continue, intégration à l'API de la phase 1 | E3 (C9 à C13) | À venir |
| 4. L'application | Application d'alerte : besoin, architecture, développement, intégration et livraison continues | E4 (C14 à C19) | À venir |
| 5. L'exploitation | Monitorage de l'application en production et résolution d'incidents réels | E5 (C20, C21) | À venir |

## Pourquoi ce projet couvre bien le référentiel

| Épreuve | Ce que le mistral apporte naturellement |
|---|---|
| E1 | Cinq types de sources réelles : API d'observations de Météo-France, fichiers horaires historiques, bulletins climatologiques publiés sur le web, base de référence des stations, données au pas de 6 minutes interrogées en Spark SQL |
| E2 | Un vrai besoin de communication : transformer une prévision chiffrée en bulletin compréhensible par tous, en plusieurs langues, avec des services d'IA à comparer (API SaaS, modèle ouvert hébergé) |
| E3 | Un modèle dont la sortie sert à quelqu'un, une référence officielle à battre (prévisions AROME), et une dérive réelle : le mistral n'a pas le même visage l'hiver et l'été |
| E4 | Des utilisateurs identifiés et des abonnements aux alertes, donc des données personnelles à protéger |
| E5 | Des incidents qui arrivent seuls : API indisponible, jeton expiré, trous dans les données, format de bulletin qui change |

## Les données

- **Météo-France**, établissement public, publie gratuitement ses données climatologiques horaires et au pas de 6 minutes (par département, sur data.gouv.fr), ainsi que des API d'observation et de prévision (portail-api.meteofrance.fr, compte gratuit).
- **La station de référence est Marseille-Marignane**, à l'aéroport, et non le centre-ville : à expliquer dans chaque rapport.
- **La cible a une définition officielle** (rafales de nord-ouest supérieures à 32 nœuds), discutée dans la littérature scientifique : la définition retenue doit être justifiée.

## Points de vigilance pour l'équipe pédagogique

- **Scraping (C1)** : le référentiel parle de télécharger le HTML de pages web. Les bulletins de Météo-France sont des PDF publiés en ligne : défendable, mais ajouter une page HTML à scraper rendrait le critère irréprochable.
- **Données à 6 minutes** : vérifier que les stations de la vallée du Rhône y sont bien couvertes avant le lancement.
- **« Modèle fourni » (E3)** : le référentiel évalue la mise en service d'un modèle fourni dans une application existante. Proposition : la phase 3 part d'un modèle de référence fourni par l'équipe, et l'API de la phase 1 joue le rôle d'application existante. Le modèle des élèves devient une amélioration.
- **Service d'IA (E2)** : le cluster GPU de l'école n'est pas encore ouvert aux promos. Le benchmark compare donc des API SaaS et des modèles ouverts hébergés par un tiers.

## Autres projets du parcours utilisables comme support

| Épreuve | Projets support |
|---|---|
| E1 | Analyse des pals (C1 à C5 complet), Hello DBMS (SQL avancé), So Scraper 1 et 2 (scraping, NoSQL) |
| E2 | Lingua Franca (benchmark et paramétrage d'un service de traduction), What the ML, Eye of Emergency |
| E3 | Sparkle Movie, Customer Personality |
| E4 | Chasseur d'appart', Dazzle Dash, ML in the clouds |
| E5 | New Car, Customer Personality |

## Présenter un projet de groupe à une épreuve individuelle

- Le rapport et la soutenance sont **individuels** : chacun doit pouvoir défendre seul chaque critère.
- Ouvrez chaque rapport par « Ma contribution », appuyée sur l'historique Git.
- Gardez le même dépôt d'une phase à l'autre : c'est la matière de vos cinq rapports.
