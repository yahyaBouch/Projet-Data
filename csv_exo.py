import csv

# 1. Écrire un CSV
with open("eleves.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["nom", "note"])
    writer.writerow(["Yahya", 15])
    writer.writerow(["Sara", 12])

# 2. Relire le CSV
with open("eleves.csv", "r") as f:
    reader = csv.DictReader(f)
    for ligne in reader:
        print(ligne["nom"], ligne["note"])