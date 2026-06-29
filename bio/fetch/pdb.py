import requests
from tqdm import tqdm
from typing import List, Dict, Optional
from bio.fetch.hgnc import Hgnc
from bio.types.types import HGNC_Database_Fields

class Pdb:
    
    def __init__(self, symbols: Optional[List[str]] = None) -> None:
        self.__pdb_ids = []
        if symbols is not None:
            for symbol in symbols:
                uniprot_ids = Pdb.get_uniprot_ids(symbol)
                if uniprot_ids is not None:
                    pdb_data = Pdb.get_pdb_ids(uniprot_ids)
                    if pdb_data is not None:
                        self.__pdb_ids.append(pdb_data)
    
   
    @staticmethod
    def get_uniprot_ids(symbol:str) -> List[str]:
        hgnc = Hgnc()
        gene_entry = hgnc.dataframe[hgnc.dataframe[HGNC_Database_Fields.SYMBOL.value] == symbol]
        if gene_entry.empty:
            return None
        uniprot_ids = gene_entry['uniprot_ids'].values[0]
        if isinstance(uniprot_ids, str):
            return uniprot_ids.split(',')
        return uniprot_ids
    
    @staticmethod
    def get_pdb_ids(uniprot_ids: List[str]) -> Dict[str, List[str]]:
        if uniprot_ids is None:
            return None
        pdb_ids = []
        for uniprot_id in uniprot_ids:
            url = f"https://rest.uniprot.org/uniprotkb/{uniprot_id}.json"
            response = requests.get(url)
            if response.status_code != 200:
                continue
            data = response.json()
            temp = []
            for ref in data.get("uniProtKBCrossReferences", []):
                if ref.get("database") == "PDB":
                    temp.append(ref.get("id"))
            pdb_ids.append({'uniprot_id': uniprot_id, 'pdb_ids': temp})
        return pdb_ids if pdb_ids else None
    
    def fetch(self, fmt="pdb", output_dir = "bio/data/pdbs/") -> None:
        if self.__pdb_ids is not None or self.__pdb_ids != []:
            # Tüm PDB ID'lerini tek bir listede topla
            all_pdb_ids = []
            for values in self.__pdb_ids:
                all_pdb_ids.extend(values[0]['pdb_ids'])
            # Tek bir tqdm ile tüm PDB'leri indir
            for pdb_id in tqdm(all_pdb_ids, desc="Downloading PDBs"):
                url = f"https://files.rcsb.org/download/{pdb_id}.{fmt}"
                r = requests.get(url)
                if r.status_code != 200:
                    continue
                path = f"{output_dir}/{pdb_id}.{fmt}"
                with open(path, "wb") as f:
                    f.write(r.content)

