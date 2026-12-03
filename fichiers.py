import json

with open("data.json", "r") as f:
    donnees = json.load(f)

print(donnees)
print(type(donnees))
print(donnees[0]["name"])

for personne in donnees:
    if personne["age"] > 30:
        print(personne["name"], personne["age"]) 