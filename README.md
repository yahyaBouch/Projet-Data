# velometeo-pipeline

Mini projet de data engineering pour apprendre Python et construire un vrai pipeline de données : collecte, nettoyage, contrôle qualité, chargement dans PostgreSQL et orchestration avec Airflow.

## 1. Pourquoi ce projet ?

**Le besoin.** Savoir où trouver un vélo à Paris, et si la météo change le nombre de vélos disponibles.

**Le problème.** L'API Vélib' ne donne que l'état **du moment** : pas d'historique. Les données vélos et météo viennent aussi de deux sources séparées.

**Mon objectif.** Construire un pipeline qui collecte les données, les garde brutes, les nettoie, les relie, puis les stocke pour analyser l'historique.

## 2. Les données

- **Vélib' (GBFS)** : `station_information` (données fixes : nom, capacité, position) et `station_status` (données en direct : vélos disponibles). Pas de clé d'API. Les deux se relient avec `station_id`.
- **Open-Meteo** : température, précipitations et vent. Pas de clé d'API non plus.

## 3. Ce que fait le code

| Fichier | Rôle |
|---|---|
| `api_avance.py` | Appels HTTP avec nouvelles tentatives (429/5xx) et délai d'attente |
| `velib.py`, `meteo.py` | Récupèrent les données des deux API |
| `collecter.py` | Sauvegarde les réponses brutes en JSON, avec la date UTC dans le nom (jamais écrasées) |
| `transformer.py` | Joint les tables avec Pandas, filtre, ajoute des colonnes |
| `regles.py` + `test_regles.py` + `test_transformer.py` | Règle de cohérence et ses tests (`pytest`) |
| `verifier.py` | Contrôles qualité (Great Expectations) : arrête le pipeline si une règle échoue |
| `charger.py` + `connexion.py` | Chargement dans PostgreSQL (schéma en étoile) avec `UPSERT`, sans doublons ; identifiants lus dans `.env` |
| `pipeline.py` | Lance la collecte puis le chargement en local, sans Airflow |
| `airflow/` | Docker Compose, image personnalisée, DAG `velometeo_pipeline` toutes les 15 minutes |

## 4. Les choix que j'ai faits

- **Je garde les données brutes** sans les modifier : je peux rejouer la transformation si je change une règle.
- **Je compte ce que j'écarte** : 1 525 stations au départ, 23 hors service et 4 relevés incohérents écartés, donc 1 498 lignes propres.
- **Les heures sont en UTC** pour éviter les erreurs de fuseau horaire.
- **Schéma en étoile prévu** : `dim_station`, `dim_meteo`, `fait_releve`.
- **Je charge avec `UPSERT`** (`ON CONFLICT`) : je peux relancer le pipeline sans créer de doublons.
- **Je ne lie pas une météo trop ancienne** : si l'écart avec les relevés dépasse 2 h, les relevés sont chargés sans météo.
- **Un contrôle qualité bloque le pipeline** : si une règle Great Expectations échoue, `charger` ne s'exécute pas et rien n'entre dans la base.
- **Aucun secret dans le code** : les identifiants de la base sont dans `.env`, ignoré par Git.
- **Image Airflow personnalisée** : Great Expectations est installé une seule fois dans l'image, pas à chaque démarrage.

## 5. Lancer le projet

**Prérequis :** Python 3.12, Docker Desktop.

**1. Environnement Python**

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

**2. Base PostgreSQL (Docker)**

```powershell
docker run -d --name velo-db -e POSTGRES_USER=velo -e POSTGRES_PASSWORD=<mot_de_passe> -e POSTGRES_DB=velometeo -p 5432:5432 -v velo_data:/var/lib/postgresql/data postgres:16
```

Créer les tables avec `schema.sql`, puis créer un fichier `.env` à la racine :

```
DB_USER=velo
DB_PASSWORD=<mot_de_passe>
DB_HOST=localhost
DB_PORT=5432
DB_NAME=velometeo
```

**3. Lancer le pipeline en local**

```powershell
python pipeline.py
python verifier.py
pytest
```

**4. Lancer avec Airflow (toutes les 15 minutes)**

```powershell
cd airflow
docker compose build
docker compose up -d
```

Ouvrir `http://localhost:8080`, activer le DAG `velometeo_pipeline`. Ordre des tâches : `collecter`, puis `verifier`, puis `charger`.

## 6. Où j'en suis

- [x] Collecte des données brutes
- [x] Transformation avec Pandas et tests
- [x] Chargement dans PostgreSQL (schéma en étoile, sans doublons)
- [x] Orchestration avec Airflow (Docker, toutes les 15 minutes)
- [x] Contrôles qualité avec Great Expectations (bloquent le chargement)

**Pistes d'amélioration :** nettoyage des vieux fichiers bruts, historique des changements de `dim_station` (SCD2), alertes en cas d'échec, tests automatiques sur GitHub (CI).

## 7. Ce que j'ai appris

Gérer les erreurs réseau, séparer extraction, transformation et chargement, joindre des tables avec Pandas, écrire des tests, modéliser un schéma en étoile, éviter les doublons avec `UPSERT`, orchestrer avec Airflow, vérifier la qualité des données avant de les charger.

**Transparence :** j'ai suivi ce projet avec l'aide de Claude (assistant IA d'Anthropic) comme tuteur : il m'a expliqué le code étape par étape ; j'ai moi-même exécuté, testé et corrigé chaque étape.
