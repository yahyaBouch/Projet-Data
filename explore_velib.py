import pandas as pd
from velib import recuperer_stations

info = pd.DataFrame(recuperer_stations("station_information"))
statut = pd.DataFrame(recuperer_stations("station_status"))

df = info.merge(statut, on="station_id")
print(df.shape)

df["horodatage"] = pd.to_datetime(df["last_reported"], unit="s", utc=True)
print(df[["name", "capacity", "num_bikes_available", "horodatage"]].head())

print("Vélos disponibles :", df["num_bikes_available"].sum())

hors_service = df[(df["is_installed"] == 0) | (df["is_renting"] == 0)]
print("Stations hors service :", len(hors_service))

incoherents = df[df["num_bikes_available"] > df["capacity"]]
print("Relevés incohérents :", len(incoherents))

top5 = df.sort_values("num_bikes_available", ascending=False).head(5)
print(top5[["name", "num_bikes_available"]])

stations_zero_velo = df[df["num_bikes_available"] == 0]
print("Stations avec 0 vélo :", len(stations_zero_velo))