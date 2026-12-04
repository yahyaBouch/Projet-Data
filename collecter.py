import json
from datetime import datetime, timezone
from pathlib import Path

from velib import recuperer_stations
from meteo import extraire_meteo

DOSSIER_BRUT = Path("data/raw")


def sauvegarder_brut(nom_source, donnees):
    if not donnees:
        print(f"{nom_source} : rien à sauvegarder")
        return None
    DOSSIER_BRUT.mkdir(parents=True, exist_ok=True)
    horodatage = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    chemin = DOSSIER_BRUT / f"{nom_source}_{horodatage}.json"
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(donnees, f)
    print(f"{nom_source} : {chemin}")
    return chemin


if __name__ == "__main__":
    sauvegarder_brut("velib_information", recuperer_stations("station_information"))
    sauvegarder_brut("velib_status", recuperer_stations("station_status"))
    sauvegarder_brut("meteo", extraire_meteo())