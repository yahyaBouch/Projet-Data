import pandas as pd
from velib import recuperer_stations
from meteo import extraire_meteo_horaire

statut = pd.DataFrame(recuperer_stations("station_status"))
statut["horodatage"] = pd.to_datetime(statut["last_reported"], unit="s", utc=True)
statut["heure"] = statut["horodatage"].dt.round("h")

meteo = pd.DataFrame(extraire_meteo_horaire())
meteo["heure"] = pd.to_datetime(meteo["time"], utc=True)

df = statut.merge(meteo, on="heure", how="left")
print(df[["station_id", "num_bikes_available", "horodatage", "heure", "temperature_2m", "precipitation"]].head())
print("Relevés sans météo :", df["temperature_2m"].isna().sum())