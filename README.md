# velometeo-pipeline

Mini projet de data engineering pour apprendre Python et construire un vrai pipeline de données, de la collecte jusqu'à l'analyse.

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
| `DataBrutVelibMeteo.py` | Sauvegarde les réponses brutes en JSON, avec la date UTC dans le nom (jamais écrasées) |
| `transformer.py` | Joint les tables avec Pandas, filtre, ajoute des colonnes |
| `regles.py` + `test_regles.py` | Règle de cohérence et ses tests (`pytest`) |
| `analyse.py` | Taux de remplissage et regroupements (`groupby`) |

## 4. Les choix que j'ai faits

- **Je garde les données brutes** sans les modifier : je peux rejouer la transformation si je change une règle.
- **Je compte ce que j'écarte** : 1 525 stations au départ, 23 hors service et 4 relevés incohérents écartés, donc 1 498 lignes propres.
- **Les heures sont en UTC** pour éviter les erreurs de fuseau horaire.
- **Schéma en étoile prévu** : `dim_station`, `dim_meteo`, `fait_releve`.

## 5. Lancer le projet

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install requests pandas pytest
python DataBrutVelibMeteo.py
python transformer.py
pytest
```

## 6. Où j'en suis

- [x] Collecte des données brutes
- [x] Transformation avec Pandas et tests
- [x] Première analyse
- [ ] Chargement dans PostgreSQL (prévu)
- [ ] Orchestration avec Airflow (prévu)
- [ ] Contrôles qualité avec Great Expectations (prévu)

## 7. Ce que j'ai appris

Gérer les erreurs réseau, séparer extraction et transformation, joindre des tables avec Pandas, écrire un premier test.
