# Cartographie du SI sur 4 niveaux (C4)
La grille exige un inventaire **complet sur les 4 niveaux**. Chaque élément d'un niveau doit être relié à au moins un élément du niveau inférieur.

| Niveau | Question | Ce qu'on y met |
|---|---|---|
| **Métier** | Que fait l'entreprise ? | Processus métier, acteurs, valeurs métier |
| **Fonctionnel** | Quelles fonctions le SI rend-il ? | Blocs fonctionnels, flux d'information entre eux |
| **Applicatif** | Avec quels logiciels ? | Applications, bases de données, interfaces, échanges |
| **Infrastructure** | Sur quoi ça tourne ? | Serveurs, réseau, hébergement, postes, zones de confiance |

## Inventaire

| Niveau | Élément | Description | Relié à (niveau inférieur) | Propriétaire | Point faible connu |
|---|---|---|---|---|---|
| Métier | | | | | |
| Fonctionnel | | | | | |
| Applicatif | | | | | |
| Infrastructure | | | Aucun (dernier niveau) | | |

## Schéma (exemple de structure, à remplacer)

```mermaid
flowchart TB
  subgraph M[Métier]
    M1[Processus A] --- M2[Processus B]
  end
  subgraph F[Fonctionnel]
    F1[Fonction 1] --> F2[Fonction 2]
  end
  subgraph A[Applicatif]
    A1[(Base X)] --- A2[Application Y]
  end
  subgraph I[Infrastructure]
    I1[Serveur / hébergeur] --- I2[Réseau]
  end
  M1 --> F1
  M2 --> F2
  F1 --> A2
  F2 --> A1
  A1 --> I1
  A2 --> I1
```

Le diagnostic critique (forces / faiblesses) s'appuie directement sur la colonne « Point faible connu ».
