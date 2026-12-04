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

def extraire_meteo_horaire(latitude=48.85, longitude=2.35):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "temperature_2m,precipitation",
        "forecast_days": 1,
    }
    donnees = get_avec_retries(URL, params=params)
    if not donnees:
        return None
    return donnees["hourly"]

if __name__ == "__main__":
    print(extraire_meteo())
