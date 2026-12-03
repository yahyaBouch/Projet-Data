import json
import requests


def extraire(prenoms):
    resultats = []
    for prenom in prenoms:
        try:
            response = requests.get(
                f"https://api.agify.io?name={prenom}", timeout=10
            )
            response.raise_for_status()
            resultats.append(response.json())
        except requests.exceptions.RequestException as e:
            print(f"Erreur pour {prenom} :", e)
    return resultats


def sauvegarder(donnees, chemin):
    with open(chemin, "w") as f:
        json.dump(donnees, f, indent=2)


if __name__ == "__main__":
    prenoms = ["marie", "lucas", "emma", "yahya"]
    donnees = extraire(prenoms)
    sauvegarder(donnees, "data.json")
    print(len(donnees), "prénoms sauvegardés")