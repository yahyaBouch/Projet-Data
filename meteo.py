from api_avance import get_avec_retries

URL = "https://api.open-meteo.com/v1/forecast"


def extraire_meteo(latitude=48.85, longitude=2.35):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,precipitation,wind_speed_10m",
    }
    donnees = get_avec_retries(URL, params=params)
    if not donnees:
        return None
    return donnees["current"]


if __name__ == "__main__":
    print(extraire_meteo())