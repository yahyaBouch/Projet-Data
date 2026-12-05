import json
from pathlib import Path

import pandas as pd

DOSSIER_BRUT = Path("data/raw")


def charger_dernier_brut(nom_source):
    fichiers = sorted(DOSSIER_BRUT.glob(f"{nom_source}_*.json"))
    if not fichiers:
        raise FileNotFoundError(f"Aucun fichier brut pour {nom_source}")
    dernier = fichiers[-1]
    print("Lecture de", dernier.name)
    with open(dernier, encoding="utf-8") as f:
        return json.load(f)


def compter(types, cle):
    return sum(t.get(cle, 0) for t in types)


def transformer():
    info = pd.DataFrame(charger_dernier_brut("velib_information"))
    statut = pd.DataFrame(charger_dernier_brut("velib_status"))
    meteo = charger_dernier_brut("meteo")

    info = info[["station_id", "name", "lat", "lon", "capacity"]]
    statut = statut[["station_id", "num_bikes_available", "num_bikes_available_types",
                     "num_docks_available", "is_installed", "is_renting", "last_reported"]]

    df = info.merge(statut, on="station_id")
    df["horodatage_utc"] = pd.to_datetime(df["last_reported"], unit="s", utc=True)

    avant = len(df)
    en_service = (df["is_installed"] == 1) & (df["is_renting"] == 1)
    df = df[en_service].copy()
    print("Stations hors service écartées :", avant - len(df))

    avant = len(df)
    coherent = (df["num_bikes_available"] >= 0) & (df["num_bikes_available"] <= df["capacity"])
    df = df[coherent].copy()
    print("Relevés incohérents écartés :", avant - len(df))

    df["velos_mecaniques"] = df["num_bikes_available_types"].apply(compter, cle="mechanical")
    df["velos_electriques"] = df["num_bikes_available_types"].apply(compter, cle="ebike")

    df["temperature_2m"] = meteo["temperature_2m"]
    df["precipitation"] = meteo["precipitation"]
    df["wind_speed_10m"] = meteo["wind_speed_10m"]

    return df.drop(columns=["num_bikes_available_types", "last_reported"])


if __name__ == "__main__":
    resultat = transformer()
    print(resultat.shape)
    print(resultat.columns.tolist())
    print(resultat.head())