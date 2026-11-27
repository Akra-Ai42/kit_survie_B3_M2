# User stories avec critères d'accessibilité (C14)
Le référentiel exige que les objectifs d'accessibilité soient **dans les critères d'acceptation** et **appuyés sur un standard** (WCAG, RGAA).

## Modèle

**US-XX : Titre**
- **Contexte** :
- **En tant que** … **je veux** … **afin de** …
- **Scénarios d'utilisation** : nominal, erreur, cas limite
- **Critères d'acceptation**
  - [ ] Fonctionnel : …
  - [ ] Accessibilité : … (critère WCAG ou RGAA cité)

## Exemple

**US-04 · S'abonner aux alertes mistral**
- **Contexte** : les usagers de la mer veulent être prévenus la veille d'un épisode de mistral fort.
- **En tant que** plaisancier, **je veux** m'abonner aux alertes pour Marseille et choisir ma langue **afin d'**être prévenu par e-mail la veille d'un épisode de mistral.
- **Scénarios** : abonnement valide, confirmation envoyée ; e-mail invalide, message d'erreur explicite ; désabonnement en un clic depuis chaque alerte.
- **Critères d'acceptation**
  - [ ] L'abonné reçoit une confirmation, puis une alerte la veille de chaque épisode prévu.
  - [ ] Une erreur de saisie affiche un message compréhensible, sans perdre les champs déjà remplis.
  - [ ] Accessibilité : chaque champ du formulaire a une étiquette associée et le formulaire est utilisable au clavier (WCAG 2.1, critères 1.3.1 et 2.1.1).
  - [ ] Accessibilité : les messages d'erreur sont annoncés aux technologies d'assistance (WCAG 2.1, critère 4.1.3).
