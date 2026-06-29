import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))


from bio.fetch import Hgnc
from bio.types.types import HGNC_Database_Fields 

hgnc = Hgnc()
gene_families = hgnc.dataframe[hgnc.dataframe[HGNC_Database_Fields.GENE_GROUP.value].str.contains('Tumor necrosis factor', na=False)][[HGNC_Database_Fields.SYMBOL.value, HGNC_Database_Fields.GENE_GROUP.value]]

mefv = hgnc.dataframe[hgnc.dataframe[HGNC_Database_Fields.SYMBOL.value] == 'MEFV']
print(mefv['uniprot_ids'].values[0])  # MEFV geninin UniProt ID'sini yazdır
