import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))

from bio.fetch.hgnc import Hgnc
from bio.fetch.pdb import Pdb

"""uniprot_ids = Pdb.get_uniprot_ids('MEFV')
pdb_ids = Pdb.get_pdb_ids(uniprot_ids)
print(uniprot_ids)
print(pdb_ids)"""

hgnc = Hgnc()
tnf_genes = hgnc.dataframe[hgnc.dataframe['gene_group'].str.contains('tumor necrosis', case=False, na=False)]
symbols = tnf_genes['symbol'].tolist()
                            
pdb = Pdb(symbols)
pdb.fetch(fmt='pdb', output_dir = "bio/data/pdbs/TNFS")
