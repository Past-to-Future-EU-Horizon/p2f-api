    
import pandas as pd
from p2f_api.service.keywords import create_dictionary_keyword


columns = ["taxonomic_id", "keyword", "object_type", "language"]

df_strat = pd.read_parquet("p2f_api/adminutils/strat_filtered_data.parquet", columns=columns)
df_gemet = pd.read_parquet("p2f_api/adminutils/gemet_filtered_data.parquet", columns=columns)


for row in df_gemet.itertuples(index=False):
    create_dictionary_keyword(
        keyword=row.keyword,
        taxon="GEMET",
        taxonomic_id=row.taxonomic_id,
        parent_keyword=None,
    )

for row in df_strat.itertuples(index=False):
    create_dictionary_keyword(
        keyword=row.keyword,
        taxon="Stratigraphy.org",
        taxonomic_id=row.taxonomic_id,
        parent_keyword=None,
    )