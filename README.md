# velometeo-pipeline

Pipeline de données qui collecte la disponibilité des stations Vélib'
Métropole et la météo de Paris, les historise dans PostgreSQL et permet
d'étudier l'influence de la météo sur l'usage des vélos.

> Projet personnel de formation en data engineering. Le besoin est simulé,
> le projet est construit comme un projet professionnel.

## 1. Contexte et besoin (simulé)

Une équipe d'analystes souhaite savoir si la pluie, la température ou le vent
modifient la disponibilité des vélos. Les API ne fournissent que l'état
actuel, sans historique. Il faut donc collecter les données à intervalles
réguliers, les conserver et les rendre interrogeables en SQL.

## 2. Objectifs

- Collecter la disponibilité des stations Vélib' toutes les 15 minutes
- Collecter la météo de Paris (température, pluie, vent)
- Conserver les données brutes, sans modification
- Nettoyer et joindre les deux sources avec Pandas
- Charger l'historique dans PostgreSQL, sans doublons
- Orchestrer le tout avec Airflow
- Contrôler la qualité avant chargement

## 3. Sources de données

| Source | Contenu | Authentification |
|---|---|---|
| API Vélib' Métropole (flux GBFS) | disponibilité des vélos et des bornes, informations sur les stations | à vérifier dans la documentation |
| API Open-Meteo | météo horaire et actuelle | aucune clé (usage non commercial) |

## 4. Règles métier

- Un relevé = une station à un instant donné (clé : identifiant de station + horodatage)
- Les horodatages sont convertis en UTC
- Les stations hors service ou sans identifiant sont écartées et comptabilisées
- Le nombre de vélos disponibles ne peut pas être négatif ni dépasser la capacité
- Chaque relevé de vélos est associé à la météo de l'heure la plus proche

## 5. Architecture

```
Vélib' API ┐
           ├→ extraction (requests, retries) → données brutes (fichiers datés)
Météo API  ┘                                         │
                                                     ▼
                       transformation (Pandas) → qualité (Great Expectations)
                                                     │
                                                     ▼
                                         PostgreSQL (historique)
                      Orchestration : Airflow, un lancement