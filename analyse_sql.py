import pandas as pd
from sqlalchemy import text

from connexion import get_engine

REQUETE_VIDES = text("""
    SELECT s.name, s.capacity, f.num_bikes_available
    FROM fait_releve f
    JOIN dim_station s ON s.station_id = f.station_id
    WHERE f.num_bikes_available::float / NULLIF(s.capacity, 0) < 0.1
    ORDER BY f.num_bikes_available, s.name
    LIMIT 5
""")

REQUETE_CAPACITES = text("""
    SELECT s.capacity,
           COUNT(*) AS nb,
           ROUND(AVG(f.num_bikes_available), 1) AS moyenne
    FROM fait_releve f
    JOIN dim_station s ON s.station_id = f.station_id
    GROUP BY s.capacity
    ORDER BY nb DESC
    LIMIT 10
""")

engine = get_engine()
print(pd.read_sql(REQUETE_VIDES, engine))
print(pd.read_sql(REQUETE_CAPACITES, engine))