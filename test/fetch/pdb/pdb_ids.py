import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))

from tqdm import tqdm
from bio.fetch.hgnc import Hgnc
from bio.fetch.pdb import Pdb

hgnc = Hgnc()
symbols = hgnc.dataframe['symbol'].unique().tolist()

data = []
for symbol in tqdm(['AYU', 'TBP'], desc="Fetching PDB IDs"):
    
    uniprot_ids = Pdb.get_uniprot_ids(symbol)
    print(symbol, uniprot_ids)
    if uniprot_ids is None:
        pdb_ids = Pdb.get_pdb_ids(uniprot_ids)
        if pdb_ids is None:
            continue
        else:
            pdb_ids[0]['symbol'] = symbol
            data.append(pdb_ids[0])

print(data)
