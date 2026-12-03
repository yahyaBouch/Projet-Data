import pandas as pd

personnes = [
    {"name": "marie", "age": 35, "ville": "Paris"},
    {"name": "lucas", "age": 41, "ville": "Lyon"},
    {"name": "emma", "age": 28, "ville": "Paris"},
    {"name": "yahya", "age": 37, "ville": "Lyon"},
]

df = pd.DataFrame(personnes)

print(df)
print(df.shape)
print(df.dtypes)

print(df["age"])
print(df["age"].max())
print(df["age"].mean())
print(df["age"].sum() / len(df))

print(df.sort_values("age", ascending=False))

print(df[df["age"] > 30])

print(df["ville"])
print(df[df["ville"] == "Paris"])

df2 = pd.read_json("data.json")
print(df2)