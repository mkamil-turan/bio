"""
NCBI Gene veritabanı istemcisi.
 
Bu modül, gen arama, özet bilgi alma ve dizi indirme işlemlerini
``NcbiSession`` üzerinden yönetir.
"""

from __future__ import annotations

from typing import Optional, List, Dict, Any
from urllib.parse import urlencode
import xml.etree.ElementTree as ET

from bio.fetch.session import NcbiSession
from bio.types.types import NcbiGeneFormat, NcbiGeneOrganism

class Ncbi:
    """
    CBI Gene veritabanından gen bilgilerini aramak, özet almak ve dizileri indirmek için sınıf.
    ncbi = Ncbi()
    tek komutta her şey:
        result = ncbi.fetch_by_symbol("BDNF", organism="human")

    gene_id = ncbi.search_gene("BDNF")
    summary = ncbi.get_gene_summary(gene_id)
    files = ncbi.download_sequence(gene_id, [NcbiGeneFormat.FASTA_GENE])
    """

    _BASE_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
    
    def __init__(self, session: NcbiSession) -> None:
        self._session = session
        self._headers = {"Accept": "application/json"}
        
        self._organism_map = {
            "human": NcbiGeneOrganism.HUMAN.value,
            "mouse": NcbiGeneOrganism.MOUSE.value,
            "rat": NcbiGeneOrganism.RAT.value,
            "zebrafish": NcbiGeneOrganism.ZEBRAFISH.value,
            "fruit_fly": NcbiGeneOrganism.FRUIT_FLY.value,
            "worm": NcbiGeneOrganism.WORM.value
        }

    def _get(self, endpoint: str, params: Dict[str, Any]) -> Any: #Rate-limited GET isteği gönderir ve yanıtı döndürür.
        url = f"{self._BASE_URL}/{endpoint}?{urlencode(params)}"
        return self._session.get(url, headers=self._headers)
 
    def search_gene(
            self, 
            gene_symbol: str, 
            organism: str = "human"
    ) -> Optional[str]:
        
        """
        Gen sembolü ile NCBI Gene ID'sini bulur.
        
        Args:
            gene_symbol: Gen sembolü (örn: "BDNF", "TP53")
            organism: Organizma adı (varsayılan: "human")
        
        Returns:
            NCBI Gene ID veya None
        """
        taxon_id = self._organism_map.get(organism.lower())
        if not taxon_id:
            print(f"Geçersiz organizma: {organism}")
            print("Desteklenen organizmalar:", ", ".join(self._organism_map))
            return None
 
        params = {
            "db":      "gene",
            "term":    f"{gene_symbol}[Gene Name] AND {taxon_id}[Taxonomy ID]",
            "retmode": "json",
        }
        try:
            data   = self._get("esearch.fcgi", params).json()
            idlist = data.get("esearchresult", {}).get("idlist", [])
            if idlist:
                return idlist[0]
            print(f"'{gene_symbol}' geni '{organism}' organizmasında bulunamadı.")
            return None
        except Exception as e:
            print(f"Arama hatası: {e}")
            return None
        
    def get_gene_summary(self, gene_id: str) -> Optional[Dict[str, Any]]:
        """
        Gen ID'sine göre özet bilgilerini getirir.
        
        Args:
            gene_id: NCBI Gene ID
        
        Returns:
            Gen özet bilgileri sözlüğü veya None
        """
        params = {"db": "gene", "id": gene_id, "retmode": "json"}
        try:
            data = self._get("esummary.fcgi", params).json()
            return data.get("result", {}).get(gene_id)
        except Exception as e:
            print(f"Özet alma hatası: {e}")
            return None
        
    def _get_sequence_ids(self, gene_id: str) -> Dict[str, List[str]]:
        """
        Gene ID'den nuccore (DNA) ve protein ID'lerini getirir.
        Bu ID'ler gerçek sekansları içeren veritabanlarına işaret eder.
        """
        ids = {
            'dna': [],
            'protein': []
        }
        for db, key in [("nuccore", "dna"), ("protein", "protein")]:
            try:
                params = {
                    "dbfrom":  "gene",
                    "db":      db,
                    "id":      gene_id,
                    "retmode": "xml",
                }
                resp = self._session.get(
                    f"{self._BASE_URL}/elink.fcgi?{urlencode(params)}",
                    headers=self._headers,
                )
                root     = ET.fromstring(resp.content)
                ids[key] = [
                    elem.text
                    for elem in root.findall(".//LinkSetDb/Link/Id")
                ]
            except Exception as e:
                print(f"{db} ID alma hatası: {e}")
 
        return ids

    def download_sequence(
        self,
        gene_id: str,
        formats: List[NcbiGeneFormat],
    ) -> Dict[str, Optional[Any]]:
        seq_ids = self._get_sequence_ids(gene_id)
        if not seq_ids["dna"] and not seq_ids["protein"]:
            print(f"Gene ID {gene_id} için sekans ID'si bulunamadı!")
            return {}
 
        downloaded: Dict[str, Any] = {}
        for fmt in formats:
            try:
                path = self._download_format(gene_id, fmt, seq_ids)
                if path:
                    downloaded[fmt.value] = path
                    print(f"{fmt.value} indirildi: {path.name}")
            except Exception as e:
                print(f"{fmt.value} indirme hatası: {e}")
 
        return downloaded
    
    def _download_format(
        self,
        gene_id:     str,
        format_type: NcbiGeneFormat,
        seq_ids:     Dict[str, List[str]],
    ) -> Optional[Any]:
        _MAP = {
            NcbiGeneFormat.FASTA_GENE:       ("nuccore", "dna",     "fasta",      "fasta"),
            NcbiGeneFormat.FASTA_TRANSCRIPT: ("nuccore", "dna",     "fasta",      "fasta"),
            NcbiGeneFormat.FASTA_PROTEIN:    ("protein", "protein", "fasta",      "fasta"),
            NcbiGeneFormat.GENBANK:          ("gene",    None,      "gb",         "gb"),
            NcbiGeneFormat.GENE_TABLE:       ("gene",    None,      "gene_table", "txt"),
        }

        if format_type not in _MAP:
            raise ValueError(f"Desteklenmeyen format: {format_type}")

        db, id_key, rettype, ext = _MAP[format_type]

        if id_key:
            if not seq_ids[id_key]:
                print(f"{format_type.value} için sekans bulunamadı.")
                return None
            seq_id = seq_ids[id_key][0]
        else:
            seq_id = gene_id

        params = {"db": db, "id": seq_id, "rettype": rettype, "retmode": "text"}
        try:
            resp = self._session.get(
                f"{self._BASE_URL}/efetch.fcgi?{urlencode(params)}",
                headers=self._headers,
            )
            if len(resp.content) > 100:
                out = self._session.data_dir / f"gene_{gene_id}_{format_type.value}.{ext}"
                out.write_bytes(resp.content)
                return out
            print(f"Boş veya çok kısa içerik: {format_type.value}")
            return None
        except Exception as e:
            print(f"İndirme hatası ({format_type.value}): {e}")
            return None

    def fetch_by_symbol(
        self,
        gene_symbol: str,
        organism:    str                         = "human",
        formats:     Optional[List[NcbiGeneFormat]] = None,
    ) -> Optional[Dict[str, Any]]:
        """Gen sembolü ile tüm işlemi yapar: arama, özet ve indirme.
 
        Parameters
        ----------
        gene_symbol : str
            Gen sembolü (örn. ``"BDNF"``).
        organism : str, optional
            Organizma adı. Varsayılan: ``"human"``.
        formats : list of NcbiGeneFormat, optional
            İndirilecek formatlar. ``None`` ise üç FASTA formatı indirilir.
 
        Returns
        -------
        dict or None
            Gen bilgileri ve indirilen dosya yolları; hata durumunda ``None``.
 
        Examples
        --------
        >>> result = ncbi.fetch_by_symbol("TERT", organism="human")
        >>> print(result["gene_id"])
        7015
        """
        if formats is None:
            formats = [
                NcbiGeneFormat.FASTA_GENE,
                NcbiGeneFormat.FASTA_TRANSCRIPT,
                NcbiGeneFormat.FASTA_PROTEIN,
            ]
 
        print(f"\nArama yapılıyor: {gene_symbol} geni aranıyor ({organism})...")
 
        gene_id = self.search_gene(gene_symbol, organism)
        if not gene_id:
            return None
        print(f"Bulundu! Gene ID: {gene_id}")
 
        summary = self.get_gene_summary(gene_id)
        if summary:
            print("Özet bilgileri alındı.")
 
        print("Diziler indiriliyor...")
        downloaded = self.download_sequence(gene_id, formats)
        print("İndirme tamamlandı.")
 
        return {
            "gene_id":     gene_id,
            "gene_symbol": gene_symbol,
            "organism":    organism,
            "summary":     summary,
            "downloads":   downloaded,
        }
 