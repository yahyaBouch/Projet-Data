from sqlalchemy import text

from connexion import get_engine
from transformer import transformer

SQL_STATION = text("""
    INSERT INTO dim_station (station_id, name, lat, lon, capacity)
    VALUES (:station_id, :name, :lat, :lon, :capacity)
    ON CONFLICT (station_id) DO UPDATE SET
        name = EXCLUDED.name,
        lat = EXCLUDED.lat,
        lon = EXCLUDED.lon,
        capacity = EXCLUDED.capacity
""")


def charger_stations(df, engine):
    stations = df[["station_id", "name", "lat", "lon", "capacity"]]
    stations = stations.drop_duplicates(subset="station_id")
    with engine.begin() as conn:
        conn.execute(SQL_STATION, stations.to_dict("records"))
    return len(stations)


if __name__ == "__main__":
    df = transformer()
    engine = get_engine()
    nb = charger_stations(df, engine)
    print(nb, "stations chargées")