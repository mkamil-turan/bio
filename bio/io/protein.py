import math
from operator import neg
from typing import Union, Optional, Tuple
from bio.io.features import Features
from bio.io.sequence import Sequence
from bio.types.types import Molecule
from bio.data.aasets import STANDARD_AA
from bio.data.aafeatures import *

class Protein(Sequence):
    
    def __init__(self,
                 sequence: Union[str, Sequence],
                 name: str = "Unknown",
                 features: Optional[Features] = None
    ) -> None:
        if isinstance(sequence, Sequence):
            super().__init__(sequence.sequence, sequence.name, sequence.features)
        else:
            super().__init__(sequence, name, features)
        self.__type = Molecule.PROTEIN
        
    @property
    def type(self) -> Molecule:
        return self.__type
    
    def __repr__(self) -> str:
        return super().__repr__() + f" <{self.__type.value}>"
    
    def complexity(self) -> dict:
        seq = self.sequence.upper().replace(" ", "").replace("\n", "")
        filtered = [aa for aa in seq if aa in STANDARD_AA]
        length = len(filtered)
        if length == 0:
            return {
                "length": 0,
                "H": 0.0,
                "H_max_20": math.log2(20),
                "H_norm_20": 0.0,
                "H_max_obs": 0.0,
                "H_norm_obs": 0.0,
                "gini_simpson": 0.0,
                "effective_alphabet_size": 0.0,
            }
        freqs = self.frequencies()
        # Shannon entropisi (bit cinsinden)
        H = -sum(p * math.log2(p) for p in freqs.values())
        
        # 20 standart aa'ya göre maksimum entropi
        H_max_20 = math.log2(20)
        H_norm_20 = H / H_max_20
        
        # Sadece gözlenen aa sayısına göre maksimum entropi
        k_obs = len(freqs)  # dizide gerçekten kullanılan aa sayısı
        if k_obs > 1:
            H_max_obs = math.log2(k_obs)
            H_norm_obs = H / H_max_obs
        else:
            H_max_obs = 0.0
            H_norm_obs = 0.0
        
        # Gini-Simpson çeşitlilik indeksi: 1 - sum(p_i^2)
        gini_simpson = 1.0 - sum(p ** 2 for p in freqs.values())
        
        # Etkin alfabe büyüklüğü (Hill number): 2^H
        effective_alphabet_size = 2 ** H
        
        return {
            "H": H,
            "H_max_20": H_max_20,
            "H_norm_20": H_norm_20,
            "H_max_obs": H_max_obs,
            "H_norm_obs": H_norm_obs,
            "gini_simpson": gini_simpson,
            "effective_alphabet_size": effective_alphabet_size,
        }

    def molecular_weight(self) -> dict:
        residues = [aa for aa in self.sequence if aa in AA_MASS_AVG]
        N = len(residues)
        if N == 0:
            return {
                "length": 0,
                "mw": 0.0,
                "mw_per_residue": math.nan,
                "sum_free_aa_mass": 0.0,
                "n_peptide_bonds": 0,
            }
        sum_free_aa_mass = sum(AA_MASS_AVG[aa] for aa in residues)
        n_peptide_bonds = max(N - 1, 0)
        mw = sum_free_aa_mass - n_peptide_bonds * 18.01528
        mw_per_residue = mw / N
        return {"mw": mw,
            "mw_per_residue": mw_per_residue,
            "sum_free_aa_mass": sum_free_aa_mass,
            "n_peptide_bonds": n_peptide_bonds,
        }

    def total_charge(self, pH: float) -> float:
        n_term_charge = 1 / (1 + 10 ** (pH - PKA_N_TERM))
        c_term_charge = -1 / (1 + 10 ** (PKA_C_TERM - pH))
        total_charge = n_term_charge + c_term_charge
        for aa, count in self.counts().items():
            if aa in ("D", "E", "C", "Y"):  # asidik
                pKa = PKA_SIDECHAIN[aa]
                charge = -1 / (1 + 10 ** (pKa - pH))
                total_charge += charge * count
            elif aa in ("H", "K", "R"):  # bazik
                pKa = PKA_SIDECHAIN[aa]
                charge = 1 / (1 + 10 ** (pH - pKa))
                total_charge += charge * count
        return total_charge
    
    def isoelectric_point(self, tol: float = 1e-4) -> float:
        low, high = 0.0, 14.0
        while high - low > tol:
            mid = (low + high) / 2
            charge = self.total_charge(mid)
            if charge > 0:
                low = mid
            else:
                high = mid
        return (low + high) / 2

    def charge_density(self, pH: float) -> dict:
        N = len(self)
        if N == 0:
            return {
                "net_charge_density": 0,
                "positive_frac": 0,
                "negative_frac": 0,
                "positive_density": 0,
                "negative_density": 0,
            }

        pos = sum(1 for aa in self.sequence if aa in ("K", "R", "H"))
        neg = sum(1 for aa in self.sequence if aa in ("D", "E"))

        net = self.total_charge(pH)

        return {
            "net_charge_density": net / N,
            "positive_frac": pos / N,
            "negative_frac": neg / N,
            "positive_density": pos / N,
            "negative_density": neg / N,
        }
        
    def gravy(self, scale: dict[str, float] = KD_SCALE) -> float:
        values = [scale[aa] for aa in self.sequence  if aa in scale]
        if not values:
            return 0.0
        return sum(values) / len(values)
    
    def aliphatic_index(self, a: float = 2.9, b: float = 3.9) -> float:
        L = len(self.sequence)
        if L == 0:
            return 0.0
        counts = self.counts()
        XA = 100.0 * counts.get("A", 0) / L
        XV = 100.0 * counts.get("V", 0) / L
        XI = 100.0 * counts.get("I", 0) / L
        XL = 100.0 * counts.get("L", 0) / L
        AI = XA + a * XV + b * (XI + XL)
        return AI
    
    def flexibility_index(self, window: int | None = None):
        vals = [FLEX_SCALE[aa] for aa in self.sequence if aa in FLEX_SCALE]
        if not vals:
            return [] if window else 0.0
        if window is None or window <= 1:
            # Global ortalama esneklik
            return sum(vals) / len(vals)
        # Hareketli ortalama profil
        L = len(vals)
        if window > L:
            # pencere uzunluktan büyükse tüm diziye tek ortalama
            return [sum(vals) / L]

        profile = []
        half = window // 2
        for i in range(L):
            start = max(0, i - half)
            end = min(L, i + half + 1)
            window_vals = vals[start:end]
            profile.append(sum(window_vals) / len(window_vals))

        return profile
    
    
    def instability_index(self) -> float:
        L = len(self.sequence)
        if L < 2:
            return 0.0

        score = 0.0
        for i in range(L - 1):
            dipep = self.sequence[i : i + 2]
            aa1, aa2 = dipep[0], dipep[1]
            try:
                score += DIWV[aa1][aa2]
            except KeyError:
                # Eğer DIWV tablosunda yoksa, katkısını 0 varsayıyoruz.
                # Tam tabloyu doldurduğunda bu durum olmamalı.
                score += 0.0

        return (10.0 / L) * score

    def aromaticity_index(self) -> float:
        n_arom = sum(1 for aa in self.sequence if aa in FEATURES_TO_AMINACIDS['aromatic'] )
        return n_arom / len(self)

    def extinction_coefficient(self, use_cys_contribution: bool = False) -> Tuple[float, float]:
        counts = self.counts()
        coeff = (counts.get("W", 0) * 5500.0) + \
                (counts.get("Y", 0) * 1490.0)
        if use_cys_contribution:
            coeff += counts.get("C", 0) * 125.0
        molar_ext_coeff = coeff
        mw_data = self.molecular_weight()
        mw = mw_data["mw"]
        if mw > 0:
            mg_ml_absorbance = molar_ext_coeff / mw 
        else:
            mg_ml_absorbance = 0.0
        return {'coeff':molar_ext_coeff, 
                'abs':mg_ml_absorbance}

    def globularity_ratio(self) -> dict:
        L = len(self)
        mw_data = self.molecular_weight()
        mw = mw_data["mw"]
        if L == 0 or mw == 0:
            return {
                "mw_partial_specific_volume": 0.0,
                "estimated_rg": 0.0,
                "radius":0.0,
                "compactness_index": math.nan
            }
      
        sum_of_weighted_volumes = sum(
            (AA_MASS_AVG.get(aa, 0.0) - 18.015) * AA_SPECIFIC_VOLUME.get(aa, 0.0)
            for aa in self.sequence if aa in AA_MASS_AVG and aa in AA_SPECIFIC_VOLUME
        )
        if mw > 0:
            mw_partial_specific_volume = sum_of_weighted_volumes / mw
        else:
            mw_partial_specific_volume = 0.73 # MW=0 durumunda varsayılan değer
        estimated_rg = 2.2 * (mw ** (1/3)) # Angström (A) biriminde.   
        radius = (3 * mw_partial_specific_volume / (4 * math.pi)) ** (1/3)
        globularity_index = radius / estimated_rg if estimated_rg > 0 else math.nan       
        return {
            "mw_partial_specific_volume": mw_partial_specific_volume,
            "estimated_rg": estimated_rg,
            "globularity_index": globularity_index,
            "radius": radius
        }