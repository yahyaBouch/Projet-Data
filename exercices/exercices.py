

ages = [25, 31, 42, 19]

print(max (ages))
print(sum(ages))
print(sum(ages) / len(ages))

print(ages)

film = {"titre": "Inception", "annee": 2010, "note": 8.8}

print(film["titre"])        # lire une valeur
film["annee"] = 1999        # modifier une valeur
film["note"] = "9/10"       # modifier une autre valeur
film["realisateur"] = "Nolan"   # ajouter une nouvelle clé
print(film)



resultats = [
    {"name": "marie", "age": 35},
    {"name": "lucas", "age": 41},
    {"name": "emma", "age": 28},
]

for r in resultats:
    if r["age"] > 30:
        print(r["name"], "a", r["age"], "ans")

def dire_bonjour(prenom):
    return "Bonjour " + prenom

print(dire_bonjour("Yahya"))
print(dire_bonjour("Marie"))



def prendre_cocazero(Limonade):
  return "Prendre" +  Limonade

print(prendre_cocazero("cocazero")) 
print(prendre_cocazero("Hawai")) 
print(prendre_cocazero("fanta")) 
print(prendre_cocazero("Poms")) 


def moyenne(nombres):
    return sum(nombres) / len(nombres)

print(moyenne([25, 31, 42, 19]))
print(moyenne([10, 20]))


def age_max(personnes):
    return max([p["age"] for p in personnes])

print(age_max(resultats))


def noms_des_plus_de(personnes, age_min):
    noms = []
    for p in personnes:
        if p["age"] > age_min:
            noms.append(p["name"])
    return noms

print(noms_des_plus_de(resultats, 30))