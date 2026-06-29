import copy
from typing import Iterator, List, Optional, AnyStr
from bio.io.features import Features
from bio.data.codons import *
from collections import Counter


class Sequence:
    
    def __init__(self, sequence:str, 
                 name:str='Teo1',
                 features: Optional[Features] = Features()
                 ):
        self.__sequence = sequence.upper()
        self.__name = name
        self.__features = features
        self.__counts = Counter(self.__sequence)
    
    @classmethod
    def from_fasta_file(cls, file_name: str, record_index: int = 0) -> "Sequence":
        from ..parsers.fasta import Fasta
        records = Fasta.from_file(file_name)
        if not records:
            raise ValueError(f"No record found in FASTA file: {file_name}")
        try:
            record = records[record_index]
        except IndexError as exc:
            raise IndexError(
                f"FASTA file does not contain index {record_index}. "
                f"Total number of records: {len(records)}"
            ) from exc

        header = record["header"]
        sequence = record["sequence"]

        # Header'daki ilk token'ı isim olarak kullan (örn. accession / ID)
        name = header.split()[0] if header else "Unknown"

        # Header'dan Features nesnesi çıkar (tekil Features döndüğünü varsayıyoruz)
        feature: Optional[Features] = Fasta.extract_feature(header)

        return cls(sequence=sequence, name=name, features=feature)
    
    @property
    def sequence(self) -> AnyStr:
        return self.__sequence
    
    @sequence.setter
    def sequence(self, value: str):
        self.__sequence = value.upper()
        self.__counts = Counter(self.__sequence)
    
    @property
    def name(self) -> AnyStr:
        return self.__name
    
    @name.setter
    def name(self, value: AnyStr):
        self.__name = value
        
    @property
    def features(self) -> Features:
        return self.__features
    
    @features.setter
    def features(self, value: Features):
        self.__features = value
        
    def __len__(self) -> int:
        return len(self.__sequence)
    
    def __contains__(self, item: str) -> bool:
        return item.upper() in self.__sequence
    
    def __eq__(self, value:"Sequence") -> bool:
        return self.__sequence == value.sequence
    
    def __iter__(self) -> Iterator[str]:
        return iter(self.__sequence)
    
    def __getitem__(self, key: slice) -> 'Sequence':
        f = copy.deepcopy(self.__features)
        f.add('start', key.start)
        return self.__class__(self.__sequence[key], name=self.__name, features=f)
    
    def __repr__(self):
        seq = self.__sequence if len(self) < 80 else self.__sequence[:40] + "..." + self.__sequence[-40:]
        name = self.name if self.name else "Unknown"
        return f"{name}: {seq} [{len(self)}]"
    
    def alphabet(self) -> List[str]:
        return sorted(set(self.__sequence))
    
    def counts(self) -> Counter:
        return self.__counts
    
    def frequencies(self) -> dict:
        total = len(self)
        return {base: count / total for base, count in self.__counts.items()}
    
    def sliding(self, size: int) -> Iterator[tuple[int, 'Sequence']]:
        for i in range(len(self) - size + 1):
            yield i, self[i:i+size]
    
    def _iter_orfs(self, table: str = "SGC0", min_aa_length: int = 0):
        if table not in CODON_TABLES:
            raise ValueError(f"Geçersiz kodon tablosu: {table}")

        codon_table = CODON_TABLES[table]
        start_codons = set(codon_table.start_codons)
        stop_codons = set(codon_table.stop_codons)

        # Orijinal dizi DNA alfabesinde (A,C,G,T) saklanıyor
        seq_dna = self.sequence
        # Kodon tabloları RNA alfabesinde (A,C,G,U), bu yüzden U'lu kopya ile tarama
        seq_rna = seq_dna.replace("T", "U")

        n = len(seq_rna)

        for frame in range(3):  # 0,1,2. okuma çerçeveleri
            i = frame
            while i <= n - 3:
                codon = seq_rna[i:i+3]
                if codon in start_codons:
                    j = i + 3
                    while j <= n - 3:
                        stop_codon = seq_rna[j:j+3]
                        if stop_codon in stop_codons:
                            length_nt = (j + 3) - i
                            length_aa = length_nt // 3
                            if length_aa >= min_aa_length:
                                # Dizi DNA alfabesinde dönsün diye orijinalden slice alıyoruz
                                yield {
                                    "frame": frame,
                                    "start": i,
                                    "end": j + 3,  # stop kodonu dahil
                                    "length_nt": length_nt,
                                    "length_aa": length_aa,
                                    "sequence": seq_dna[i:j+3],
                                }
                            # Bu start için ilk in-frame stop bulundu
                            break
                        j += 3
                    i += 3
                else:
                    i += 3
    
    def orfs(self, table: str = "SGC0", min_aa_length: int = 0) -> List["Sequence"]:
        results = self._iter_orfs(table=table, min_aa_length=min_aa_length)
        seqs: List[Sequence] = []
        for index, r in enumerate(results):
            features = Features(name='orf', location=f'{r["start"]}..{r["end"]}')
            features.add("frame", r["frame"])
            features.add("start", r["start"])
            features.add("end", r["end"])
            features.add("length_nt", r["length_nt"])
            features.add("length_aa", r["length_aa"])
            features.add("codon_table", table)
            seqs.append(
                Sequence(sequence=r["sequence"].replace("U", "T"), 
                         name=f"ORF{index}", 
                         features=features)
            )
        seqs.sort(key=lambda x: len(x), reverse=True)
        return seqs