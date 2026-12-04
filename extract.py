import json
from api_avance import get_avec_retries


def extraire(prenoms):
    resultats = []
    for prenom in prenoms:
        donnees = get_avec_retries("https://api.agify.io", params={"name": prenom})
        if donnees:
            resultats.append(donnees)
    return resultats


def sauvegarder(donnees, chemin):
    with open(chemin, "w") as f:
        json.dump(donnees, f, indent=2)


if __name__ == "__main__":
    prenoms = ["marie"]
    donnees = extraire(prenoms)
    if not donnees:
        print("Aucune donnée récupérée : on ne sauvegarde rien")
    else:
        sauvegarder(donnees, "data.json")
        print(len(donnees), "prénoms sauvegardés")