import math
from typing import Union, Optional, Tuple, Dict
from bio.io.protein import Protein
from bio.io.features import Features
from bio.io.sequence import Sequence
from bio.types.types import Molecule
from bio.data.codons import *


class Rna(Sequence):
    
    def __init__(self,
                 sequence: Union[str, Sequence],
                 name: str = "Unknown",
                 features: Optional[Features] = None,
                 direction: Tuple[int, int] = (5, 3)) -> None:
        if isinstance(sequence, Sequence):
            super().__init__(sequence.sequence.replace("T", "U"), sequence.name, sequence.features)
        else:
            super().__init__(sequence.replace("T", "U"), name, features)
        self.__direction: Tuple[int, int] = direction
        self.__type = Molecule.RNA
        
    @property
    def type(self) -> Molecule:
        return self.__type
    
    def __repr__(self) -> str:
        seq = self.sequence if len(self) < 80 else self.sequence[:40] + "..." + self.sequence[-40:]
        name = self.name if self.name else "Unknown"
        return f"{name}:{self.__direction[0]}'-{seq}-{self.__direction[1]}' [{len(self)}] <{self.__type.value}>"
    
    def translate(self, table: str = "SGC0") -> Protein:
        if table not in CODON_TABLES:
            raise ValueError(f"Invalid codon table: {table}")
        codon_table = CODON_TABLES[table]
        rna_seq = self.sequence.upper()
        aa_chain = []
        for i in range(0, len(rna_seq) - 2, 3):
            codon = rna_seq[i:i+3]
            if codon not in codon_table.table:
                aa_chain.append("X")
                continue
            aa = codon_table.table[codon]
            if aa == "*":
                break
            aa_chain.append(aa)
        protein_seq = "".join(aa_chain)
        protein_name = f"{self.name}" if self.name else None
        return Protein(sequence=protein_seq, 
                       name=protein_name, 
                       features=self.features)
    
    def get_rna_reverse_complement(seq: str) -> str:
        # U -> A, A -> U, G -> C, C -> G
        complement_map = str.maketrans('AUCG', 'UAGC')
        comp_seq = seq.upper().translate(complement_map)
        # Ters çevir
        return comp_seq[::-1]

    def tm(self, Ct: float = 2.0e-6, Na_conc: float = 1.0) -> Dict[str, Union[str, float, bool]]:
        import math

        seq1 = self.sequence.upper().replace("T", "U")  # güvenlik için
        complement_map = str.maketrans("AUCG", "UAGC")

        # Alt zincir (3'→5') için sadece komplement:
        seq2_for_NN = seq1.translate(complement_map)  # NN tablosu için

        # Self-complementary kontrolü için reverse-complement:
        rc = seq2_for_NN[::-1]

        R = 1.987  # cal/(mol*K)

        NN_PARAMS = {
            "AA/UU": (-10.0, -30.4), "UU/AA": (-10.0, -30.4),
            "AU/UA": (-10.1, -30.8), "UA/AU": (-11.1, -31.5),
            "CA/GU": (-12.1, -32.1), "UG/AC": (-12.1, -32.1),
            "GU/CA": (-10.7, -28.7), "AC/UG": (-10.7, -28.7),
            "CU/GA": (-11.2, -30.4), "UC/AG": (-11.2, -30.4),
            "GA/CU": (-11.7, -30.5), "AG/UC": (-11.7, -30.5),
            "CG/GC": (-11.1, -28.8), "GC/CG": (-13.8, -34.6),
            "GG/CC": (-14.8, -38.4), "CC/GG": (-14.8, -38.4),
        }

        INIT_H, INIT_S = 4.6, -2.9

        if len(seq1) != len(seq2_for_NN) or len(seq1) < 2:
            return {"error": "Diziler aynı uzunlukta olmalı ve uzunlukları 2'den büyük veya eşit olmalıdır."}

        total_H = INIT_H
        total_S = INIT_S
        N_bp = len(seq1)

        for i in range(N_bp - 1):
            top_NN = seq1[i:i+2]
            bottom_NN = seq2_for_NN[i:i+2]   # DİKKAT: sadece complement
            nn_key = f"{top_NN}/{bottom_NN}"

            try:
                dH, dS = NN_PARAMS[nn_key]
                total_H += dH
                total_S += dS
            except KeyError:
                return {"error": f"Dinükleotit çifti '{nn_key}' parametre tablosunda bulunamadı."}

        # self-complement kontrolü reverse-complement üzerinden
        seq1_is_self_complementary = (seq1 == seq2_for_NN)

        F = 1.0 if seq1_is_self_complementary else 4.0
        Ct_total = Ct / F

        if Na_conc <= 0.0:
            return {"error": "Sodyum konsantrasyonu sıfır veya negatif olamaz."}

        Tm_K = (1000 * total_H) / (total_S + (R * math.log(Ct_total)))
        Tm_C = Tm_K - 273.15

        salt_correction = 16.6 * math.log10(Na_conc)
        Tm_final_c = Tm_C + salt_correction

        return {
            "sequence_1 (5'->3')": seq1,
            "sequence_2 (3'<-5')": seq2_for_NN,
            "is_self_complementary": seq1_is_self_complementary,
            "total_dH_kcal_mol": round(total_H, 2),
            "total_dS_cal_mol_K": round(total_S, 2),
            "Tm_Celsius (Salt Corrected)": round(Tm_final_c, 2),
            "Tm_Kelvin (Salt Corrected)": round(Tm_final_c + 273.15, 2),
            "Na_concentration_M": Na_conc,
            "Oligo_concentration_M": Ct,
        }
    
    def self_dimer_map(self) -> str:
        """
        Self-dimer haritasını oluşturur.
        RNA dizisi kendi reverse complement'i ile eşleştirilir.
        
        Returns:
            str: Self-dimer haritası
        """
        seq = self.sequence.upper()
        
        # Reverse complement hesapla
        complement_map = str.maketrans('AUCG', 'UAGC')
        rc = seq.translate(complement_map)[::-1]
        
        # En iyi eşleşmeyi bul (sliding window)
        max_matches = 0
        best_offset = 0
        best_alignment_start = 0
        
        # İleri yönde kaydırma
        for offset in range(len(seq)):
            matches = 0
            for i in range(min(len(seq) - offset, len(rc))):
                if seq[offset + i] == rc[i]:
                    matches += 1
            if matches > max_matches:
                max_matches = matches
                best_offset = offset
                best_alignment_start = 0
        
        # Ters yönde kaydırma (rc'yi kaydır)
        for offset in range(1, len(rc)):
            matches = 0
            for i in range(min(len(seq), len(rc) - offset)):
                if seq[i] == rc[offset + i]:
                    matches += 1
            if matches > max_matches:
                max_matches = matches
                best_offset = 0
                best_alignment_start = offset
        
        # Haritayı oluştur
        result = []
        
        # Üst dizi
        if best_offset > 0:
            result.append(" " * (best_offset * 2) + f"5'->{''.join(seq)}-3'")
        else:
            result.append(f"5'->{''.join(seq)}-3'")
        
        # Eşleşme çizgisi
        match_line = []
        if best_offset > 0:
            match_line.append(" " * (best_offset * 2 + 4))
            for i in range(min(len(seq) - best_offset, len(rc))):
                if seq[best_offset + i] == rc[i]:
                    match_line.append("|")
                else:
                    match_line.append(" ")
        else:
            match_line.append(" " * (best_alignment_start * 2 + 4))
            for i in range(min(len(seq), len(rc) - best_alignment_start)):
                if seq[i] == rc[best_alignment_start + i]:
                    match_line.append("|")
                else:
                    match_line.append(" ")
        result.append("".join(match_line))
        
        # Alt dizi (reverse complement)
        if best_alignment_start > 0:
            result.append(" " * (best_alignment_start * 2) + f"3'<-{''.join(rc)}-5'")
        else:
            result.append(" " * (best_offset * 2) + f"3'<-{''.join(rc)}-5'")
        
        return "\n".join(result)
        
    
 