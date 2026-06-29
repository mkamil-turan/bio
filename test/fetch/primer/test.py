from bio.io.primer.analysis import find_forward_primer, find_reverse_primer
from bio.io.dna import Dna
from pathlib import Path 



project_root = Path(__file__).resolve().parent.parent.parent.parent
print(f"Proje kökü: {project_root}")

fasta_path = project_root / "bio" / "data" / "ncbi_gene" / "gene_627_fasta_gene.fasta"

print(f"dosya yolu var mı? {fasta_path.exists()}")

dna = Dna.from_fasta_file(str(fasta_path)) #DNA objemiz

print(f"Gen: {dna.name}")

print(f"Dizi uzunluğu: {len(dna.sequence)}")

print(f"ilk 100 baz: {dna.sequence[:100]}")
print(f"son 100 baz: {dna.sequence[-100:]}")


forward_primer = "CCCTAACCCTAACCCTAACCCTAA"
fwd_pos = find_forward_primer(dna, forward_primer)

reverse_primer = "TTAGGGTTAGGGTTAGGGTTAGGG"
rev_pos = find_reverse_primer(dna, reverse_primer)