import pandas as pd
from sqlalchemy import text

from connexion import get_engine
from transformer import charger_dernier_brut, transformer

SQL_STATION = text("""
    INSERT INTO dim_station (station_id, name, lat, lon, capacity)
    VALUES (:station_id, :name, :lat, :lon, :capacity)
    ON CONFLICT (station_id) DO UPDATE SET
        name = EXCLUDED.name,
        lat = EXCLUDED.lat,
        lon = EXCLUDED.lon,
        capacity = EXCLUDED.capacity
""")

SQL_METEO = text("""
    INSERT INTO dim_meteo (heure_utc, temperature_2m, precipitation, wind_speed_10m)
    VALUES (:heure_utc, :temperature_2m, :precipitation, :wind_speed_10m)
    ON CONFLICT (heure_utc) DO UPDATE SET
        temperature_2m = EXCLUDED.temperature_2m,
        precipitation = EXCLUDED.precipitation,
        wind_speed_10m = EXCLUDED.wind_speed_10m
""")

SQL_FAIT = text("""
    INSERT INTO fait_releve (station_id, horodatage_utc, heure_utc,
        num_bikes_available, num_docks_available,
        velos_mecaniques, velos_electriques)
    VALUES (:station_id, :horodatage_utc, :heure_utc,
        :num_bikes_available, :num_docks_available,
        :velos_mecaniques, :velos_electriques)
    ON CONFLICT (station_id, horodatage_utc) DO NOTHING
""")


def charger_stations(df, engine):
    stations = df[["station_id", "name", "lat", "lon", "capacity"]]
    stations = stations.drop_duplicates(subset="station_id")
    with engine.begin() as conn:
        conn.execute(SQL_STATION, stations.to_dict("records"))
    return len(stations)


def charger_meteo(meteo, engine):
    heure = pd.to_datetime(meteo["time"], utc=True).round("h")
    ligne = {
        "heure_utc": heure.to_pydatetime(),
        "temperature_2m": meteo["temperature_2m"],
        "precipitation": meteo["precipitation"],
        "wind_speed_10m": meteo["wind_speed_10m"],
    }
    with engine.begin() as conn:
        conn.execute(SQL_METEO, ligne)
    return heure


def charger_releves(df, heure, engine):
    releves = df[[
        "station_id", "horodatage_utc",
        "num_bikes_available", "num_docks_available",
        "velos_mecaniques", "velos_electriques",
    ]].copy()
    releves["heure_utc"] = heure
    with engine.begin() as conn:
        conn.execute(SQL_FAIT, releves.to_dict("records"))
    return len(releves)


if __name__ == "__main__":
    df = transformer()
    meteo = charger_dernier_brut("meteo")
    engine = get_engine()
    nb_stations = charger_stations(df, engine)
    heure_meteo = pd.to_datetime(meteo["time"], utc=True).round("h")
    ecart = abs(df["horodatage_utc"].max() - heure_meteo)
    if ecart <= pd.Timedelta(hours=2):
        heure = charger_meteo(meteo, engine)
    else:
        print("ATTENTION : météo trop ancienne (", ecart, "), relevés chargés sans météo")
        heure = None
    nb_releves = charger_releves(df, heure, engine)
    print(nb_stations, "stations,", nb_releves, "relevés traités, météo :", heure)