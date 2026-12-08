from transformer import transformer
import great_expectations as gx

df = transformer()
print(gx.__version__, df.shape)
context = gx.get_context()
source = context.data_sources.add_pandas("velometeo")
asset = source.add_dataframe_asset("releves")
batch_def = asset.add_batch_definition_whole_dataframe("tout_le_tableau")
batch = batch_def.get_batch(batch_parameters={"dataframe": df})
print("Batch prêt :", batch)

regle = gx.expectations.ExpectColumnValuesToNotBeNull(column="num_bikes_available")
resultat = batch.validate(regle)
print("Règle respectée ?", resultat.success)

regle3 = gx.expectations.ExpectColumnValuesToBeBetween(column="num_bikes_available", min_value=0)
resultat3 = batch.validate(regle3)
print("Pas de vélos négatifs ?", resultat3.success)

import sys

if not resultat3.success:
    print("ÉCHEC qualité : pipeline arrêté")
    sys.exit(1)

print("Qualité OK")