import re
from typing import (Iterator, List, Dict)
from bio.io.features import Features

class Fasta:
   
    @staticmethod
    def iter_file(file_name: str) -> Iterator[Dict[str, str]]:
        with open(file_name, "r") as page:
            header = None
            seq_lines = []
            for raw_line in page:
                line = raw_line.strip()
                if not line:
                    continue
                if line.startswith(">"):
                    if header is not None and seq_lines:
                        yield {
                            "header": header,
                            "sequence": "".join(seq_lines).upper()
                        }
                    header = line[1:].strip()
                    seq_lines = []
                else:
                    seq_lines.append(line)
            if header is not None and seq_lines:
                yield {
                    "header": header,
                    "sequence": "".join(seq_lines).upper()
                }

    @staticmethod
    def from_file(file_name: str) -> List[Dict[str, str]]:
        return list(Fasta.iter_file(file_name))

    
    @staticmethod
    def extract_feature(header: str) -> Features:
        # '>' varsa temizle
        header = header.strip()
        if header.startswith(">"):
            header = header[1:].strip()

        # Önce metadata'yı çıkar (önceki mantığı aynen kullanıyoruz)
        metadata: Dict[str, str] = {}

        # 1) Accession ve opsiyonel koordinatlar
        m = re.match(r"^([A-Z]{1,3}_\d+\.\d+)(?::(\d+)-(\d+))?", header)
        if m:
            metadata["accession"] = m.group(1)
            if m.group(2) and m.group(3):
                metadata["start"] = int(m.group(2))
                metadata["stop"] = int(m.group(3))

        # 2) Geri kalan kısım: gen adı vs.
        rest = re.sub(r"^[^\s]+\s*", "", header)
        gene_match = re.match(r"([A-Za-z0-9_\-]+)", rest)
        if gene_match:
            metadata["gene"] = gene_match.group(1)

        # 3) Köşeli parantez içi [key=value] blokları
        for key, value in re.findall(r"\[([^\]=]+)=([^\]]+)\]", header):
            metadata[key.strip()] = value.strip()

        # ---- Buradan sonrası Feature nesnesine map etme kısmı ----

        accession = metadata.get("accession")
        gene = metadata.get("gene")
        start = metadata.get("start")
        stop = metadata.get("stop")

        # Feature.name: öncelik accession > gene > "sequence"
        feature_name = accession or gene or "sequence"

        # Feature.location: start..stop formatında, yoksa boş string
        if isinstance(start, int) and isinstance(stop, int):
            location = f"{start}..{stop}"
        else:
            location = ""

        features = Features(name=feature_name, location=location)

        # Qualifier / value çiftleri olarak ekle
        if accession is not None:
            features.add("accession", accession)
        if gene is not None:
            features.add("gene", gene)
        if start is not None:
            features.add("start", str(start))
        if stop is not None:
            features.add("stop", str(stop))
        # Diğer tüm metadata alanlarını da qualifier olarak ekle
        for key, value in metadata.items():
            if key in {"accession", "gene", "start", "stop"}:
                continue
            features.add(key, str(value))

        return features