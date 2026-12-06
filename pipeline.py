import subprocess
import sys

ETAPES = ["collecter.py", "charger.py"]

for etape in ETAPES:
    print("Lancement de", etape)
    resultat = subprocess.run([sys.executable, etape])
    if resultat.returncode != 0:
        print("Échec à l'étape", etape)
        sys.exit(1)

print("Pipeline terminé")