# Questions types du jury

À enrichir avec les questions réellement posées en soutenance blanche et en certification.

## Transverses
- Qu'avez-vous fait vous-même dans ce projet de groupe ? Montrez-le dans l'historique Git.
- Où se trouve la documentation d'installation ? Peut-on la suivre sans vous ?
- Comment avez-vous rendu votre documentation accessible ?
- Où utilisez-vous des données personnelles, et comment sont-elles protégées ?

## E1 : Données
- Montrez les cinq types de sources de votre script d'extraction. Que se passe-t-il si l'une d'elles ne répond pas ?
- Quelle optimisation avez-vous appliquée à cette requête, et qu'a-t-elle changé ?
- Comment détectez-vous une entrée corrompue ? Combien en avez-vous supprimé ?
- Pourquoi ce SGBD ? Montrez le MCD. Quelle procédure de tri appliquez-vous, et à quelle fréquence ?
- Comment l'API empêche-t-elle un client de lire les données d'un autre ?

## E2 : Service d'IA
- Quelles sources suivez-vous, et comment savez-vous qu'elles sont fiables ?
- Quels services avez-vous écartés, et pourquoi ? Lesquels n'avez-vous pas étudiés ?
- Comment avez-vous évalué la démarche éco-responsable d'un service ?
- Où sont stockées les données envoyées au service ? Hors de l'UE ?
- Comment surveillez-vous le service une fois configuré ?

## E3 : Modèle et MLOps
- Comment l'API authentifie-t-elle un appel ? Quelle recommandation OWASP avez-vous appliquée ?
- Montrez un test qui couvre ce point de terminaison. Que vérifie-t-il exactement ?
- Que se passe-t-il quand le jeton expire ?
- Quelle métrique de monitorage suivez-vous, et que signifie-t-elle ? À partir de quand réentraîner ?
- Montrez la chaîne de livraison : qu'est-ce qui la déclenche, que se passe-t-il si un test des données échoue ?

## E4 : Application
- Montrez une user story et son critère d'accessibilité. Sur quel standard s'appuie-t-il ?
- Pourquoi cette architecture ? Qu'a conclu votre preuve de concept ?
- Comment s'est organisé le travail ? Montrez le backlog et un rituel.
- Comment la gestion des droits est-elle testée ?
- Qu'est-ce qui garantit que la livraison n'a lieu qu'après un packaging réussi ?

## E5 : Monitorage et incident
- Quelles métriques surveillez-vous, avec quels seuils, et pourquoi ces valeurs ?
- Montrez une alerte qui se déclenche.
- Comment avez-vous reproduit l'incident ? Quelles hypothèses avez-vous écartées ?
- Montrez la merge request du correctif et le test qui prouve la correction.
- Qu'avez-vous mis en place pour que l'incident ne se reproduise pas ?
