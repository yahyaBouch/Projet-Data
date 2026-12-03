# velometeo-pipeline

Pipeline de données qui collecte la disponibilité des stations Vélib'
Métropole et la météo de Paris, les historise dans PostgreSQL et permet
d'étudier l'influence de la météo sur l'usage des vélos.

> Projet personnel de formation en data engineering. Le besoin est simulé,
> le projet est construit comme un projet professionnel.

**Version du document : 1.1**

## 1. Contexte et besoin (simulé)

Une équipe d'analystes souhaite savoir si la pluie, la température ou le vent
modifient la disponibilité des vélos. Les API ne fournissent que l'état
actuel, sans historique. Il faut donc collecter les données à intervalles
réguliers, les conserver et les rendre interrogeables en SQL.

## 2. Objectifs

- Collecter la disponibilité des stations Vélib' toutes les 15 minutes
- Collecter la météo de Paris (température, pluie, vent)
- Conserver les données brutes, sans modification, sur un stockage compatible S3 (MinIO, via boto3)
- Nettoyer et joindre les deux sources avec Pandas
- Charger l'historique dans PostgreSQL, sans doublons
- Modéliser l'historique en étoile : une table de faits (relevés) et des dimensions (stations, météo)
- Orchestrer le tout avec Airflow
- Contrôler la qualité avant chargement

## 3. Sources de données

| Source | Contenu | Authentification |
|---|---|---|
| API Vélib' Métropole (flux GBFS) | disponibilité des vélos et des bornes (`station_status`), informations sur les stations (`station_information`) | à confirmer dans la documentation |
| API Open-Meteo | météo horaire et actuelle | aucune clé (usage non commercial) |

Le fichier `gbfs.json` du flux Vélib' sert de table des matières : il donne les
adresses des fichiers `station_information` et `station_status`. L'adresse
exacte est à confirmer en lisant ce fichier (étape 1 du jour 4).

## 4. Règles métier

- Un relevé = une station à un instant donné (clé : identifiant de station + horodatage)
- Les horodatages sont convertis en UTC
- Les stations hors service ou sans identifiant sont écartées et comptabilisées
- Le nombre de vélos disponibles ne peut pas être négatif ni dépasser la capacité
- Chaque relevé de vélos est associé à la météo de l'heure la plus proche

## 5. Architecture

    Vélib' GBFS ┐
                ├→ extraction (requests, retries) → brut daté (MinIO, boto3)
    Open-Meteo  ┘                                         │
                                                          ▼
                         transformation (Pandas) → qualité (Great Expectations)
                                                          │
                                                          ▼
                                      PostgreSQL (modèle en étoile)

                         Orchestration : Airflow, un lancement toutes les 15 min

## 6. Modèle de données (étoile)

| Table | Type | Contenu |
|---|---|---|
| `dim_station` | dimension | identifiant, nom, latitude, longitude, capacité |
| `dim_meteo` | dimension | heure, température, précipitations, vent |
| `fait_releve` | faits | station, horodatage, vélos disponibles, places libres |

La jointure se fait par `station_id` (vélos) et par l'heure (météo).

## 7. Contraintes techniques

- Gestion des erreurs : retries avec pause croissante (429, 5xx)
- Aucun secret dans le code (variables d'environnement)
- Pipeline idempotent : relancé deux fois, aucun doublon
- Code testé (pytest) et versionné (Git, branches, Pull Requests)

## 8. Livrables

1. Connecteurs d'extraction fiables
2. Stockage brut daté
3. Transformation et jointure documentées
4. Base PostgreSQL alimentée automatiquement (modèle en étoile)
5. DAG Airflow
6. Contrôles de qualité
7. Comparatif Pandas / Polars / PySpark / Dask sur l'historique
8. README, schéma d'architecture, tests

## 9. Critères de réussite

- Le pipeline tourne seul pendant 7 jours sans intervention
- Une panne d'API n'arrête pas le pipeline
- Aucun doublon dans la base
- Les tests passent
- Un nouveau venu peut le lancer avec le README seul

## 10. Hors périmètre

Tableau de bord, prédiction par apprentissage automatique, streaming
temps réel, déploiement cloud (étape suivante, après la formation).

## 11. Planning

| Semaine | Livrable |
|---|---|
| 1 | connecteurs d'extraction fiables, stockage brut daté |
| 2 | transformation et jointure Pandas, chargement dans PostgreSQL |
| 3 | DAG Airflow toutes les 15 min, stockage MinIO en Parquet |
| 4 | comparatif Pandas / Polars / PySpark / Dask |
| 5 | contrôles de qualité, tests, README final |
