import sys

import great_expectations as gx

from transformer import transformer

df = transformer()

context = gx.get_context()
source = context.data_sources.add_pandas("velometeo")
asset = source.add_dataframe_asset("releves")
batch_def = asset.add_batch_definition_whole_dataframe("tout_le_tableau")
batch = batch_def.get_batch(batch_parameters={"dataframe": df})

REGLES = {
    "station_id jamais vide": gx.expectations.ExpectColumnValuesToNotBeNull(column="station_id"),
    "velos jamais vides": gx.expectations.ExpectColumnValuesToNotBeNull(column="num_bikes_available"),
    "velos jamais negatifs": gx.expectations.ExpectColumnValuesToBeBetween(column="num_bikes_available", min_value=0),
    "pas de doublon (station, horodatage)": gx.expectations.ExpectCompoundColumnsToBeUnique(column_list=["station_id", "horodatage_utc"]),
}

echecs = 0
for nom, regle in REGLES.items():
    resultat = batch.validate(regle)
    etat = "OK" if resultat.success else "ECHEC"
    print(f"[{etat}] {nom}")
    if not resultat.success:
        echecs += 1

if echecs:
    print(f"{echecs} regle(s) en echec : pipeline arrete")
    sys.exit(1)

print("Qualite OK")