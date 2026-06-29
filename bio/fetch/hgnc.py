from __future__ import annotations
import httplib2 as http
import json
import pandas as pd
from urllib.parse import urlparse
from pathlib import Path
from dataclasses import dataclass
from typing import Optional, Iterable, Dict, Any, Union, List
from bio.types.types import HGNC_Searchable_Fields as SearchFields


class Hgnc:
    
    def __init__(self) -> None:
        self.__headers = {'Accept': 'application/json'}
        self.__uri = 'https://rest.genenames.org'
        self.__method = 'GET'
        self.__data_path = Path(__file__).parent.parent / 'data' / 'hgnc_complete_set.json'
        self.__df: Optional[pd.DataFrame] = None
        self.__json: Optional[Dict[str, Any]] = None
    
    @property
    def dataframe(self) -> pd.DataFrame:
        if self.__df is None:
            self._load_data()
        return self.__df
    
    @dataframe.setter
    def dataframe(self, df: pd.DataFrame) -> None:
        self.__df = df
        
    @property
    def json_data(self) -> Dict[str, Any]:
        if self.__json is None:
            self._load_data()
        return self.__json
    
    def _load_data(self) -> None:
        if not self.__data_path.exists():
            self.update_complete_set_data()
            
        with open(self.__data_path, 'r', encoding='utf-8') as f:
            self.__json = json.load(f)
            
        docs = []
        for doc in self.__json['response']['docs']:
            new_doc = doc.copy()
            for k, v in new_doc.items():
                if isinstance(v, list):
                    new_doc[k] = "|".join(map(str, v))
            docs.append(new_doc)
        self.__df = pd.DataFrame(docs)

    def update_complete_set_data(self) -> None:
        url = 'https://storage.googleapis.com/public-download-files/hgnc/json/json/hgnc_complete_set.json'
        h = http.Http()
        response, content = h.request(url, 'GET')
        if response['status'] == '200':
            self.__data_path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.__data_path, 'wb') as f:
                f.write(content)
        else:
            raise ValueError(f"Download error: {response['status']}")
    
    def fetch(self, fields: SearchFields, value: str) -> Optional[Dict[str, Any]]:
        path = f'/fetch/{fields.value}/{value}'
        target = urlparse(self.__uri + path)
        h = http.Http()
        response, content = h.request(target.geturl(), self.__method, body='', headers=self.__headers)
        if response['status'] == '200':
            return json.loads(content)
        else:
            raise ValueError(f"HGNC fetch error: {response['status']}")