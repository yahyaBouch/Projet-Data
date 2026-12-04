import json

# 1. Écrire un fichier JSON
eleves = [
    {"nom": "Yahya", "note": 15},
    {"nom": "Sara", "note": 12},
]

with open("eleves.json", "w") as f:
    json.dump(eleves, f, indent=2)

# 2. Lire un fichier qui n'existe pas, sans planter
def lire_json(chemin):
    try:
        with open(chemin, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print("Le fichier", chemin, "n'existe pas")
        return []

print(lire_json("eleves.json"))
print(lire_json("fichier_inexistant.json"))