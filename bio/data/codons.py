from dataclasses import dataclass, field
from typing import Mapping, Tuple


@dataclass(frozen=True)
class StandardCodonTable:
    """
    Değiştirilemez (immutable) standart genetik kod tablosu.

    - 'table'      : Kodon -> Aminoasit eşleştirmesi
    - 'start_codons' : Başlangıç kodonları
    - 'stop_codons'  : Stop kodonları
    """

    name: str = "Standard Genetic Code"
    alt_name: str = "SGC0"
    table_id: int = 1

    table: Mapping[str, str] = field(default_factory=lambda: {
        "UUU": "F", "UUC": "F", "UUA": "L", "UUG": "L",
        "UCU": "S", "UCC": "S", "UCA": "S", "UCG": "S",
        "UAU": "Y", "UAC": "Y",
        "UGU": "C", "UGC": "C", "UGG": "W",
        "CUU": "L", "CUC": "L", "CUA": "L", "CUG": "L",
        "CCU": "P", "CCC": "P", "CCA": "P", "CCG": "P",
        "CAU": "H", "CAC": "H",
        "CAA": "Q", "CAG": "Q",
        "CGU": "R", "CGC": "R", "CGA": "R", "CGG": "R",
        "AUU": "I", "AUC": "I", "AUA": "I",
        "AUG": "M",
        "ACU": "T", "ACC": "T", "ACA": "T", "ACG": "T",
        "AAU": "N", "AAC": "N",
        "AAA": "K", "AAG": "K",
        "AGU": "S", "AGC": "S", "AGA": "R", "AGG": "R",
        "GUU": "V", "GUC": "V", "GUA": "V", "GUG": "V",
        "GCU": "A", "GCC": "A", "GCA": "A", "GCG": "A",
        "GAU": "D", "GAC": "D",
        "GAA": "E", "GAG": "E",
        "GGU": "G", "GGC": "G", "GGA": "G", "GGG": "G",
        "UAA": "*", "UAG": "*", "UGA": "*",
    })

    start_codons: Tuple[str, ...] = ("AUG",)
    stop_codons: Tuple[str, ...] = ("UAA", "UAG", "UGA")

@dataclass(frozen=True)
class VertebrateMitochondrialCodonTable:
    """
    Değiştirilemez (immutable) Vertebrate Mitochondrial Genetic Code (SGC1).

    - Kod: SGC1 (NCBI Genetic Code 2)
    - Bazı önemli farklar:
        * TGA → W (stop değil)
        * AGA, AGG → Stop
        * ATA → M (Met)
        * Birden fazla alternatif start kodon var
    """

    name: str = "Vertebrate Mitochondrial"
    alt_name: str = "SGC1"
    table_id: int = 2

    table: Mapping[str, str] = field(default_factory=lambda: {
        "UUU": "F", "UUC": "F", "UUA": "L", "UUG": "L",
        "UCU": "S", "UCC": "S", "UCA": "S", "UCG": "S",
        "UAU": "Y", "UAC": "Y",
        "UGU": "C", "UGC": "C", "UGA": "W", "UGG": "W",
        "CUU": "L", "CUC": "L", "CUA": "L", "CUG": "L",
        "CCU": "P", "CCC": "P", "CCA": "P", "CCG": "P",
        "CAU": "H", "CAC": "H",
        "CAA": "Q", "CAG": "Q",
        "CGU": "R", "CGC": "R", "CGA": "R", "CGG": "R",
        "AUU": "I", "AUC": "I", "AUA": "M", "AUG": "M",
        "ACU": "U", "ACC": "U", "ACA": "U", "ACG": "U",
        "AAU": "N", "AAC": "N",
        "AAA": "K", "AAG": "K",
        "AGU": "S", "AGC": "S",
        "AGA": "*", "AGG": "*",  # Mitochondrial SUOP
        "GUU": "V", "GUC": "V", "GUA": "V", "GUG": "V",
        "GCU": "A", "GCC": "A", "GCA": "A", "GCG": "A",
        "GAU": "D", "GAC": "D",
        "GAA": "E", "GAG": "E",
        "GGU": "G", "GGC": "G", "GGA": "G", "GGG": "G",
        "UAA": "*", "UAG": "*",  # Ek stoplar
    })

    stop_codons: Tuple[str, ...] = ("UAA", "UAG", "AGA", "AGG")
    start_codons: Tuple[str, ...] = ("AUU", "AUC", "AUA", "AUG", "GUG")



CODON_TABLES = {
    "SGC0": StandardCodonTable(),   # Standard Genetic Code
    "SGC1": VertebrateMitochondrialCodonTable(),  # Vertebrate Mitochondrial
}
