# Préparer les soutenances

> [!WARNING]
> **Durées et ordre de passage : à confirmer.** Le référentiel définit 5 soutenances individuelles mais pas leur durée. Préparez chaque soutenance comme un **module autonome** : vous pourrez l'ajuster dès que le format sera communiqué.

## Ce que le jury voit avant vous

Le jury a lu votre livrable. Il est composé de professionnels extérieurs qui **n'ont pas participé à votre formation** : ils ne connaissent ni Coup de Mistral, ni vos formateurs, ni votre groupe. La soutenance sert à **démontrer** et à **défendre**, pas à relire le rapport.

## Épreuve par épreuve

| Épreuve | Ce qu'il faut montrer | Démonstration | Pièges fréquents |
|---|---|---|---|
| **E1** (C1 à C5) | Le flux de données de bout en bout : sources → extraction → agrégation → base → API | Recommandée : exécution du script, appel de l'API avec et sans clé | Oublier une des 5 sources de C1 ; ne pas savoir expliquer une optimisation de requête ; registre RGPD absent |
| **E2** (C6 à C8) | Votre veille, votre benchmark, le service configuré | Recommandée : le service qui répond, son monitorage | Benchmark sans services écartés ; pas de critère éco-responsable ; synthèse de veille non accessible |
| **E3** (C9 à C13) | Le modèle exposé, intégré, testé, surveillé et livré en continu | **Exigée** | Tests qui ne couvrent pas tous les points de terminaison ; monitorage jamais testé en bac à sable ; chaîne de livraison absente |
| **E4** (C14 à C19) | Du besoin à l'application livrée : user stories, architecture, pilotage, code, CI, CD | **Exigée** | Accessibilité absente des critères d'acceptation ; pas de preuve de concept ; livraison continue laissée en « bonus » |
| **E5** (C20 à C21) | Le monitorage de l'application et la résolution d'un incident | Recommandée : une alerte qui se déclenche, l'issue et la merge request | Seuils non documentés ; incident non reproduit en dev ; correctif non versionné |

## Construire un module de soutenance

1. **Contexte en une minute** : le besoin, l'utilisateur, ce que fait le système.
2. **Une slide « attendus »** : les compétences de l'épreuve et où se trouvent les preuves.
3. **Les preuves**, compétence par compétence, dans l'ordre du référentiel.
4. **La démonstration** (E3 et E4 obligatoirement), préparée comme un scénario, avec une vidéo de secours.
5. **Une slide « limites et suites »**.

## Démonstrations

- Tout est lancé **avant** d'entrer en salle ; comptes et clés de test prêts.
- Un scénario écrit, étape par étape, qui passe par les critères.
- Une **vidéo de secours** si le réseau ou un service externe tombe.
- Pour un service externe (service d'IA, API publique), prévoir une réponse enregistrée (mock) en cas d'indisponibilité, et savoir l'expliquer.

## Fichiers

| Fichier | Usage |
|---|---|
| [`QUESTIONS_JURY.md`](QUESTIONS_JURY.md) | Questions d'entraînement par épreuve |
| `../04_exemples/grille_soutenance_blanche_vierge.xlsx` | Grille pour les soutenances blanches |
