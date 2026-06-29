import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", ".."))

from bio.fetch.ncbi import Ncbi
from bio.fetch.session import NcbiSession
from bio.types.types import NcbiGeneFormat, NcbiGeneOrganism

API_KEY = "9dafc7d6d292b695e17f07464027194afe08"
E_MAIL  = "drlcerenn.1111@gmail.com"

def test_search_gene(ncbi: Ncbi) -> None:
    print("\n" + "=" * 50)
    print("TEST: search_gene")
    print("=" * 50)
    gene_id = ncbi.search_gene("TERT", organism="human")
    print("Gene ID:", gene_id)
    assert gene_id is not None, "Gene ID bulunamadı!"
    print("\nTüm organizmalar için TERT araması:")
    for org in NcbiGeneOrganism:
        gid = ncbi.search_gene("TERT", organism=org.name.lower())
        print(f"  {org.name.lower():<12}: {gid}")

def test_get_gene_summary(ncbi: Ncbi) -> None:
    print("\n" + "=" * 50)
    print("TEST: get_gene_summary")
    print("=" * 50)
    summary = ncbi.get_gene_summary("7015")
    assert summary is not None, "Özet alınamadı!"
    print("Gen adı   :", summary.get("name"))
    print("Açıklama  :", summary.get("description"))
    print("Kromozom  :", summary.get("chromosome"))

def test_get_sequence_ids(ncbi: Ncbi) -> None:
    print("\n" + "=" * 50)
    print("TEST: _get_sequence_ids")
    print("=" * 50)
    seq_ids = ncbi._get_sequence_ids("7015")
    print("DNA ID sayısı    :", len(seq_ids["dna"]))
    print("Protein ID sayısı:", len(seq_ids["protein"]))
    print("İlk 3 Protein ID :", seq_ids["protein"][:3])

def test_fetch_by_symbol(ncbi: Ncbi) -> None:
    print("\n" + "=" * 50)
    print("TEST: fetch_by_symbol")
    print("=" * 50)
    result = ncbi.fetch_by_symbol("TERT", organism="human")
    assert result is not None, "fetch_by_symbol None döndürdü!"
    print("İndirilen dosyalar:", list(result["downloads"].keys()))  

if __name__ == "__main__":
    with NcbiSession(api_key=API_KEY, e_mail=E_MAIL) as session:
        ncbi = Ncbi(session)
        test_search_gene(ncbi)
        test_get_gene_summary(ncbi)
        test_get_sequence_ids(ncbi)
        test_fetch_by_symbol(ncbi)
    print("\nTüm testler tamamlandı.")