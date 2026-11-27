"""Générateur générique de séries temporelles de fréquentation (données synthétiques).

Produit des comptages horaires par entité (ligne de bus, service hospitalier, magasin...)
avec saisonnalité journalière, hebdomadaire et annuelle, effet météo, vacances scolaires,
anomalies et imperfections de qualité volontaires. Sortie : <sortie>/donnees/ (Parquet partitionné par mois)
+ <sortie>/DICTIONNAIRE.md.

Exemple :
    python generer_series_frequentation.py --entites 24 --jours 365 --seed 42 --sortie ./out
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd


def generer(entites: int, jours: int, debut: str, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    heures = pd.date_range(debut, periods=jours * 24, freq="h")
    t = np.arange(len(heures))

    # Profil journalier à deux pics (matin, fin d'après-midi)
    h = heures.hour.to_numpy()
    profil_jour = 0.2 + np.exp(-((h - 8) ** 2) / 4) + 0.8 * np.exp(-((h - 17.5) ** 2) / 5)
    # Hebdomadaire : week-end plus calme
    profil_semaine = np.where(heures.dayofweek.to_numpy() >= 5, 0.55, 1.0)
    # Annuel : creux en été
    profil_annee = 1 - 0.25 * np.exp(-((heures.dayofyear.to_numpy() - 215) ** 2) / 600)
    # Vacances scolaires simplifiées (à remplacer par un vrai calendrier)
    mois = heures.month.to_numpy()
    vacances = np.isin(mois, [7, 8]) | ((mois == 12) & (heures.day.to_numpy() > 20))
    profil_vacances = np.where(vacances, 0.8, 1.0)
    # Météo : pluie aléatoire par jour, qui réduit ou augmente selon l'entité
    pluie_jour = rng.random(jours) < 0.3
    pluie = np.repeat(pluie_jour, 24)

    lignes = []
    for e in range(entites):
        base = rng.uniform(40, 400)
        sensibilite_pluie = rng.uniform(-0.2, 0.15)
        tendance = 1 + rng.uniform(-0.1, 0.1) * t / len(t)
        lam = base * profil_jour * profil_semaine * profil_annee * profil_vacances * tendance
        lam = lam * (1 + sensibilite_pluie * pluie)
        valeurs = rng.poisson(np.clip(lam, 0, None)).astype(float)

        # Anomalies : quelques pics ou chutes brutales
        idx_anom = rng.choice(len(t), size=max(1, len(t) // 2000), replace=False)
        valeurs[idx_anom] *= rng.choice([0.1, 2.5], size=len(idx_anom))
        anomalie = np.zeros(len(t), dtype=bool)
        anomalie[idx_anom] = True

        lignes.append(pd.DataFrame({
            "horodatage": heures,
            "entite_id": f"E{e:03d}",
            "comptage": valeurs,
            "pluie": pluie,
            "vacances": vacances,
            "anomalie_injectee": anomalie,
        }))

    df = pd.concat(lignes, ignore_index=True)

    # Imperfections de qualité volontaires (à détecter en ETL)
    n = len(df)
    df.loc[rng.choice(n, size=n // 200, replace=False), "comptage"] = np.nan  # manquants
    doublons = df.sample(n=n // 500, random_state=seed)
    df = pd.concat([df, doublons], ignore_index=True)  # doublons
    decal = rng.choice(len(df), size=len(df) // 1000, replace=False)
    df.loc[decal, "horodatage"] += pd.to_timedelta(rng.integers(1, 59, size=len(decal)), unit="m")  # horodatages décalés
    return df.sample(frac=1, random_state=seed).reset_index(drop=True)


DICTIONNAIRE = """# Dictionnaire de données : frequentation

| Colonne | Type | Description |
|---|---|---|
| horodatage | datetime | Début de l'heure de comptage (quelques valeurs volontairement décalées) |
| entite_id | string | Identifiant pseudonyme de l'entité (ligne, service, magasin) |
| comptage | float | Nombre de passages sur l'heure (valeurs manquantes volontaires) |
| pluie | bool | Jour de pluie (météo synthétique) |
| vacances | bool | Période de vacances scolaires (calendrier simplifié) |
| anomalie_injectee | bool | Vérité terrain des anomalies injectées (à retirer pour les cas de détection) |
| mois | string | Clé de partition AAAA-MM |

Imperfections injectées : ~0,5 % de valeurs manquantes, ~0,2 % de doublons, ~0,1 % d'horodatages décalés.
"""


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--entites", type=int, default=24)
    p.add_argument("--jours", type=int, default=365)
    p.add_argument("--debut", default="2024-01-01")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--sortie", default="./frequentation")
    a = p.parse_args()

    df = generer(a.entites, a.jours, a.debut, a.seed)
    df["mois"] = df["horodatage"].dt.strftime("%Y-%m")
    sortie = Path(a.sortie)
    sortie.mkdir(parents=True, exist_ok=True)
    df.to_parquet(sortie / "donnees", partition_cols=["mois"], index=False)
    (sortie / "DICTIONNAIRE.md").write_text(DICTIONNAIRE, encoding="utf-8")
    print(f"{len(df):,} lignes écrites dans {sortie}".replace(",", " "))


if __name__ == "__main__":
    main()
