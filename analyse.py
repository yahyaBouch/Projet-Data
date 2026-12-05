from transformer import transformer

df = transformer()

df["taux_remplissage"] = df["num_bikes_available"] / df["capacity"]

stats = df.groupby("capacity")["num_bikes_available"].agg(["count", "mean"])
print(stats.head(10))

presque_vides = df[df["taux_remplissage"] < 0.1]
print("Stations presque vides (< 10 %) :", len(presque_vides))
print(presque_vides[["name", "num_bikes_available", "capacity"]].head())