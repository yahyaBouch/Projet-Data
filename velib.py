from api_avance import get_avec_retries

BASE = "https://velib-metropole-opendata.smovengo.cloud/opendata/Velib_Metropole"


def recuperer_stations(nom_flux):
    donnees = get_avec_retries(f"{BASE}/{nom_flux}.json")
    if not donnees:
        return []
    return donnees["data"]["stations"]


if __name__ == "__main__":
    for flux in ["station_information", "station_status"]:
        stations = recuperer_stations(flux)
        print(flux, ":", len(stations), "stations")
        if stations:
            print(stations[0])